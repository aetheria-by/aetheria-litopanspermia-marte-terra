import json
import unittest
from pathlib import Path

from aetheria_mars_earth.domain import ValidationError, compare_scenarios, load_registry, validate_scenario
from aetheria_mars_earth.sensitivity import one_at_a_time_endpoint_sensitivity


REGISTRY = {
    "sources": [{"id": "S1", "title": "Fixture source", "kind": "Fixture; not a real source", "url": "https://example.org/source", "supported_claim": "Test fixture only."}],
    "global_probability": "not_estimated",
    "stages": [{
        "id": "radiation",
        "name": "Radiation",
        "estimability": "not_estimable",
        "parameters": [{"id": "duration", "name": "Duration", "unit": "day", "source_ids": ["S1"]}],
    }],
}


class DomainTests(unittest.TestCase):
    def test_project_registry_loads_with_five_stages_and_no_global_probability(self):
        registry = load_registry(Path(__file__).resolve().parents[1] / "data" / "evidence_registry.json")
        self.assertEqual(len(registry["stages"]), 5)
        self.assertEqual(registry["global_probability"], "not_estimated")
        self.assertEqual(registry["establishment"], "not_estimated")
        self.assertTrue(all(stage.get("model") is None for stage in registry["stages"]))

    def test_interface_localizations_cover_source_text_and_parameter_notes(self):
        root = Path(__file__).resolve().parents[1]
        registry = load_registry(root / "data" / "evidence_registry.json")
        translations = json.loads((root / "data" / "interface_localizations.json").read_text(encoding="utf-8"))
        languages = ("ru", "sco", "ca")
        for source in registry["sources"]:
            for language in languages:
                localized = translations["sources"][source["id"]][language]
                for field in ("kind", "supported_claim", "caveat"):
                    if source.get(field):
                        self.assertTrue(localized.get(field), f"{source['id']} missing {field} in {language}")
        for stage in registry["stages"]:
            for parameter in stage.get("parameters", []):
                if parameter.get("input_note"):
                    for language in languages:
                        self.assertTrue(translations["parameters"].get(parameter["id"], {}).get(language), f"{parameter['id']} missing note in {language}")

    def test_martian_escape_threshold_is_strictly_above_five_km_s(self):
        registry = load_registry(Path(__file__).resolve().parents[1] / "data" / "evidence_registry.json")
        scenario = {"id": "threshold-test", "label": "Threshold test", "inputs": {
            "ejection.escape_velocity_km_s": {"value": 5, "unit": "km/s", "evidence_kind": "model_output", "source_id": "S01"},
        }}
        with self.assertRaisesRegex(ValidationError, "fora da faixa sustentada"):
            validate_scenario(scenario, registry)

    def test_rejects_assumption_without_explanation(self):
        scenario = {"id": "x", "label": "X", "inputs": {"duration": {
            "value": 4, "unit": "day", "evidence_kind": "user_assumption",
        }}}
        with self.assertRaisesRegex(ValidationError, "justificativa"):
            validate_scenario(scenario, REGISTRY)

    def test_rejects_implicit_unit_conversion(self):
        scenario = {"id": "x", "label": "X", "inputs": {"duration": {
            "value": 4, "unit": "year", "evidence_kind": "observation", "source_id": "S1",
        }}}
        with self.assertRaisesRegex(ValidationError, "conversões implícitas"):
            validate_scenario(scenario, REGISTRY)

    def test_rejects_observation_outside_its_cited_range(self):
        registry = {
            **REGISTRY,
            "stages": [{
                **REGISTRY["stages"][0],
                "parameters": [{"id": "duration", "name": "Duration", "unit": "day", "source_ids": ["S1"], "supported_range": {"low": 1, "high": 5}}],
            }],
        }
        scenario = {"id": "x", "label": "X", "inputs": {"duration": {
            "value": 8, "unit": "day", "evidence_kind": "observation", "source_id": "S1",
        }}}
        with self.assertRaisesRegex(ValidationError, "fora da faixa sustentada"):
            validate_scenario(scenario, registry)

    def test_allows_out_of_range_user_assumption_when_explicitly_labeled(self):
        registry = {
            **REGISTRY,
            "stages": [{
                **REGISTRY["stages"][0],
                "parameters": [{"id": "duration", "name": "Duration", "unit": "day", "source_ids": ["S1"], "supported_range": {"low": 1, "high": 5}}],
            }],
        }
        scenario = {"id": "x", "label": "Explicit hypothesis", "inputs": {"duration": {
            "value": 8, "unit": "day", "evidence_kind": "user_assumption", "assumption_note": "Hypothetical value outside the cited range.",
        }}}
        validate_scenario(scenario, registry)

    def test_rejects_source_not_associated_with_parameter(self):
        registry = {**REGISTRY, "sources": REGISTRY["sources"] + [{"id": "S2", "title": "Other source", "kind": "Fixture; not a real source", "url": "https://example.org/other", "supported_claim": "Test fixture only."}]}
        scenario = {"id": "x", "label": "X", "inputs": {"duration": {
            "value": 4, "unit": "day", "evidence_kind": "observation", "source_id": "S2",
        }}}
        with self.assertRaisesRegex(ValidationError, "não está associada"):
            validate_scenario(scenario, registry)

    def test_comparison_compares_inputs_but_never_computes_outcome(self):
        left = {"id": "a", "label": "A", "inputs": {"duration": {
            "value": 4, "unit": "day", "evidence_kind": "observation", "source_id": "S1",
        }}}
        right = {"id": "b", "label": "B", "inputs": {"duration": {
            "value": 8, "unit": "day", "evidence_kind": "observation", "source_id": "S1",
        }}}
        row = compare_scenarios(left, right, REGISTRY)[0]
        self.assertEqual(row["relation"], "different_declared_values")
        self.assertIsNone(row["physical_outcome"])

    def test_one_at_a_time_sensitivity_reports_conditional_endpoint_spans(self):
        metadata = {
            "name": "test-only linear model", "version": "fixture-1",
            "equation_or_algorithm": "y = 2*x + z", "output_unit": "unit",
            "source_ids": ["S1"], "assumptions": ["synthetic test fixture, not a physical model"],
        }
        result = one_at_a_time_endpoint_sensitivity(
            lambda values: 2 * values["x"] + values["z"],
            model_metadata=metadata,
            baseline={"x": 2, "z": 1},
            bounds={
                "x": {"low": 1, "high": 4, "unit": "m", "evidence_kind": "user_assumption", "assumption_note": "test only", "range_interpretation": "user_assumption"},
                "z": {"low": 0, "high": 2, "unit": "s", "evidence_kind": "observation", "source_id": "S1", "range_interpretation": "reported_range"},
            },
        )
        self.assertEqual(result["results"][0]["parameter_id"], "x")
        self.assertEqual(result["results"][0]["endpoint_span"], 6)
        self.assertEqual(result["results"][1]["endpoint_span"], 2)
        self.assertEqual(result["ranking_scope"], "local_conditional_only")
        self.assertIn("interações", result["results"][0]["method_limit"])

    def test_sensitivity_rejects_missing_source_for_non_assumption(self):
        metadata = {
            "name": "model", "version": "1", "equation_or_algorithm": "y=x",
            "output_unit": "1", "source_ids": ["S1"], "assumptions": ["test"],
        }
        with self.assertRaisesRegex(ValidationError, "Fonte é obrigatória"):
            one_at_a_time_endpoint_sensitivity(
                lambda values: values["x"], model_metadata=metadata,
                baseline={"x": 1},
                bounds={"x": {"low": 0, "high": 2, "unit": "1", "evidence_kind": "model_output", "range_interpretation": "scenario_bounds"}},
            )

    def test_sensitivity_rejects_unknown_evidence_kind(self):
        metadata = {
            "name": "model", "version": "1", "equation_or_algorithm": "y=x",
            "output_unit": "1", "source_ids": ["S1"], "assumptions": ["test"],
        }
        with self.assertRaisesRegex(ValidationError, "tipo de evidência"):
            one_at_a_time_endpoint_sensitivity(
                lambda values: values["x"], model_metadata=metadata,
                baseline={"x": 1},
                bounds={"x": {"low": 0, "high": 2, "unit": "1", "evidence_kind": "invented_kind", "source_id": "S1", "range_interpretation": "scenario_bounds"}},
            )


if __name__ == "__main__":
    unittest.main()
