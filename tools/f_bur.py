#!/usr/bin/env python3
"""Calculate the survival-weighted buried fraction F_bur.

The model follows Turyshev (2026), arXiv:2604.03916v3, Eqs. (19)--(21).
It uses only the Python standard library and evaluates the defining integrals
with adaptive Simpson quadrature after scaling radii by R_max,sh.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from collections.abc import Callable, Sequence

SOURCE_URL = "https://arxiv.org/html/2604.03916v3"
MODEL_NAME = "Turyshev (2026), arXiv:2604.03916v3, Eqs. (19)--(21)"


def _finite_float(name: str, value: float) -> float:
    """Return a finite float, rejecting booleans and non-numeric values."""
    if isinstance(value, bool):
        raise ValueError(f"{name} must be a finite real number")
    try:
        result = float(value)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f"{name} must be a finite real number") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result


def _adaptive_simpson(
    function: Callable[[float], float],
    *,
    relative_tolerance: float = 1e-11,
    max_depth: int = 24,
) -> float:
    """Integrate a smooth function on [0, 1] with adaptive Simpson quadrature."""
    left, right = 0.0, 1.0
    middle = 0.5
    f_left = function(left)
    f_middle = function(middle)
    f_right = function(right)
    whole = (f_left + 4.0 * f_middle + f_right) / 6.0
    if not all(math.isfinite(v) for v in (f_left, f_middle, f_right, whole)):
        raise ValueError("parameters exceed the finite range of double-precision arithmetic")
    if whole <= 0.0:
        return 0.0

    tolerance = max(abs(whole) * relative_tolerance, 1e-300)

    def refine(
        a: float,
        b: float,
        fa: float,
        fm: float,
        fb: float,
        estimate: float,
        local_tolerance: float,
        depth: int,
    ) -> float:
        m = (a + b) / 2.0
        lm = (a + m) / 2.0
        rm = (m + b) / 2.0
        f_lm = function(lm)
        f_rm = function(rm)
        left_estimate = (m - a) * (fa + 4.0 * f_lm + fm) / 6.0
        right_estimate = (b - m) * (fm + 4.0 * f_rm + fb) / 6.0
        difference = left_estimate + right_estimate - estimate

        if abs(difference) <= 15.0 * local_tolerance:
            return left_estimate + right_estimate + difference / 15.0
        if depth == 0:
            raise ArithmeticError("adaptive quadrature did not converge; check the parameter range")
        return refine(
            a,
            m,
            fa,
            f_lm,
            fm,
            left_estimate,
            local_tolerance / 2.0,
            depth - 1,
        ) + refine(
            m,
            b,
            fm,
            f_rm,
            fb,
            right_estimate,
            local_tolerance / 2.0,
            depth - 1,
        )

    result = refine(
        left,
        right,
        f_left,
        f_middle,
        f_right,
        whole,
        tolerance,
        max_depth,
    )
    if not math.isfinite(result):
        raise ValueError("parameters exceed the finite range of double-precision arithmetic")
    return result


def calculate_f_bur(
    *,
    beta: float,
    r_min: float,
    r_max_sh: float,
    d_min: float,
    gamma: float = 3.0,
) -> float:
    """Calculate F_bur as a fraction in [0, 1].

    All radii and depths must use the same unit.  ``gamma=3`` is the
    volume-loaded case in Eq. (20); other finite values apply the loading
    exponent in the generalisation of Eq. (21), including ``gamma=2`` for an
    area-weighted sensitivity case.
    """
    beta = _finite_float("beta", beta)
    gamma = _finite_float("gamma", gamma)
    r_min = _finite_float("r_min", r_min)
    r_max_sh = _finite_float("r_max_sh", r_max_sh)
    d_min = _finite_float("d_min", d_min)

    if r_min <= 0.0:
        raise ValueError("r_min must be greater than zero")
    if r_max_sh <= r_min:
        raise ValueError("r_max_sh must be greater than r_min")
    if d_min < 0.0:
        raise ValueError("d_min must not be negative")

    loading_power = gamma - beta
    if not math.isfinite(loading_power):
        raise ValueError("gamma - beta must be finite")

    if d_min == 0.0:
        return 1.0
    if d_min >= r_max_sh:
        return 0.0

    # The ratio form makes the result invariant under a common change of units.
    x_min = r_min / r_max_sh
    delta = d_min / r_max_sh
    if x_min <= 0.0 or x_min >= 1.0:
        raise ValueError("r_min / r_max_sh is outside the representable range")

    exponent = loading_power + 1.0
    if exponent == 0.0:
        denominator = -math.log(x_min)
    else:
        z = exponent * math.log(x_min)
        try:
            denominator = -math.expm1(z) / exponent
        except OverflowError as exc:
            raise ValueError("parameters exceed the finite range of double-precision arithmetic") from exc
    if not math.isfinite(denominator) or denominator <= 0.0:
        raise ValueError("the normalising integral is outside the finite numeric range")

    if delta >= x_min:
        # Let x = delta + (1-delta)u. This factors out the cubic zero at
        # the burial threshold and remains stable when d_min is near R_max.
        width = 1.0 - delta

        def scaled_numerator(u: float) -> float:
            x = delta + width * u
            return u**3 * x ** (loading_power - 3.0)

        numerator = width**4 * _adaptive_simpson(scaled_numerator)
    else:
        # No carrier is cut off by the threshold; map [x_min, 1] to [0, 1].
        width = 1.0 - x_min

        def scaled_numerator(u: float) -> float:
            x = x_min + width * u
            protected_share = 1.0 - delta / x
            return width * x**loading_power * protected_share**3

        numerator = _adaptive_simpson(scaled_numerator)

    if not math.isfinite(numerator):
        raise ValueError("the numerator integral is outside the finite numeric range")
    fraction = numerator / denominator
    # Round-off at the boundaries must not report a value outside a fraction.
    if fraction < -1e-10 or fraction > 1.0 + 1e-10:
        raise ArithmeticError("computed F_bur fell outside [0, 1]; check the numeric range")
    return min(1.0, max(0.0, fraction))


def _format_float(value: float) -> str:
    return format(value, ".12g")


def _format_sensitivity_parameter(value: float) -> str:
    """Serialize sensitivity parameters with a lossless float round trip."""
    return repr(value)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Calculate Turyshev's survival-weighted buried fraction F_bur.",
        epilog=(
            "Example: python3 tools/f_bur.py --beta 3.5 --gamma 3 "
            "--r-min-m 0.01 --r-max-sh-m 1 --d-min-m 0.05 0.10 0.50 1.00"
        ),
    )
    parser.add_argument("--beta", required=True, type=float, help="spectrum index beta")
    parser.add_argument(
        "--gamma",
        type=float,
        default=3.0,
        help="biological-loading exponent gamma (default: 3, volume-loaded)",
    )
    parser.add_argument("--r-min-m", required=True, type=float, help="minimum carrier radius, metres")
    parser.add_argument(
        "--r-max-sh-m", required=True, type=float, help="maximum lightly shocked radius, metres"
    )
    parser.add_argument(
        "--d-min-m",
        required=True,
        nargs="+",
        type=float,
        help="one or more minimum protected depths, metres",
    )
    parser.add_argument("--format", choices=("csv", "json"), default="csv", help="output format")
    parser.add_argument(
        "--sensitivity",
        action="store_true",
        help=(
            "Run a sensitivity grid at the supplied beta (reference point) "
            "with gamma in {2.0, 3.0}, the cases documented in this tool's "
            "docs (gamma=2 area-weighted, gamma=3 volume-loaded). "
            "Additional values are included only when passed explicitly "
            "with --sensitivity-betas / --sensitivity-gammas, and are "
            "marked exploratory. Does not replace the single-point "
            "calculation when omitted."
        ),
    )
    parser.add_argument(
        "--sensitivity-betas",
        nargs="+",
        type=float,
        default=None,
        help=(
            "Extra beta values for --sensitivity mode only. "
            "Rows with a beta other than 3.5 are marked exploratory: "
            "outside the cases documented in this tool's docs."
        ),
    )
    parser.add_argument(
        "--sensitivity-gammas",
        nargs="+",
        type=float,
        default=None,
        help=(
            "Extra gamma values for --sensitivity mode only. "
            "Rows with a gamma other than 2.0 or 3.0 are marked "
            "exploratory: outside the cases documented in this tool's docs."
        ),
    )
    return parser


DOCUMENTED_BETA = 3.5
DOCUMENTED_GAMMAS = (2.0, 3.0)


def _sensitivity_grid(
    *,
    beta: float,
    gamma: float,
    r_min: float,
    r_max_sh: float,
    d_mins: Sequence[float],
    sensitivity_betas: Sequence[float] | None = None,
    sensitivity_gammas: Sequence[float] | None = None,
) -> list[dict]:
    """Return F_bur for the documented sensitivity grid plus explicit extras.

    The grid always contains the supplied beta (reference point) with
    gamma in {2.0, 3.0}. Extra values come only from the explicit
    --sensitivity-betas / --sensitivity-gammas lists. A row is
    "documented" only when beta is 3.5 and gamma is 2.0 or 3.0, the
    cases documented in this tool's docs; every other row is
    "exploratory", meaning only that it lies outside those documented
    cases, not that the value lacks grounding in other literature.
    """
    reference_beta = _finite_float("beta", beta)
    _finite_float("gamma", gamma)
    # Preserve supplied finite floats; nearby inputs are distinct values.
    betas = sorted(
        {reference_beta}
        | {_finite_float("sensitivity beta", b) for b in sensitivity_betas or []}
    )
    gammas = sorted(
        set(DOCUMENTED_GAMMAS)
        | {_finite_float("sensitivity gamma", g) for g in sensitivity_gammas or []}
    )
    rows: list[dict] = []
    for b in betas:
        for g in gammas:
            for d in d_mins:
                case = "documented" if b == DOCUMENTED_BETA and g in DOCUMENTED_GAMMAS else "exploratory"
                rows.append(
                    {
                        "beta": b,
                        "gamma": g,
                        "d_min_m": d,
                        "f_bur": calculate_f_bur(
                            beta=b,
                            gamma=g,
                            r_min=r_min,
                            r_max_sh=r_max_sh,
                            d_min=d,
                        ),
                        "case": case,
                    }
                )
    return rows


def _sensitivity_note(*, results: Sequence[dict]) -> str:
    """Describe the grid composition and the meaning of exploratory rows."""
    betas = sorted({row["beta"] for row in results})
    gammas = sorted({row["gamma"] for row in results})
    exploratory_betas = [b for b in betas if b != DOCUMENTED_BETA]
    exploratory_gammas = [g for g in gammas if g not in DOCUMENTED_GAMMAS]
    note = (
        "Sensitivity grid: supplied beta (reference point, supplied via --beta) with gamma in "
        "{2.0, 3.0}, the cases documented in this tool's docs "
        "(beta=3.5 with gamma=2 area-weighted and gamma=3 volume-loaded). "
        "Rows marked exploratory lie outside those documented cases; that "
        "means only that they are outside the cases documented in this "
        "tool's docs, not that the values lack grounding in other "
        "literature. Exploratory beta values come from the supplied --beta "
        "reference point or the explicit --sensitivity-betas list; "
        "exploratory gamma values come from the explicit --sensitivity-gammas "
        "list."
    )
    if exploratory_betas or exploratory_gammas:
        note += f" Exploratory betas used: {exploratory_betas}; exploratory gammas used: {exploratory_gammas}."
    else:
        note += " No exploratory values were used."
    return note


def main(argv: Sequence[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    if (args.sensitivity_betas is not None or args.sensitivity_gammas is not None) and not args.sensitivity:
        parser.error("--sensitivity-betas and --sensitivity-gammas require --sensitivity")
    if args.sensitivity:
        # Do not silently discard a supplied --gamma outside the
        # documented cases: it must be listed explicitly.
        try:
            supplied_gamma = _finite_float("gamma", args.gamma)
        except ValueError as exc:
            parser.error(str(exc))
        try:
            explicit_gammas = {_finite_float("sensitivity gamma", g) for g in args.sensitivity_gammas or []}
        except ValueError as exc:
            parser.error(str(exc))
        if supplied_gamma not in DOCUMENTED_GAMMAS and supplied_gamma not in explicit_gammas:
            parser.error(
                f"--gamma {supplied_gamma} is outside the documented cases "
                "(gamma in {2.0, 3.0}) for this tool; pass it explicitly "
                "with --sensitivity-gammas to include it as an exploratory value"
            )
    try:
        if args.sensitivity:
            results = _sensitivity_grid(
                beta=args.beta,
                gamma=args.gamma,
                r_min=args.r_min_m,
                r_max_sh=args.r_max_sh_m,
                d_mins=args.d_min_m,
                sensitivity_betas=args.sensitivity_betas,
                sensitivity_gammas=args.sensitivity_gammas,
            )
        else:
            results = [
                {
                    "d_min_m": depth,
                    "f_bur": calculate_f_bur(
                        beta=args.beta,
                        gamma=args.gamma,
                        r_min=args.r_min_m,
                        r_max_sh=args.r_max_sh_m,
                        d_min=depth,
                    ),
                }
                for depth in args.d_min_m
            ]
    except (ArithmeticError, ValueError) as exc:
        parser.error(str(exc))

    if args.format == "json":
        payload = {
            "model": MODEL_NAME,
            "source": SOURCE_URL,
            "parameters": {
                "beta": args.beta,
                "gamma": args.gamma,
                "r_min_m": args.r_min_m,
                "r_max_sh_m": args.r_max_sh_m,
                "sensitivity": args.sensitivity,
            },
            "interpretation": "F_bur is a model-derived protected fraction under the stated assumptions of Turyshev (2026) Eqs. (19)-(21). It is not a survival probability nor a probability of establishment.",
            "results": results,
        }
        if args.sensitivity:
            payload["sensitivity_note"] = _sensitivity_note(results=results)
            payload["parameters"]["sensitivity_betas"] = sorted({row["beta"] for row in results})
            payload["parameters"]["sensitivity_gammas"] = sorted({row["gamma"] for row in results})
        print(json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False))
    else:
        writer = csv.writer(sys.stdout, lineterminator="\n")
        if args.sensitivity:
            writer.writerow(("beta", "gamma", "r_min_m", "r_max_sh_m", "d_min_m", "f_bur", "case", "interpretation"))
            for result in results:
                writer.writerow(
                    [_format_sensitivity_parameter(result["beta"]), _format_sensitivity_parameter(result["gamma"])]
                    + [_format_float(value) for value in (args.r_min_m, args.r_max_sh_m, result["d_min_m"], result["f_bur"])]
                    + [result["case"], "F_bur is not a survival probability nor a probability of establishment"]
                )
        else:
            writer.writerow(("beta", "gamma", "r_min_m", "r_max_sh_m", "d_min_m", "f_bur"))
            for result in results:
                writer.writerow(
                    _format_float(value)
                    for value in (
                        args.beta,
                        args.gamma,
                        args.r_min_m,
                        args.r_max_sh_m,
                        result["d_min_m"],
                        result["f_bur"],
                    )
                )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
