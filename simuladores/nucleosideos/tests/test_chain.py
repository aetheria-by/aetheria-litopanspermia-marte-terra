"""Tests for the nucleoside-bottleneck chain.

Covers the exact Caimi gate, the 1-cycle / 10-cycle distinction, the pH
gate, the Powner-origin blocker, the phosphate / perchlorate medium
blockers, concentration deviations, and the registry contract. None of
these tests validates chemistry beyond the cited papers: they check that
the code returns exactly what the sources support, and nothing else.
"""
import json
import unittest
from pathlib import Path

from aetheria_nucleoside.chain import (
    NO_YIELD,
    Scenario,
    YIELDS_1_CYCLE,
    YIELDS_10_CYCLES,
    evaluate_chain,
    evaluate_scenario,
)
from aetheria_nucleoside.domain import (
    ValidationError,
    compare_scenarios,
    load_registry,
    validate_scenario,
)
from aetheria_nucleoside.sensitivity import one_at_a_time_endpoint_sensitivity

ROOT = Path(__file__).resolve().parents[1]
REGISTRY_PATH = ROOT / "data" / "evidence_registry.json"


def exact_caimi(**overrides):
    kwargs = {
        "origin": "commercial",
        "ph": 10.0,
        "concentration_mM": 50.0,
        "cycles": 10,
        "medium": "water_koh",
    }
    kwargs.update(overrides)
    return Scenario(**kwargs)


class ChainGateTests(unittest.TestCase):
    def test_registry_loads_with_seven_links_and_no_global_probability(self):
        registry = load_registry(REGISTRY_PATH)
        self.assertEqual(len(registry["stages"]), 7)
        self.assertEqual(registry["global_probability"], "not_estimated")
        self.assertEqual(registry["chain_probability"], "not_estimated")
        self.assertEqual(registry["establishment"], "not_estimated")
        self.assertEqual([s["id"] for s in registry["stages"]][4], "link5")

    def test_exact_caimi_10_cycles_returns_measured_yields(self):
        result = evaluate_scenario(exact_caimi())
        self.assertEqual(result.verdict, "measured")
        self.assertEqual(result.yields, YIELDS_10_CYCLES)
        self.assertEqual(result.yields["G"]["yield_percent"], 70)
        self.assertEqual(result.yields["A"]["yield_percent"], 33)
        self.assertEqual(result.yields["C"]["yield_percent"], 32)
        self.assertEqual(result.yields["U"]["yield_percent"], 25)
        self.assertEqual(result.yields["AUGC"]["yield_percent"], 36)

    def test_one_cycle_returns_only_single_drying_yields(self):
        result = evaluate_scenario(exact_caimi(cycles=1))
        self.assertEqual(result.verdict, "measured")
        self.assertEqual(result.yields, YIELDS_1_CYCLE)
        self.assertEqual(result.yields["G"]["yield_percent"], 65)
        self.assertEqual(result.yields["C"]["yield_percent"], 28)
        self.assertEqual(result.yields["A"]["yield_percent"], 17)
        self.assertEqual(result.yields["U"]["yield_percent"], 19)
        # No 10-cycle value may appear in the 1-cycle yield text or yields.
        self.assertNotIn("AUGC", result.yields)
        self.assertNotIn("70", result.yield_note)
        self.assertNotIn("36%", result.yield_note)

    def test_ph_11_is_inside_the_gate_ph_115_is_not(self):
        self.assertEqual(evaluate_scenario(exact_caimi(ph=11.0)).verdict, "measured")
        result = evaluate_scenario(exact_caimi(ph=11.5))
        self.assertEqual(result.verdict, "never_tested")
        self.assertIsNone(result.yields)
        self.assertEqual(result.yield_note, NO_YIELD)

    def test_ph_65_is_a_blocker_not_a_warning(self):
        result = evaluate_scenario(exact_caimi(ph=6.5))
        self.assertEqual(result.verdict, "blocked")
        self.assertIsNone(result.yields)
        self.assertTrue(any("negligenciável" in b or "negligible" in b for b in result.blockers))

    def test_ph_77_phoenix_is_never_tested(self):
        result = evaluate_scenario(exact_caimi(ph=7.7))
        self.assertEqual(result.verdict, "never_tested")
        self.assertIsNone(result.yields)
        self.assertEqual(result.yield_note, NO_YIELD)

    def test_powner_crude_origin_blocks(self):
        result = evaluate_scenario(exact_caimi(origin="powner_crude"))
        self.assertEqual(result.verdict, "blocked")
        self.assertIsNone(result.yields)

    def test_powner_purified_origin_also_blocks(self):
        result = evaluate_scenario(exact_caimi(origin="powner_purified"))
        self.assertEqual(result.verdict, "blocked")
        self.assertIsNone(result.yields)

    def test_phosphate_medium_blocks(self):
        for medium in ("phosphate_1M", "phosphate_urea_formamide"):
            result = evaluate_scenario(exact_caimi(medium=medium))
            self.assertEqual(result.verdict, "blocked", medium)
            self.assertIsNone(result.yields)

    def test_phoenix_perchlorate_medium_blocks(self):
        result = evaluate_scenario(exact_caimi(medium="phoenix_salts"))
        self.assertEqual(result.verdict, "blocked")
        self.assertIsNone(result.yields)

    def test_concentration_8mm_is_never_tested_not_a_yield(self):
        result = evaluate_scenario(exact_caimi(concentration_mM=8.0))
        self.assertEqual(result.verdict, "never_tested")
        self.assertIsNone(result.yields)
        self.assertTrue(any("8 mM" in w for w in result.warnings))

    def test_concentration_20mm_and_10mm_are_never_tested(self):
        for conc in (20.0, 10.0):
            result = evaluate_scenario(exact_caimi(concentration_mM=conc))
            self.assertEqual(result.verdict, "never_tested", conc)
            self.assertIsNone(result.yields)

    def test_zero_and_twenty_cycles_are_never_tested(self):
        for cycles in (0, 2, 20, 30):
            result = evaluate_scenario(exact_caimi(cycles=cycles))
            self.assertEqual(result.verdict, "never_tested", cycles)
            self.assertIsNone(result.yields)


class ChainWholeTests(unittest.TestCase):
    def test_chain_is_never_complete_even_for_exact_caimi(self):
        chain = evaluate_chain(exact_caimi())
        self.assertFalse(chain["chain_complete"])
        self.assertEqual(chain["bottleneck"], "link5")
        self.assertEqual(chain["global_probability"], "not_estimated")
        link5 = [link for link in chain["links"] if link["id"] == "link5"][0]
        self.assertEqual(link5["status"], "not_estimable")
        link6 = [link for link in chain["links"] if link["id"] == "link6"][0]
        self.assertEqual(link6["status"], "measured")

    def test_chain_link5_is_never_tested_in_a_blocked_scenario_too(self):
        chain = evaluate_chain(exact_caimi(origin="powner_crude", ph=6.5))
        self.assertFalse(chain["chain_complete"])
        self.assertEqual(chain["link6"]["verdict"], "blocked")


class DomainTests(unittest.TestCase):
    def test_registry_rejects_a_global_probability(self):
        registry = load_registry(REGISTRY_PATH)
        registry = dict(registry)
        registry["global_probability"] = "estimated"
        with self.assertRaisesRegex(ValidationError, "probabilidade global"):
            from aetheria_nucleoside.domain import validate_registry

            validate_registry(registry)

    def test_scenario_rejects_assumption_without_note(self):
        registry = load_registry(REGISTRY_PATH)
        scenario = {
            "id": "x",
            "label": "X",
            "inputs": {
                "oligomerization.ph": {
                    "value": 10.0,
                    "unit": "pH",
                    "evidence_kind": "user_assumption",
                }
            },
        }
        with self.assertRaisesRegex(ValidationError, "justificativa"):
            validate_scenario(scenario, registry)

    def test_scenario_rejects_unknown_parameter_and_wrong_unit(self):
        registry = load_registry(REGISTRY_PATH)
        with self.assertRaisesRegex(ValidationError, "desconhecido"):
            validate_scenario(
                {"id": "x", "label": "X", "inputs": {"nope": {"value": 1, "unit": "pH", "evidence_kind": "experiment", "source_id": "S02"}}},
                registry,
            )
        with self.assertRaisesRegex(ValidationError, "conversões implícitas"):
            validate_scenario(
                {"id": "x", "label": "X", "inputs": {"oligomerization.ph": {"value": 10.0, "unit": "mM", "evidence_kind": "experiment", "source_id": "S02"}}},
                registry,
            )

    def test_comparison_compares_inputs_but_never_computes_outcome(self):
        registry = load_registry(REGISTRY_PATH)
        base = {
            "oligomerization.ph": {"value": 10.0, "unit": "pH", "evidence_kind": "experiment", "source_id": "S02"},
            "oligomerization.concentration_mM": {"value": 50.0, "unit": "mM", "evidence_kind": "experiment", "source_id": "S02"},
            "oligomerization.cycles": {"value": 10, "unit": "adimensional", "evidence_kind": "experiment", "source_id": "S02"},
            "oligomerization.medium": {"value": "water_koh", "unit": "categoria", "evidence_kind": "experiment", "source_id": "S02"},
            "transfer.origin": {"value": "commercial", "unit": "categoria", "evidence_kind": "experiment", "source_id": "S02"},
        }
        left = {"id": "a", "label": "A", "inputs": dict(base)}
        right_inputs = dict(base)
        right_inputs["oligomerization.ph"] = {"value": 7.7, "unit": "pH", "evidence_kind": "extrapolation", "source_id": "S02", "assumption_note": "pH de Phoenix, nunca testado neste protocolo"}
        right = {"id": "b", "label": "B", "inputs": right_inputs}
        rows = compare_scenarios(left, right, registry)
        ph_row = [r for r in rows if r["parameter_id"] == "oligomerization.ph"][0]
        self.assertEqual(ph_row["relation"], "different_declared_values")
        self.assertIsNone(ph_row["physical_outcome"])

    def test_sensitivity_reports_conditional_endpoint_spans_only(self):
        metadata = {
            "name": "test-only linear model",
            "version": "fixture-1",
            "equation_or_algorithm": "y = 2*x + z",
            "output_unit": "unit",
            "source_ids": ["S02"],
            "assumptions": ["synthetic test fixture, not a physical model"],
        }
        result = one_at_a_time_endpoint_sensitivity(
            lambda values: 2 * values["x"] + values["z"],
            model_metadata=metadata,
            baseline={"x": 2, "z": 1},
            bounds={
                "x": {"low": 1, "high": 4, "unit": "m", "evidence_kind": "user_assumption", "assumption_note": "test only", "range_interpretation": "user_assumption"},
                "z": {"low": 0, "high": 2, "unit": "s", "evidence_kind": "observation", "source_id": "S02", "range_interpretation": "reported_range"},
            },
        )
        self.assertEqual(result["results"][0]["parameter_id"], "x")
        self.assertEqual(result["results"][0]["endpoint_span"], 6)
        self.assertEqual(result["ranking_scope"], "local_conditional_only")


if __name__ == "__main__":
    unittest.main()
