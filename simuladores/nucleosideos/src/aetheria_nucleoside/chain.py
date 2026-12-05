"""The seven-link nucleoside-bottleneck chain: evaluation rules.

This is the Python port of the rules already verified in the web simulator
(slug simulador-cadeia-do-gargalo-dos-nucleosideos), with the two repairs
applied: the pH gate is the measured optimum 10-11 (not 9.5-11.5), and the
1-cycle yield text contains ONLY the single-drying yields.

The central rule, preserved exactly: a numerical yield is returned ONLY
when every condition coincides with a protocol actually executed. Outside
that, the answer is "no yield can be asserted" — never zero, never an
interpolation, never a value borrowed from another regime.

Verdicts:
- "measured" — the scenario coincides with a protocol as executed.
- "blocked" — a demonstrated incompatibility stops the chain here.
- "never_tested" — the combination was never run; no yield can be asserted.

The whole chain is NEVER complete: link 5 (synthesis -> polymerisation
transfer, without isolation) has no study behind it in any scenario, link 2
(purines) has no Powner source, and links 3-4 (purification/concentration
to 50 mM; pH shift 6.5-7 -> 10-11) are untested as a sequence. The Caimi
scenario is "measured" for link 6 alone, not for the chain.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

# --- Exact Caimi 2025 gate (measured, main text) ---------------------------
CAIMI_PH_LOW = 10.0
CAIMI_PH_HIGH = 11.0
CAIMI_CONCENTRATION_MM = 50.0
CAIMI_CYCLES = 10
CAIMI_MEDIUM = "water_koh"
CAIMI_ORIGIN = "commercial"

# Yields after up to 10 wet-dry cycles, Caimi 2025, main text.
# G ~70%, A max 33% (n=7, pH 10), C 32% / U 25% (n=5, pH 11),
# AUGC 36% (pH 11); lengths to 10-mers (G), 6-mers (U, A, C).
YIELDS_10_CYCLES: dict[str, dict[str, Any]] = {
    "G": {"yield_percent": 70, "note": "aprox. ~70%, até 10-meros, pH 10"},
    "A": {"yield_percent": 33, "note": "máx. 33%, n=7, pH 10"},
    "C": {"yield_percent": 32, "note": "32%, n=5, pH 11"},
    "U": {"yield_percent": 25, "note": "25%, n=5, pH 11"},
    "AUGC": {"yield_percent": 36, "note": "36%, pH 11; até 6% 4-mero, 0,1% 10-mero"},
}

# Single-drying yields, Caimi 2025, main text. Each base at its own pH.
# These are the ONLY yields shown for cycles == 1.
YIELDS_1_CYCLE: dict[str, dict[str, Any]] = {
    "G": {"yield_percent": 65, "ph": 10},
    "C": {"yield_percent": 28, "ph": 11},
    "A": {"yield_percent": 17, "ph": 10},
    "U": {"yield_percent": 19, "ph": 12},
}

NO_YIELD = "Nenhum rendimento pode ser afirmado."

ORIGINS = ("commercial", "powner_purified", "powner_crude")
MEDIUMS = (
    "water_koh",
    "phosphate_1M",
    "phosphate_urea_formamide",
    "phoenix_salts",
    "other",
)


@dataclass
class Scenario:
    """One oligomerisation scenario, in the web simulator's terms."""

    origin: str = CAIMI_ORIGIN
    ph: float = 10.0
    concentration_mM: float = CAIMI_CONCENTRATION_MM
    cycles: int = CAIMI_CYCLES
    medium: str = CAIMI_MEDIUM

    def __post_init__(self) -> None:
        if self.origin not in ORIGINS:
            raise ValueError(f"origin desconhecida: {self.origin!r}; use {ORIGINS}.")
        if self.medium not in MEDIUMS:
            raise ValueError(f"medium desconhecido: {self.medium!r}; use {MEDIUMS}.")
        if not (0.0 <= self.ph <= 14.0):
            raise ValueError("pH fora de 0-14.")
        if self.concentration_mM <= 0:
            raise ValueError("Concentração precisa ser positiva.")
        if self.cycles < 0:
            raise ValueError("Ciclos não pode ser negativo.")


@dataclass
class Evaluation:
    verdict: str  # "measured" | "blocked" | "never_tested"
    yields: dict[str, dict[str, Any]] | None = None
    yield_note: str = NO_YIELD
    blockers: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    findings: list[str] = field(default_factory=list)


def evaluate_scenario(scenario: Scenario) -> Evaluation:
    """Evaluate one oligomerisation scenario (link 6 only).

    Returns a numerical yield ONLY for the exact Caimi 2025 gate, and for
    the single-drying case only the single-drying yields.
    """
    blockers: list[str] = []
    warnings: list[str] = []
    findings: list[str] = []

    # --- Blockers: demonstrated incompatibilities -------------------------
    if scenario.origin in ("powner_purified", "powner_crude"):
        blockers.append(
            "Origem Powner: não existe transferência. Caimi usa sais comerciais "
            "BioLog e não cita Powner 2009; Powner nunca polimeriza os seus "
            "próprios produtos (1/33). O produto bruto contém ainda 1 M fosfato, "
            "ureia, formamida, cianovinil fosfato e nucleosídeos arabinose."
        )
    if scenario.ph <= 6.5:
        blockers.append(
            "pH ≤ 6,5: Caimi mede apenas oligomerização negligenciável a pH 6; "
            "o ótimo medido é pH 10-11."
        )
    if scenario.medium in ("phosphate_1M", "phosphate_urea_formamide"):
        blockers.append(
            "Meio fosfato 1 M / ureia-formamida: Caimi usa água sem sais, só KOH "
            "para o pH; 1 M fosfato, ureia e formamida nunca foram testados no "
            "sistema de Caimi."
        )
    if scenario.medium == "phoenix_salts":
        blockers.append(
            "Sais tipo Phoenix (perclorato 2,7 mM, Mg2+ 2,9 mM, ~10 mM totais): "
            "Caimi usa água sem sais; nenhum protocolo foi testado com "
            "perclorato presente."
        )

    # --- Warnings: deviations that are never tested, not blockers ---------
    if scenario.origin == "commercial":
        findings.append("Monómero comercial BioLog, como executado por Caimi 2025.")
    if 6.5 < scenario.ph < CAIMI_PH_LOW or scenario.ph > CAIMI_PH_HIGH:
        warnings.append(
            f"pH {scenario.ph}: fora do ótimo medido 10-11. A pH 7,7 (Phoenix, "
            "única medição direta em Marte) o protocolo nunca foi testado; "
            "a pH 12 só existe o valor de secagem única para U."
        )
    if scenario.concentration_mM != CAIMI_CONCENTRATION_MM:
        if scenario.concentration_mM == 8:
            warnings.append(
                "Concentração 8 mM: é a saída ESTIMADA da rota de Powner como "
                "executada (entrada UV 20 mM, 33 a ~42%), não um valor medido "
                "de polimerização; Caimi exige 50 mM."
            )
        elif scenario.concentration_mM == 10:
            warnings.append(
                "Concentração 10 mM: é o regime de Simonis 2026 (5'-AMP/UMP, "
                "pH 2-3), um regime distinto, não Caimi."
            )
        elif scenario.concentration_mM == 20:
            warnings.append(
                "Concentração 20 mM: é a entrada do passo UV de Powner, não a "
                "concentração de polimerização de Caimi (50 mM)."
            )
        else:
            warnings.append(
                f"Concentração {scenario.concentration_mM} mM: Caimi exige 50 mM; "
                "nenhum outro valor foi testado para esta polimerização."
            )
    if scenario.cycles not in (1, CAIMI_CYCLES):
        if scenario.cycles in (20, 30):
            warnings.append(
                f"{scenario.cycles} ciclos: é o regime de Simonis 2026 (20-30 "
                "ciclos, pH 2-3, 10-98 °C, N2), distinto de Caimi."
            )
        elif scenario.cycles == 0:
            warnings.append(
                "0 ciclos: uma única secagem não polimeriza (controlo de Simonis: "
                "uma secagem em placa quente a 95 °C não polimeriza)."
            )
        else:
            warnings.append(
                f"{scenario.cycles} ciclos: Caimi mede 1 secagem e até 10 ciclos; "
                "outros números de ciclos não foram testados para esta química."
            )
    if scenario.medium == "other":
        warnings.append("Meio não especificado: nenhum rendimento pode ser afirmado.")

    if blockers:
        return Evaluation(
            verdict="blocked",
            yields=None,
            yield_note=NO_YIELD,
            blockers=blockers,
            warnings=warnings,
            findings=findings + ["Cadeia interrompida neste cenário."],
        )

    exact = (
        scenario.origin == CAIMI_ORIGIN
        and CAIMI_PH_LOW <= scenario.ph <= CAIMI_PH_HIGH
        and scenario.concentration_mM == CAIMI_CONCENTRATION_MM
        and scenario.medium == CAIMI_MEDIUM
    )
    if exact and scenario.cycles == CAIMI_CYCLES:
        return Evaluation(
            verdict="measured",
            yields=dict(YIELDS_10_CYCLES),
            yield_note=(
                "Cenário medido — Caimi 2025 tal como executado: G ~70%, "
                "A máx. 33%, C 32%, U 25%, AUGC 36%, até 10-meros (G)."
            ),
            blockers=[],
            warnings=warnings,
            findings=findings,
        )
    if exact and scenario.cycles == 1:
        return Evaluation(
            verdict="measured",
            yields=dict(YIELDS_1_CYCLE),
            yield_note=(
                "Cenário medido — secagem única, Caimi 2025: G 65% (pH 10), "
                "C 28% (pH 11), A 17% (pH 10), U 19% (pH 12). Só estes valores."
            ),
            blockers=[],
            warnings=warnings,
            findings=findings,
        )
    return Evaluation(
        verdict="never_tested",
        yields=None,
        yield_note=NO_YIELD,
        blockers=[],
        warnings=warnings,
        findings=findings + ["Nunca testado nesta combinação."],
    )


# --- The seven-link chain ---------------------------------------------------

LINK_DEFS: list[dict[str, str]] = [
    {
        "id": "link1",
        "name": "Elo 1 — Síntese de nucleotídeos ativados (Powner)",
        "status": "partial",
        "note": "Powner 2009 faz 2',3'-cCMP/cUMP (1: 32% proc. A, 46% proc. B; "
        "33: ~42% após UV), pH 6,5-7,0, tampão fosfato 1 M. Só pirimidinas.",
    },
    {
        "id": "link2",
        "name": "Elo 2 — Fornecimento de purinas (A, G)",
        "status": "not_estimable",
        "note": "Powner não faz purinas; os melhores rendimentos de Caimi dependem "
        "de G (~70%, 10-meros) e a mistura AUGC precisa das quatro bases. "
        "Nenhuma fonte de purinas faz parte da rota de Powner.",
    },
    {
        "id": "link3",
        "name": "Elo 3 — Purificação e concentração até 50 mM",
        "status": "not_estimable",
        "note": "A rota de Powner como executada não entrega 50 mM de 1/33: a "
        "entrada do passo UV é 20 mM e 33 forma-se a ~42% (~8 mM). "
        "Concentrar até 50 mM nunca foi testado.",
    },
    {
        "id": "link4",
        "name": "Elo 4 — Mudança de ambiente: pH 6,5-7 para pH 10-11, água sem sais",
        "status": "not_estimable",
        "note": "Incompatibilidade demonstrada para um só pote (pH 6,5-7 contra "
        "10-11). A transição sequencial não é excluída — é não testada.",
    },
    {
        "id": "link5",
        "name": "Elo 5 — Transferência síntese → polimerização, sem isolamento (GARGALO)",
        "status": "not_estimable",
        "note": "Nenhum estudo encontrado leva um produto bruto de síntese de "
        "nucleotídeos, sem isolamento, a um passo de polimerização. As pontes "
        "B1-B4 ativam monómeros/oligos fornecidos, não sintetizados no estudo.",
    },
    {
        "id": "link6",
        "name": "Elo 6 — Oligomerização por ciclos húmido-seco (Caimi)",
        "status": "quantitative",
        "note": "Medido apenas na porta exata de Caimi 2025 (ver evaluate_scenario). "
        "Fora dela, nenhum rendimento pode ser afirmado.",
    },
    {
        "id": "link7",
        "name": "Elo 7 — Ligação e oligómeros mais longos",
        "status": "partial",
        "note": "Serrão 2024 liga oligos >P pré-formados (máx. 38%, pH 9-11, "
        "5-25 °C, 7 dias); a ligação moldada é proposta, não demonstrada. "
        "Simonis 2026 é outro regime (pH 2-3) e o seu '120 unidades' é escala "
        "de agregado, não cadeia covalente.",
    },
]


def evaluate_chain(scenario: Scenario) -> dict[str, Any]:
    """Evaluate the whole seven-link chain for one scenario.

    The chain is never complete: link 5 is never tested in any scenario,
    and links 2-4 are untested as a sequence. Link 6 alone can be
    "measured" — that is a result about Caimi's protocol, not about the
    chain from synthesis to oligomer.
    """
    link6 = evaluate_scenario(scenario)
    links: list[dict[str, Any]] = []
    for link in LINK_DEFS:
        if link["id"] == "link6":
            status = "measured" if link6.verdict == "measured" else link6.verdict
            note = link["note"] + f" Neste cenário: {link6.verdict} — {link6.yield_note}"
        else:
            status = link["status"]
            note = link["note"]
        links.append({"id": link["id"], "name": link["name"], "status": status, "note": note})
    return {
        "scenario": {
            "origin": scenario.origin,
            "ph": scenario.ph,
            "concentration_mM": scenario.concentration_mM,
            "cycles": scenario.cycles,
            "medium": scenario.medium,
        },
        "link6": {
            "verdict": link6.verdict,
            "yields": link6.yields,
            "yield_note": link6.yield_note,
            "blockers": link6.blockers,
            "warnings": link6.warnings,
        },
        "links": links,
        "bottleneck": "link5",
        "chain_complete": False,
        "chain_verdict": (
            "Cadeia incompleta: o elo 5 (transferência sem isolamento) nunca foi "
            "testado em nenhum cenário, e os elos 2-4 são não testados como sequência. "
            "O elo 6 pode ser medido isoladamente; isso não prova a cadeia."
        ),
        "global_probability": "not_estimated",
    }
