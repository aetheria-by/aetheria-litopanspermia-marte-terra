"""Transparent local sensitivity for explicitly supplied model adapters.

This module supplies a calculation method, not a chain model. It evaluates
declared lower and upper endpoints one input at a time around a fully
declared baseline. Results are conditional endpoint spans, not variance
shares, confidence intervals, or global rankings. Mirrors the utility in
Catalina's Mars–Earth prototype.
"""
from __future__ import annotations

import math
from collections.abc import Callable, Mapping
from typing import Any

from .domain import INPUT_KINDS, ValidationError


def one_at_a_time_endpoint_sensitivity(
    model: Callable[[Mapping[str, float]], float],
    *,
    model_metadata: Mapping[str, Any],
    baseline: Mapping[str, float],
    bounds: Mapping[str, Mapping[str, Any]],
) -> dict[str, Any]:
    required_metadata = ("name", "version", "equation_or_algorithm", "output_unit", "source_ids", "assumptions")
    missing_meta = [key for key in required_metadata if key not in model_metadata]
    if missing_meta:
        raise ValidationError("Metadados do modelo incompletos: " + ", ".join(missing_meta))
    if not model_metadata["source_ids"] or not model_metadata["assumptions"]:
        raise ValidationError("O modelo precisa declarar fontes e pressupostos, mesmo se forem explicitamente limitados.")
    if not baseline or set(baseline) != set(bounds):
        raise ValidationError("Baseline e limites precisam conter exatamente os mesmos parâmetros.")

    def evaluate(inputs: Mapping[str, float]) -> float:
        result = model(dict(inputs))
        if isinstance(result, bool) or not isinstance(result, (int, float)) or not math.isfinite(float(result)):
            raise ValidationError("O modelo precisa retornar um número finito.")
        return float(result)

    baseline_values: dict[str, float] = {}
    for name, value in baseline.items():
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
            raise ValidationError(f"Baseline inválido para {name}.")
        spec = bounds[name]
        if not spec.get("unit") or spec.get("evidence_kind") not in INPUT_KINDS:
            raise ValidationError(f"Unidade e tipo de evidência são obrigatórios para {name}.")
        if spec["evidence_kind"] == "user_assumption":
            if not spec.get("assumption_note"):
                raise ValidationError(f"Pressuposto manual em {name} precisa de justificativa.")
        else:
            if not spec.get("source_id"):
                raise ValidationError(f"Fonte é obrigatória para {name}.")
            if spec["evidence_kind"] == "extrapolation" and not spec.get("assumption_note"):
                raise ValidationError(f"Extrapolação em {name} precisa de justificativa.")
        low, high = spec.get("low"), spec.get("high")
        if any(isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(float(x)) for x in (low, high)):
            raise ValidationError(f"Limites explícitos e finitos são obrigatórios para {name}.")
        if low > high or not low <= value <= high:
            raise ValidationError(f"Baseline fora dos limites declarados para {name}.")
        if spec.get("range_interpretation") not in {"reported_range", "measurement_uncertainty", "scenario_bounds", "user_assumption"}:
            raise ValidationError(f"A interpretação do intervalo precisa ser declarada para {name}.")
        baseline_values[name] = float(value)

    base_output = evaluate(baseline_values)
    results: list[dict[str, Any]] = []
    for name, spec in bounds.items():
        low_inputs = dict(baseline_values)
        high_inputs = dict(baseline_values)
        low_inputs[name] = float(spec["low"])
        high_inputs[name] = float(spec["high"])
        low_output = evaluate(low_inputs)
        high_output = evaluate(high_inputs)
        results.append({
            "parameter_id": name,
            "unit": spec["unit"],
            "baseline": baseline_values[name],
            "low_input": float(spec["low"]),
            "high_input": float(spec["high"]),
            "output_at_low": low_output,
            "output_at_high": high_output,
            "endpoint_span": abs(high_output - low_output),
            "output_unit": model_metadata["output_unit"],
            "conditioned_on_baseline": True,
            "method_limit": "Amplitude entre extremos, variando um parâmetro por vez; não inclui interações nem garante extremos internos.",
        })
    results.sort(key=lambda row: row["endpoint_span"], reverse=True)
    return {
        "model": dict(model_metadata),
        "baseline_output": base_output,
        "method": "one_at_a_time_endpoint_sensitivity",
        "ranking_scope": "local_conditional_only",
        "results": results,
        "interpretation_warning": "A ordenação vale somente para este modelo, estes intervalos e este vetor de referência. Não é uma conclusão de dominância global ou uma probabilidade.",
    }
