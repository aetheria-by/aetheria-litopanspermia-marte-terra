"""Command-line entry points for the Aetheria scenario-analysis prototype."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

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
    if "positive" in value and "tested" in value:
        return f"{value['positive']}/{value['tested']} poços no experimento"
    if value.get("operator") and "value" in value:
        return f"{value['operator']} {value['value']}"
    if "approx" in value:
        return f"≈ {value['approx']}"
    if "upper_exclusive" in value:
        return f"< {value['upper_exclusive']}"
    if value.get("description"):
        return value["description"]
    if "value" in value:
        return str(value["value"])
    return "faixa registrada no JSON"


def audit(registry_path: str | Path) -> int:
    registry = load_registry(registry_path)
    print(registry.get("project", "Aetheria | Marte–Terra"))
    print("Estado: comparação de cenários, sem probabilidade total ou estabelecimento biológico.")
    for stage in registry["stages"]:
        print(f"- {stage['name']}: {stage['estimability']} — {stage.get('status_note', '')}")
        for parameter in stage.get("parameters", []):
            range_text = _format_range(parameter.get("supported_range"))
            sources = ",".join(parameter.get("source_ids", [])) or "pressuposto explícito"
            access = "editável como cenário" if parameter.get("scenario_enabled") else "referência não editável"
            print(f"    {parameter['id']} [{parameter['unit']}], evidência={parameter['evidence_type']}, fonte(s)={sources}, faixa={range_text}, {access}")
    print("Probabilidade global: não estimada.")
    return 0


def compare(first_path: str, second_path: str, registry_path: str | Path) -> int:
    registry = load_registry(registry_path)
    rows = compare_scenarios(_load_json(first_path), _load_json(second_path), registry)
    print("Comparação de entradas declaradas. Não representa resultados físicos.")
    print(json.dumps(rows, ensure_ascii=False, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Auditoria e comparação transparente de cenários Marte–Terra.")
    parser.add_argument("--registry", default=str(_default_registry()), help="Caminho para o registro de evidências JSON.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("audit", help="Exibir estados de estimabilidade e parâmetros registrados.")
    compare_parser = subparsers.add_parser("compare", help="Comparar entradas de dois cenários JSON, sem calcular um resultado físico.")
    compare_parser.add_argument("first")
    compare_parser.add_argument("second")
    args = parser.parse_args()
    if args.command == "audit":
        return audit(args.registry)
    return compare(args.first, args.second, args.registry)


if __name__ == "__main__":
    raise SystemExit(main())
