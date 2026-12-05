"""Core domain types and validation for evidence-backed scenario inputs.

Mirrors the contract of Catalina's Mars–Earth prototype
(aetheria-mars-earth-sim-review), adapted to this chain: numeric parameters
(pH, concentration, cycles, temperature) and categorical parameters
(monomer origin, medium) are both supported, with an explicit unit for
each. No outcome is ever computed from a comparison.
"""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any, Mapping


class ValidationError(ValueError):
    """A scenario or registry violates an explicit scientific-data contract."""


INPUT_KINDS = {"observation", "experiment", "model_output", "extrapolation", "user_assumption"}


def load_registry(path: str | Path) -> dict[str, Any]:
    with Path(path).open(encoding="utf-8") as handle:
        registry = json.load(handle)
    validate_registry(registry)
    return registry


def validate_registry(registry: Mapping[str, Any]) -> None:
    stages = registry.get("stages")
    sources = registry.get("sources")
    if not isinstance(stages, list) or not stages:
        raise ValidationError("O registro precisa conter uma lista não vazia de etapas.")
    if len(stages) != 7:
        raise ValidationError("Esta cadeia tem exatamente sete elos.")
    if not isinstance(sources, list):
        raise ValidationError("O registro precisa conter uma lista de fontes, ainda que vazia.")
    source_ids = [source.get("id") for source in sources]
    if any(not source_id for source_id in source_ids) or len(source_ids) != len(set(source_ids)):
        raise ValidationError("Cada fonte precisa de um identificador único e não vazio.")
    for source in sources:
        if not all(source.get(field) for field in ("title", "kind", "url", "supported_claim")):
            raise ValidationError(f"A fonte {source.get('id')} precisa de título, tipo, URL e alegação sustentada.")
    stage_ids: set[str] = set()
    parameter_ids: set[str] = set()
    for stage in stages:
        stage_id = stage.get("id")
        if not stage_id or stage_id in stage_ids:
            raise ValidationError("Cada etapa precisa de um identificador único.")
        stage_ids.add(stage_id)
        if stage.get("estimability") not in {"quantitative", "partial", "not_estimable", "pending_review"}:
            raise ValidationError(f"Estado de estimabilidade inválido na etapa {stage_id}.")
        if not isinstance(stage.get("parameters", []), list):
            raise ValidationError(f"A lista de parâmetros da etapa {stage_id} é inválida.")
        for parameter in stage.get("parameters", []):
            parameter_id = parameter.get("id")
            if not parameter_id or parameter_id in parameter_ids:
                raise ValidationError("Cada parâmetro precisa de um identificador único.")
            parameter_ids.add(parameter_id)
            if not parameter.get("unit"):
                raise ValidationError(f"O parâmetro {parameter_id} precisa declarar unidade, inclusive 'adimensional' ou 'categoria'.")
            evidence_type = parameter.get("evidence_type")
            if evidence_type not in INPUT_KINDS:
                raise ValidationError(f"O parâmetro {parameter_id} precisa declarar um tipo de evidência reconhecido.")
            references = parameter.get("source_ids")
            if not isinstance(references, list):
                raise ValidationError(f"O parâmetro {parameter_id} precisa declarar uma lista de fontes.")
            if evidence_type != "user_assumption" and not references:
                raise ValidationError(f"O parâmetro {parameter_id} precisa de fonte ou deve ser classificado como pressuposto do usuário.")
            allowed = parameter.get("allowed_evidence_kinds", INPUT_KINDS)
            if not isinstance(allowed, list) or not set(allowed) <= INPUT_KINDS:
                raise ValidationError(f"Tipos de evidência permitidos inválidos no parâmetro {parameter_id}.")
            for reference in references:
                if reference not in source_ids:
                    raise ValidationError(f"Fonte inexistente {reference!r} no parâmetro {parameter_id}.")
            if parameter.get("kind") == "categorical":
                allowed_values = parameter.get("allowed_values")
                if not isinstance(allowed_values, list) or not allowed_values:
                    raise ValidationError(f"O parâmetro categórico {parameter_id} precisa declarar allowed_values.")
    for stage in stages:
        if stage.get("estimability") == "quantitative" and not stage.get("model"):
            raise ValidationError(f"Etapa {stage['id']} não pode ser quantitativa sem modelo declarado.")
    if registry.get("global_probability") != "not_estimated":
        raise ValidationError("A probabilidade global precisa permanecer explicitamente não estimada nesta versão.")
    if registry.get("chain_probability") != "not_estimated":
        raise ValidationError("A probabilidade da cadeia precisa permanecer explicitamente não estimada nesta versão.")
    if registry.get("establishment") != "not_estimated":
        raise ValidationError("O estabelecimento biológico precisa permanecer explicitamente não estimado nesta versão.")


def parameter_index(registry: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    return {
        parameter["id"]: {**parameter, "stage_id": stage["id"]}
        for stage in registry["stages"]
        for parameter in stage.get("parameters", [])
    }


def _inside_supported_range(value: float, supported: Mapping[str, Any] | None) -> bool:
    if not supported:
        return True
    if "low" in supported and value < supported["low"]:
        return False
    if "high" in supported and value > supported["high"]:
        return False
    return True


def validate_scenario(scenario: Mapping[str, Any], registry: Mapping[str, Any]) -> None:
    if not scenario.get("id") or not scenario.get("label"):
        raise ValidationError("Cada cenário precisa de id e rótulo.")
    inputs = scenario.get("inputs")
    if not isinstance(inputs, dict):
        raise ValidationError("O campo inputs precisa ser um objeto.")
    parameters = parameter_index(registry)
    sources = {source["id"] for source in registry["sources"]}
    for parameter_id, entry in inputs.items():
        if parameter_id not in parameters:
            raise ValidationError(f"Parâmetro desconhecido: {parameter_id}.")
        if not isinstance(entry, dict):
            raise ValidationError(f"A entrada {parameter_id} precisa ser um objeto.")
        spec = parameters[parameter_id]
        value = entry.get("value")
        if spec.get("kind") == "categorical":
            if not isinstance(value, str) or value not in spec.get("allowed_values", []):
                raise ValidationError(
                    f"A entrada {parameter_id} precisa ser um dos valores permitidos: {spec.get('allowed_values')}."
                )
        else:
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
                raise ValidationError(f"A entrada {parameter_id} precisa ter valor numérico finito.")
        expected_unit = spec["unit"]
        if entry.get("unit") != expected_unit:
            raise ValidationError(f"Unidade de {parameter_id} deve ser {expected_unit!r}; conversões implícitas não são feitas.")
        kind = entry.get("evidence_kind")
        allowed_kinds = set(spec.get("allowed_evidence_kinds", INPUT_KINDS))
        if kind not in INPUT_KINDS or kind not in allowed_kinds:
            raise ValidationError(f"Tipo de evidência ausente ou inválido em {parameter_id}.")
        if kind == "user_assumption":
            if not entry.get("assumption_note"):
                raise ValidationError(f"Pressuposto manual em {parameter_id} precisa de justificativa explícita.")
        else:
            source_id = entry.get("source_id")
            if source_id not in sources:
                raise ValidationError(f"Entrada {parameter_id} precisa apontar para uma fonte existente no registro.")
            if source_id not in spec.get("source_ids", []):
                raise ValidationError(f"A fonte {source_id} não está associada ao parâmetro {parameter_id}.")
            if kind == "extrapolation" and not entry.get("assumption_note"):
                raise ValidationError(f"Extrapolação em {parameter_id} precisa de justificativa explícita.")
        if spec.get("kind") != "categorical" and kind not in {"user_assumption", "extrapolation"}:
            if not _inside_supported_range(float(value), spec.get("supported_range")):
                raise ValidationError(f"Valor de {parameter_id} está fora da faixa sustentada; marque-o como extrapolação ou pressuposto explícito.")
        bounds = entry.get("uncertainty")
        if bounds is not None:
            if not isinstance(bounds, dict) or "low" not in bounds or "high" not in bounds:
                raise ValidationError(f"A incerteza de {parameter_id} deve ter limites low e high explícitos.")
            low, high = bounds["low"], bounds["high"]
            if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(float(x)) for x in (low, high)):
                raise ValidationError(f"Os limites de {parameter_id} precisam ser números finitos.")
            if low > high or not low <= value <= high:
                raise ValidationError(f"Valor ou limites incoerentes em {parameter_id}.")
            if bounds.get("interpretation") not in {"reported_range", "measurement_uncertainty", "scenario_bounds", "user_assumption"}:
                raise ValidationError(f"A interpretação do intervalo de {parameter_id} precisa ser declarada.")


def compare_scenarios(first: Mapping[str, Any], second: Mapping[str, Any], registry: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Compare declared inputs only. This deliberately computes no physical outcome."""
    validate_scenario(first, registry)
    validate_scenario(second, registry)
    specs = parameter_index(registry)
    keys = list(specs)
    keys.extend(sorted((set(first["inputs"]) | set(second["inputs"])) - set(keys)))
    rows: list[dict[str, Any]] = []
    for key in keys:
        left = first["inputs"].get(key)
        right = second["inputs"].get(key)
        if left is None and right is None:
            continue
        if left is None:
            relation = "only_second"
        elif right is None:
            relation = "only_first"
        elif left["unit"] != right["unit"]:
            relation = "incomparable_units"
        elif left["value"] == right["value"]:
            relation = "same_declared_value"
        else:
            relation = "different_declared_values"
        spec = specs.get(key, {})
        rows.append({
            "parameter_id": key,
            "name": spec.get("name", key),
            "stage_id": spec.get("stage_id"),
            "unit": spec.get("unit"),
            "first": left,
            "second": right,
            "relation": relation,
            "physical_outcome": None,
        })
    return rows
