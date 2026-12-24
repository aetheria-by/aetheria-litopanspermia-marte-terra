<!-- Portuguese is the authoritative original. This file is an English translation. -->

# F_bur, the protected fraction of biologically loaded material

**Languages:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇬🇧<br>**[English (Scotland)](README.en-GB.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|

This directory provides a reproducible tool for calculating the fraction of biological loading which, under Turyshev's geometric model, remains beneath the sacrificial shell of an ejected rock. The calculation follows equations (19)–(21) of version 3 of the preprint and has no external dependencies.

## What is calculated

For a fragment of radius `R` and a minimum protected depth `d_min`, the fraction of its interior which remains beneath the sacrificial shell is

$$
f_{\rm bur}(R,d_{\min})=\Theta(R-d_{\min})\left(1-\frac{d_{\min}}{R}\right)^3.
$$

For a fragment spectrum `dN/dR ∝ R⁻ᵝ`, with biological loading scaling as `Rᵞ`, the tool evaluates

$$
F_{\rm bur}^{(\gamma)}=\frac{\int_{R_{\min}}^{R_{\max,sh}}R^{\gamma-\beta}f_{\rm bur}(R,d_{\min})\,dR}{\int_{R_{\min}}^{R_{\max,sh}}R^{\gamma-\beta}\,dR}.
$$

With `γ = 3`, this is the volume-weighted case in equation (20). With `γ = 2`, it examines the area-weighted sensitivity described by the generalisation in equation (21). The integrals use adaptive Simpson quadrature after radii are scaled by `R_max,sh`, so the result is unchanged by a common change of units.

## What the result does not say

`F_bur` is the fraction of biological loading which the model treats as protected. For `γ = 3`, it is the fraction of biologically loaded volume remaining beneath the sacrificial shell. It is not the probability that an organism survives the full journey, nor the probability of establishment after arrival.

The depth `d_min` is supplied as an input: this program does not derive it from flight time, radiation, shock, atmospheric entry or fragmentation. Nor does it simulate a planetary ejection or an actual spall population.

The index `β = 3.5` is a sensitivity case motivated by collisionally evolved fragment spectra, not a measured universal spall law for Mars. The paper treats the adopted spectrum as phenomenological. Results therefore depend on the stated parameters and assumptions.

## Numerical reference values

For `β = 3.5`, `R_min = 0.01 m` and `R_max,sh = 1 m`, the volume-weighted case (`γ = 3`) reproduces the paper's rounded values:

| `d_min` | `F_bur` (`γ = 3`) |
|---:|---:|
| 0.05 m | 0.480 |
| 0.10 m | 0.309 |
| 0.50 m | 1.362 × 10⁻² |
| 1.00 m | 0 |

At `d_min = 0.50 m`, the area-weighted case (`γ = 2`) gives `F_bur ≈ 1.595 × 10⁻³`. Keep that distinct from the reciprocal for the volume-weighted case: `1/F_bur ≈ 73.42` for `γ = 3`, whereas `1/F_bur ≈ 626.97` for `γ = 2`. Thus the reciprocal for the volume-weighted case does not support the wording “at least 100×”; in either case, `1/F_bur` is not a probability of survival or establishment.

These values are checked against Table VI and the sensitivity discussion in version 3 of the preprint. The final displayed digit may differ through rounding.

## Running the tool

The command-line length arguments are in metres. To reproduce the table above:

```bash
python3 tools/f_bur.py \
  --beta 3.5 \
  --gamma 3 \
  --r-min-m 0.01 \
  --r-max-sh-m 1 \
  --d-min-m 0.05 0.10 0.50 1.00
```

The default output is CSV, suitable for spreadsheets and other programs. Add `--format json` for machine-readable JSON. Use `--gamma 2` for the area-weighted sensitivity case.

The Python function can also be imported:

```python
from tools.f_bur import calculate_f_bur

fraction = calculate_f_bur(
    beta=3.5,
    gamma=3.0,
    r_min=0.01,
    r_max_sh=1.0,
    d_min=0.5,
)
```

## Automated tests

With Python 3.10 or later, and without installing packages, run from the repository root:

```bash
python3 -m unittest discover -s tests -v
```

Continuous integration repeats the tests on every push to `main`, on pull requests, and when started manually.

## Primary source

Slava G. Turyshev, [*Natural Lithopanspermia to Earth: Transport, Shielding, and Survival Limits for Solar-System and Extrasolar Donor Classes*](https://arxiv.org/html/2604.03916v3), arXiv:2604.03916v3, submitted 7 November 2026. The program follows equations (19)–(21); it does not remove the assumptions and limitations stated in the paper.
