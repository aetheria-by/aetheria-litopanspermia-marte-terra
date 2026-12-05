from __future__ import annotations

import json
import math
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "f_bur.py"
sys.path.insert(0, str(ROOT / "tools"))

from f_bur import calculate_f_bur  # noqa: E402


class CalculateFBurTests(unittest.TestCase):
    def setUp(self) -> None:
        self.base = {
            "beta": 3.5,
            "gamma": 3.0,
            "r_min": 0.01,
            "r_max_sh": 1.0,
        }

    def calculate(self, d_min: float, **overrides: float) -> float:
        parameters = self.base | overrides
        return calculate_f_bur(**parameters, d_min=d_min)

    def test_fiducial_values_match_arxiv_table(self) -> None:
        expected = {
            0.05: 0.480,
            0.10: 0.309,
            0.50: 1.36e-2,
            1.00: 0.0,
        }
        tolerances = {
            0.05: 5e-4,
            0.10: 5e-4,
            0.50: 5e-5,
            1.00: 0.0,
        }
        for depth, target in expected.items():
            with self.subTest(d_min=depth):
                self.assertAlmostEqual(
                    self.calculate(depth), target, delta=tolerances[depth]
                )

    def test_gamma_two_area_weighted_case_and_its_reciprocal(self) -> None:
        fraction = self.calculate(0.50, gamma=2.0)
        self.assertAlmostEqual(fraction, 1.595e-3, delta=2e-6)
        self.assertAlmostEqual(1.0 / fraction, 626.97, delta=1.0)
        self.assertGreater(1.0 / fraction, 100.0)

    def test_reciprocal_for_volume_loaded_case_is_about_73_point_4(self) -> None:
        fraction = self.calculate(0.50)
        self.assertAlmostEqual(1.0 / fraction, 73.42, delta=0.1)
        self.assertLess(1.0 / fraction, 100.0)

    def test_zero_protected_depth_preserves_all_loaded_material(self) -> None:
        self.assertEqual(self.calculate(0.0), 1.0)

    def test_depth_at_or_beyond_largest_carrier_returns_zero(self) -> None:
        self.assertEqual(self.calculate(1.0), 0.0)
        self.assertEqual(self.calculate(1.2), 0.0)

    def test_fraction_is_nonincreasing_with_depth(self) -> None:
        values = [self.calculate(depth) for depth in (0.0, 0.05, 0.1, 0.5, 1.0)]
        self.assertTrue(all(a >= b for a, b in zip(values, values[1:])))
        self.assertTrue(all(0.0 <= value <= 1.0 for value in values))

    def test_common_unit_scaling_does_not_change_fraction(self) -> None:
        metres = self.calculate(0.5)
        millimetres = calculate_f_bur(
            beta=3.5,
            gamma=3.0,
            r_min=10.0,
            r_max_sh=1000.0,
            d_min=500.0,
        )
        self.assertAlmostEqual(metres, millimetres, places=12)

    def test_logarithmic_normalisation_case_is_supported(self) -> None:
        # gamma - beta = -1 makes the denominator integral logarithmic.
        value = calculate_f_bur(
            beta=4.0, gamma=3.0, r_min=0.01, r_max_sh=1.0, d_min=0.5
        )
        self.assertTrue(math.isfinite(value))
        self.assertGreaterEqual(value, 0.0)
        self.assertLessEqual(value, 1.0)

    def test_rejects_invalid_radii_depth_and_nonfinite_parameters(self) -> None:
        invalid_cases = (
            {"r_min": 0.0},
            {"r_min": 1.0, "r_max_sh": 1.0},
            {"d_min": -0.1},
            {"beta": math.inf},
            {"gamma": math.nan},
        )
        for changes in invalid_cases:
            with self.subTest(changes=changes):
                parameters = self.base | {"d_min": 0.1} | changes
                with self.assertRaises(ValueError):
                    calculate_f_bur(**parameters)

    def test_cli_emits_machine_readable_json_for_multiple_depths(self) -> None:
        completed = subprocess.run(
            [
                sys.executable,
                str(SCRIPT),
                "--beta",
                "3.5",
                "--gamma",
                "2",
                "--r-min-m",
                "0.01",
                "--r-max-sh-m",
                "1",
                "--d-min-m",
                "0.5",
                "1",
                "--format",
                "json",
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        payload = json.loads(completed.stdout)
        self.assertEqual(len(payload["results"]), 2)
        self.assertAlmostEqual(payload["results"][0]["f_bur"], 1.595e-3, delta=2e-6)
        self.assertEqual(payload["results"][1]["f_bur"], 0.0)
        self.assertIn("arXiv:2604.03916v3", payload["model"])


if __name__ == "__main__":
    unittest.main()
