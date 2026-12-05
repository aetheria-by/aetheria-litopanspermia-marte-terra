from __future__ import annotations

import csv
import io
import json
import math
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "f_bur.py"
sys.path.insert(0, str(ROOT / "tools"))

from f_bur import _sensitivity_grid, calculate_f_bur, main  # noqa: E402

BASE_ARGS = [
    "--beta", "3.5",
    "--gamma", "3",
    "--r-min-m", "0.01",
    "--r-max-sh-m", "1",
    "--d-min-m", "0.05", "0.50",
]

INTERPRETATION = (
    "F_bur is a model-derived protected fraction under the stated "
    "assumptions of Turyshev (2026) Eqs. (19)-(21). It is not a "
    "survival probability nor a probability of establishment."
)


def run_cli(*extra: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *BASE_ARGS, *extra],
        check=False,
        capture_output=True,
        text=True,
    )


class DefaultGridTests(unittest.TestCase):
    def test_default_grid_is_supplied_beta_times_documented_gammas(self) -> None:
        rows = _sensitivity_grid(
            beta=3.5, gamma=3.0, r_min=0.01, r_max_sh=1.0, d_mins=[0.05, 0.50]
        )
        self.assertEqual(len(rows), 4)  # 1 beta x 2 gammas x 2 depths
        self.assertEqual({row["beta"] for row in rows}, {3.5})
        self.assertEqual({row["gamma"] for row in rows}, {2.0, 3.0})
        self.assertTrue(all(row["case"] == "documented" for row in rows))
        # No auto-generated beta +- 0.5 and no gamma 3.5.
        self.assertNotIn(3.0, {row["beta"] for row in rows})
        self.assertNotIn(4.0, {row["beta"] for row in rows})
        self.assertNotIn(3.5, {row["gamma"] for row in rows})

    def test_default_grid_with_non_documented_beta_is_exploratory(self) -> None:
        rows = _sensitivity_grid(
            beta=4.0, gamma=3.0, r_min=0.01, r_max_sh=1.0, d_mins=[0.05]
        )
        self.assertEqual({row["beta"] for row in rows}, {4.0})
        self.assertEqual({row["gamma"] for row in rows}, {2.0, 3.0})
        # The supplied beta is kept as the reference point, not dropped,
        # but its rows are outside the documented cases.
        self.assertTrue(all(row["case"] == "exploratory" for row in rows))


class ExplicitValuesTests(unittest.TestCase):
    def test_explicit_betas_and_gammas_marked_exploratory(self) -> None:
        rows = _sensitivity_grid(
            beta=3.5,
            gamma=3.0,
            r_min=0.01,
            r_max_sh=1.0,
            d_mins=[0.05],
            sensitivity_betas=[3.0, 4.0],
            sensitivity_gammas=[3.5],
        )
        self.assertEqual({row["beta"] for row in rows}, {3.0, 3.5, 4.0})
        self.assertEqual({row["gamma"] for row in rows}, {2.0, 3.0, 3.5})
        documented = [row for row in rows if row["case"] == "documented"]
        self.assertEqual(len(documented), 2)  # beta 3.5 x gamma 2, 3
        self.assertTrue(
            all(row["beta"] == 3.5 and row["gamma"] in (2.0, 3.0) for row in documented)
        )
        exploratory = [row for row in rows if row["case"] == "exploratory"]
        self.assertEqual(len(exploratory), len(rows) - 2)
        # No other automatic values appear.
        self.assertNotIn(2.5, {row["beta"] for row in rows})
        self.assertNotIn(4.5, {row["beta"] for row in rows})

    def test_duplicate_explicit_values_are_deduplicated(self) -> None:
        rows = _sensitivity_grid(
            beta=3.5,
            gamma=3.0,
            r_min=0.01,
            r_max_sh=1.0,
            d_mins=[0.05],
            sensitivity_betas=[3.0, 3.0, 3.5],
            sensitivity_gammas=[3.0, 3.0, 2.0],
        )
        self.assertEqual(len(rows), 4)  # betas {3.0, 3.5} x gammas {2.0, 3.0}
        keys = [(row["beta"], row["gamma"], row["d_min_m"]) for row in rows]
        self.assertEqual(len(keys), len(set(keys)))

    def test_nonfinite_explicit_values_raise(self) -> None:
        for bad in (math.inf, math.nan):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    _sensitivity_grid(
                        beta=3.5, gamma=3.0, r_min=0.01, r_max_sh=1.0,
                        d_mins=[0.05], sensitivity_betas=[bad],
                    )
                with self.assertRaises(ValueError):
                    _sensitivity_grid(
                        beta=3.5, gamma=3.0, r_min=0.01, r_max_sh=1.0,
                        d_mins=[0.05], sensitivity_gammas=[bad],
                    )

    def test_invalid_negative_depth_raises(self) -> None:
        with self.assertRaises(ValueError):
            _sensitivity_grid(
                beta=3.5, gamma=3.0, r_min=0.01, r_max_sh=1.0, d_mins=[-0.1]
            )


class PointToPointTests(unittest.TestCase):
    def test_every_sensitivity_row_matches_single_point(self) -> None:
        rows = _sensitivity_grid(
            beta=4.0,
            gamma=2.5,
            r_min=0.01,
            r_max_sh=1.0,
            d_mins=[0.05, 0.50],
            sensitivity_betas=[3.0, 3.5],
            sensitivity_gammas=[2.5, 3.5],
        )
        # gamma 2.5 must be listed explicitly in the grid call; it is.
        for row in rows:
            expected = calculate_f_bur(
                beta=row["beta"], gamma=row["gamma"],
                r_min=0.01, r_max_sh=1.0, d_min=row["d_min_m"],
            )
            with self.subTest(row=row):
                self.assertAlmostEqual(row["f_bur"], expected, places=12)


class CliFormatTests(unittest.TestCase):
    def test_cli_json_default_sensitivity(self) -> None:
        completed = run_cli("--sensitivity", "--format", "json")
        self.assertEqual(completed.returncode, 0, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertEqual(payload["interpretation"], INTERPRETATION)
        self.assertTrue(payload["parameters"]["sensitivity"])
        self.assertIn("sensitivity_note", payload)
        note = payload["sensitivity_note"]
        self.assertIn("outside the cases documented in this tool's docs", note)
        self.assertIn("not that the values lack grounding in other literature", note)
        self.assertIn("supplied --beta", note)
        self.assertIn("--sensitivity-betas", note)
        self.assertIn("--sensitivity-gammas", note)
        self.assertNotIn("not established references", note)
        self.assertEqual(payload["parameters"]["sensitivity_betas"], [3.5])
        self.assertEqual(payload["parameters"]["sensitivity_gammas"], [2.0, 3.0])
        self.assertEqual(len(payload["results"]), 4)
        self.assertTrue(all(r["case"] == "documented" for r in payload["results"]))
        for row in payload["results"]:
            expected = calculate_f_bur(
                beta=row["beta"], gamma=row["gamma"],
                r_min=0.01, r_max_sh=1.0, d_min=row["d_min_m"],
            )
            self.assertAlmostEqual(row["f_bur"], expected, places=12)

    def test_cli_csv_default_sensitivity_has_case_column(self) -> None:
        completed = run_cli("--sensitivity")
        self.assertEqual(completed.returncode, 0, completed.stderr)
        rows = list(csv.reader(io.StringIO(completed.stdout)))
        self.assertEqual(
            rows[0],
            ["beta", "gamma", "r_min_m", "r_max_sh_m", "d_min_m", "f_bur", "case", "interpretation"],
        )
        self.assertEqual(len(rows), 5)  # header + 4 data rows
        self.assertTrue(all(row[6] == "documented" for row in rows[1:]))
        self.assertTrue(all(row[7] == "F_bur is not a survival probability nor a probability of establishment" for row in rows[1:]))
        self.assertEqual({row[0] for row in rows[1:]}, {"3.5"})
        self.assertEqual({row[1] for row in rows[1:]}, {"2.0", "3.0"})

    def test_cli_preserves_nearby_beta_float_as_exploratory(self) -> None:
        completed = run_cli("--beta", "3.5000004", "--sensitivity", "--format", "json")
        self.assertEqual(completed.returncode, 0, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertEqual(payload["parameters"]["beta"], 3.5000004)
        self.assertEqual(payload["parameters"]["sensitivity_betas"], [3.5000004])
        self.assertTrue(all(row["case"] == "exploratory" for row in payload["results"]))
        self.assertIn("supplied via --beta", payload["sensitivity_note"])

    def test_nearby_explicit_gammas_remain_distinct_in_csv_and_json(self) -> None:
        cli = run_cli("--sensitivity", "--sensitivity-gammas", "3.0000001", "3.0000002")
        self.assertEqual(cli.returncode, 0, cli.stderr)
        rows = list(csv.reader(io.StringIO(cli.stdout)))
        self.assertIn("3.0000001", {row[1] for row in rows[1:]})
        self.assertIn("3.0000002", {row[1] for row in rows[1:]})
        json_run = run_cli("--sensitivity", "--sensitivity-gammas", "3.0000001", "3.0000002", "--format", "json")
        payload = json.loads(json_run.stdout)
        self.assertEqual(payload["parameters"]["sensitivity_gammas"], [2.0, 3.0, 3.0000001, 3.0000002])
        self.assertTrue(all(row["case"] == "exploratory" for row in payload["results"] if row["gamma"] > 3))

    def test_adjacent_float_sensitivity_parameters_round_trip_in_csv(self) -> None:
        values = ["3.000000000000001", "3.000000000000002"]
        cli = run_cli("--sensitivity", "--sensitivity-gammas", *values)
        self.assertEqual(cli.returncode, 0, cli.stderr)
        rows = list(csv.reader(io.StringIO(cli.stdout)))
        gamma_cells = {row[1] for row in rows[1:]}
        self.assertTrue(set(values).issubset(gamma_cells))
        reparsed = {float(value) for value in gamma_cells}
        self.assertIn(float(values[0]), reparsed)
        self.assertIn(float(values[1]), reparsed)
        self.assertNotEqual(float(values[0]), float(values[1]))

    def test_cli_json_and_csv_explicit_values(self) -> None:
        extra = [
            "--sensitivity",
            "--sensitivity-betas", "3.0", "4.0",
            "--sensitivity-gammas", "3.5",
            "--format", "json",
        ]
        completed = run_cli(*extra)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertEqual(payload["parameters"]["sensitivity_betas"], [3.0, 3.5, 4.0])
        self.assertEqual(payload["parameters"]["sensitivity_gammas"], [2.0, 3.0, 3.5])
        self.assertIn("Exploratory betas used", payload["sensitivity_note"])
        cases = {(r["beta"], r["gamma"]): r["case"] for r in payload["results"]}
        self.assertEqual(cases[(3.5, 2.0)], "documented")
        self.assertEqual(cases[(3.5, 3.0)], "documented")
        self.assertEqual(cases[(3.0, 3.0)], "exploratory")
        self.assertEqual(cases[(3.5, 3.5)], "exploratory")

        completed_csv = run_cli(
            "--sensitivity",
            "--sensitivity-betas", "3.0", "4.0",
            "--sensitivity-gammas", "3.5",
        )
        self.assertEqual(completed_csv.returncode, 0, completed_csv.stderr)
        rows = list(csv.reader(io.StringIO(completed_csv.stdout)))
        self.assertEqual(len(rows), 1 + 3 * 3 * 2)  # header + betas x gammas x depths
        by_key = {(r[0], r[1]): r[6] for r in rows[1:]}
        self.assertEqual(by_key[("3.5", "2.0")], "documented")
        self.assertEqual(by_key[("4.0", "3.5")], "exploratory")


class CliValidationTests(unittest.TestCase):
    def test_nearby_gamma_does_not_satisfy_exact_explicit_list(self) -> None:
        completed = run_cli("--gamma", "3.0000001", "--sensitivity", "--sensitivity-gammas", "3.0000002")
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("3.0000001", completed.stderr)
        self.assertIn("--sensitivity-gammas", completed.stderr)

    def test_supplied_gamma_outside_documented_requires_explicit_listing(self) -> None:
        completed = subprocess.run(
            [
                sys.executable, str(SCRIPT),
                "--beta", "3.5", "--gamma", "3.5",
                "--r-min-m", "0.01", "--r-max-sh-m", "1",
                "--d-min-m", "0.05", "--sensitivity",
            ],
            check=False, capture_output=True, text=True,
        )
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("3.5", completed.stderr)
        self.assertIn("--sensitivity-gammas", completed.stderr)

        ok = subprocess.run(
            [
                sys.executable, str(SCRIPT),
                "--beta", "3.5", "--gamma", "3.5",
                "--r-min-m", "0.01", "--r-max-sh-m", "1",
                "--d-min-m", "0.05", "--sensitivity",
                "--sensitivity-gammas", "3.5", "--format", "json",
            ],
            check=False, capture_output=True, text=True,
        )
        self.assertEqual(ok.returncode, 0, ok.stderr)
        payload = json.loads(ok.stdout)
        self.assertTrue(
            any(r["gamma"] == 3.5 and r["case"] == "exploratory" for r in payload["results"])
        )

    def test_explicit_options_require_sensitivity(self) -> None:
        completed = run_cli("--sensitivity-betas", "3.0")
        self.assertNotEqual(completed.returncode, 0)
        self.assertIn("--sensitivity", completed.stderr)


class CompatibilityTests(unittest.TestCase):
    def test_single_point_csv_unchanged(self) -> None:
        completed = run_cli()
        self.assertEqual(completed.returncode, 0, completed.stderr)
        rows = list(csv.reader(io.StringIO(completed.stdout)))
        self.assertEqual(
            rows[0], ["beta", "gamma", "r_min_m", "r_max_sh_m", "d_min_m", "f_bur"]
        )
        # Fiducial values from the docs (beta 3.5, gamma 3).
        self.assertAlmostEqual(float(rows[1][5]), 0.480, delta=5e-4)
        self.assertAlmostEqual(float(rows[2][5]), 1.36e-2, delta=5e-5)
        for row in rows[1:]:
            self.assertEqual(row[0], "3.5")
            self.assertEqual(row[1], "3")

    def test_single_point_json_has_interpretation_but_no_sensitivity_note(self) -> None:
        completed = run_cli("--format", "json")
        self.assertEqual(completed.returncode, 0, completed.stderr)
        payload = json.loads(completed.stdout)
        self.assertEqual(payload["interpretation"], INTERPRETATION)
        self.assertFalse(payload["parameters"]["sensitivity"])
        self.assertNotIn("sensitivity_note", payload)
        self.assertNotIn("sensitivity_betas", payload["parameters"])
        self.assertEqual(len(payload["results"]), 2)
        self.assertNotIn("case", payload["results"][0])
        # Note: single-point JSON differs from the pre-patch tool only by
        # the intentional interpretation/sensitivity keys added in the
        # published patch; CSV single-point output is byte-identical.


if __name__ == "__main__":
    unittest.main()
