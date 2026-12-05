"""Command-line entry points for the nucleoside-bottleneck chain prototype."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .chain import MEDIUMS, ORIGINS, Scenario, evaluate_chain, evaluate_scenario
from .domain import compare_scenarios, load_registry


def _default_registry() -> Path:
    return Path(__file__).resolve().parents[2] / "data" / "evidence_registry.json"


def _load_json(path: str) -> dict:
    with Path(path).open(encoding="utf-8") as handle:
        return json.load(handle)


def _format_range(value: dict | None) -> str:
    if not value:
        return "sem faixa empírica declarada"
    if "low" in value and "high" in value:
        return f"{value['low']}–{value['high']}"
    if "value" in value and "uncertainty" in value:
        return f"{value['value']} ± {value['uncertainty']}"
    if value.get("operator") and "value" in value:
        return f"{value['operator']} {value['value']}"
    if "approx" in value:
        return f"≈ {value['approx']}"
    if value.get("description"):
        return value["description"]
    if "value" in value:
        return str(value["value"])
    return "faixa registrada no JSON"


def audit(registry_path: str | Path) -> int:
    registry = load_registry(registry_path)
    print(registry.get("project", "Aetheria | Gargalo dos Nucleosídeos"))
    print("Estado: análise da cadeia, sem probabilidade total ou estabelecimento biológico.")
    for stage in registry["stages"]:
        print(f"- {stage['name']}: {stage['estimability']} — {stage.get('status_note', '')}")
        for parameter in stage.get("parameters", []):
            range_text = _format_range(parameter.get("supported_range"))
            sources = ",".join(parameter.get("source_ids", [])) or "pressuposto explícito"
            print(f"    {parameter['id']} [{parameter['unit']}], evidência={parameter['evidence_type']}, fonte(s)={sources}, faixa={range_text}")
    print("Probabilidade global: não estimada. Probabilidade da cadeia: não estimada.")
    return 0


def _scenario_from_args(args: argparse.Namespace) -> Scenario:
    return Scenario(
        origin=args.origin,
        ph=args.ph,
        concentration_mM=args.concentration,
        cycles=args.cycles,
        medium=args.medium,
    )


def evaluate(args: argparse.Namespace) -> int:
    scenario = _scenario_from_args(args)
    result = evaluate_scenario(scenario)
    print(json.dumps(
        {
            "scenario": {
                "origin": scenario.origin,
                "ph": scenario.ph,
                "concentration_mM": scenario.concentration_mM,
                "cycles": scenario.cycles,
                "medium": scenario.medium,
            },
            "verdict": result.verdict,
            "yields": result.yields,
            "yield_note": result.yield_note,
            "blockers": result.blockers,
            "warnings": result.warnings,
            "findings": result.findings,
        },
        ensure_ascii=False,
        indent=2,
    ))
    return 0


def chain(args: argparse.Namespace) -> int:
    scenario = _scenario_from_args(args)
    print(json.dumps(evaluate_chain(scenario), ensure_ascii=False, indent=2))
    return 0


def compare(first_path: str, second_path: str, registry_path: str | Path) -> int:
    registry = load_registry(registry_path)
    rows = compare_scenarios(_load_json(first_path), _load_json(second_path), registry)
    print("Comparação de entradas declaradas. Não representa resultados físicos.")
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Auditoria e avaliação transparente da cadeia do gargalo dos nucleosídeos."
    )
    parser.add_argument("--registry", default=str(_default_registry()), help="Caminho para o registro de evidências JSON.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("audit", help="Exibir estados de estimabilidade e parâmetros registrados.")
    for name, help_text in (
        ("evaluate", "Avaliar um cenário de oligomerização (elo 6)."),
        ("chain", "Avaliar a cadeia completa de sete elos para um cenário."),
    ):
        sub = subparsers.add_parser(name, help=help_text)
        sub.add_argument("--origin", default="commercial", choices=list(ORIGINS))
        sub.add_argument("--ph", type=float, default=10.0)
        sub.add_argument("--concentration", type=float, default=50.0, help="Concentração inicial de cNMP, em mM.")
        sub.add_argument("--cycles", type=int, default=10, help="Número de ciclos húmido-seco.")
        sub.add_argument("--medium", default="water_koh", choices=list(MEDIUMS))
    compare_parser = subparsers.add_parser("compare", help="Comparar entradas de dois cenários JSON, sem calcular um resultado físico.")
    compare_parser.add_argument("first")
    compare_parser.add_argument("second")
    args = parser.parse_args()
    if args.command == "audit":
        return audit(args.registry)
    if args.command == "evaluate":
        return evaluate(args)
    if args.command == "chain":
        return chain(args)
    return compare(args.first, args.second, args.registry)


if __name__ == "__main__":
    raise SystemExit(main())
