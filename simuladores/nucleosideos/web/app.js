/* Sober local interface for the nucleoside-bottleneck chain evaluator.
   Same exact gate as src/aetheria_nucleoside/chain.py. No game UI. */
"use strict";

const NO_YIELD = "Nenhum rendimento pode ser afirmado.";

function evaluate(origin, ph, concentration, cycles, medium) {
  const blockers = [];
  const warnings = [];
  if (origin === "powner_purified" || origin === "powner_crude") {
    blockers.push("Origem Powner: não existe transferência. Caimi usa sais comerciais BioLog e não cita Powner 2009; Powner nunca polimeriza os seus próprios produtos.");
  }
  if (ph <= 6.5) {
    blockers.push("pH ≤ 6,5: Caimi mede apenas oligomerização negligenciável a pH 6; o ótimo medido é pH 10–11.");
  }
  if (medium === "phosphate_1M" || medium === "phosphate_urea_formamide") {
    blockers.push("Meio fosfato 1 M / ureia-formamida: Caimi usa água sem sais, só KOH para o pH; nunca testado no sistema de Caimi.");
  }
  if (medium === "phoenix_salts") {
    blockers.push("Sais tipo Phoenix (perclorato 2,7 mM): nenhum protocolo foi testado com perchlorato presente.");
  }
  if (ph > 6.5 && (ph < 10 || ph > 11)) {
    warnings.push("pH " + ph + ": fora do ótimo medido 10–11. A pH 7,7 (Phoenix) o protocolo nunca foi testado.");
  }
  if (concentration !== 50) {
    warnings.push("Concentração " + concentration + " mM: Caimi exige 50 mM; 8 mM é a saída estimada de Powner, 10 mM é o regime de Simonis, 20 mM é a entrada do passo UV de Powner.");
  }
  if (cycles !== 1 && cycles !== 10) {
    warnings.push(cycles + " ciclos: Caimi mede 1 secagem e até 10 ciclos; outros números não foram testados para esta química.");
  }
  if (blockers.length > 0) {
    return { verdict: "blocked", title: "Cadeia interrompida neste cenário", yields: null, blockers, warnings };
  }
  const exact = origin === "commercial" && ph >= 10 && ph <= 11 && concentration === 50 && medium === "water_koh";
  if (exact && cycles === 10) {
    return {
      verdict: "measured",
      title: "Cenário medido — Caimi 2025 tal como executado",
      yields: "G ~70%, A máx. 33%, C 32%, U 25%, AUGC 36%, até 10-meros (G).",
      blockers, warnings,
    };
  }
  if (exact && cycles === 1) {
    return {
      verdict: "measured",
      title: "Cenário medido — secagem única, Caimi 2025",
      yields: "G 65% (pH 10), C 28% (pH 11), A 17% (pH 10), U 19% (pH 12). Só estes valores.",
      blockers, warnings,
    };
  }
  return { verdict: "never_tested", title: "Nunca testado nesta combinação", yields: null, blockers, warnings };
}

function render() {
  const origin = document.getElementById("origin").value;
  const ph = parseFloat(document.getElementById("ph").value);
  const concentration = parseFloat(document.getElementById("concentration").value);
  const cycles = parseInt(document.getElementById("cycles").value, 10);
  const medium = document.getElementById("medium").value;
  const result = evaluate(origin, ph, concentration, cycles, medium);
  const verdict = document.getElementById("verdict");
  verdict.textContent = result.title;
  verdict.className = "verdict " + result.verdict;
  const details = document.getElementById("details");
  const lines = [];
  lines.push(result.yields ? result.yields : NO_YIELD);
  result.blockers.forEach((b) => lines.push("Bloqueador: " + b));
  result.warnings.forEach((w) => lines.push("Aviso: " + w));
  lines.push("Elo 5 (transferência sem isolamento) continua nunca testado em qualquer cenário; a cadeia nunca está completa.");
  details.innerHTML = "";
  lines.forEach((line) => {
    const p = document.createElement("p");
    p.textContent = line;
    details.appendChild(p);
  });
}

document.addEventListener("DOMContentLoaded", () => {
  ["origin", "ph", "concentration", "cycles", "medium"].forEach((id) => {
    document.getElementById(id).addEventListener("input", render);
    document.getElementById(id).addEventListener("change", render);
  });
  render();
});
