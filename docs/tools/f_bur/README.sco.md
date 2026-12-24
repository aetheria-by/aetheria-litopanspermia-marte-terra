<!-- Portuguese is the authoritative original. This file is a Scots owersettin. -->

# F_bur, the protectit fraction o biologically loadit material

**Leids:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

This directory provides a reproducible tool for calculatin the fraction o biological loadin whilk, unner Turyshev's geometric model, bides aneath the sacrificial shell o an ejectit rock. The calculation follaes equations (19)–(21) o version 3 o the preprint an haes nae external dependencies.

## Whit is calculatit

For a fragment o radius `R` an a minimum protectit depth `d_min`, the fraction o its interior whilk bides aneath the sacrificial shell is

$$
f_{\rm bur}(R,d_{\min})=\Theta(R-d_{\min})\left(1-\frac{d_{\min}}{R}\right)^3.
$$

For a fragment spectrum `dN/dR ∝ R⁻ᵝ`, wi biological loadin scalin as `Rᵞ`, the tool evaluates

$$
F_{\rm bur}^{(\gamma)}=\frac{\int_{R_{\min}}^{R_{\max,sh}}R^{\gamma-\beta}f_{\rm bur}(R,d_{\min})\,dR}{\int_{R_{\min}}^{R_{\max,sh}}R^{\gamma-\beta}\,dR}.
$$

Wi `γ = 3`, this is the volume-weightit case in equation (20). Wi `γ = 2`, it examines the area-weightit sensitivity describit bi the generalisation in equation (21). The integrals uise adaptive Simpson quadrature efter radii are scalit bi `R_max,sh`, sae the result is unchangit bi a common chynge o units.

## Whit the result disnae say

`F_bur` is the fraction o biological loadin whilk the model treats as protectit. For `γ = 3`, it is the fraction o biologically loadit volume bidin aneath the sacrificial shell. It isna the probability that an organism survives the hale journey, nor the probability o establishment efter arrival.

The depth `d_min` is suppleed as an input: this program disnae derive it frae flight time, radiation, shock, atmospheric entry or fragmentation. Nor dis it simulate a planetary ejection or an actual spall population.

The index `β = 3.5` is a sensitivity case motivatit bi collisionally evolvit fragment spectra, no a measurit universal spall law for Mars. The paper treats the adoptit spectrum as phenomenological. Results sae depend on the statit parameters an assumptions.

## Numerical reference values

For `β = 3.5`, `R_min = 0.01 m` an `R_max,sh = 1 m`, the volume-weightit case (`γ = 3`) reproduces the paper's roundit values:

| `d_min` | `F_bur` (`γ = 3`) |
|---:|---:|
| 0.05 m | 0.480 |
| 0.10 m | 0.309 |
| 0.50 m | 1.362 × 10⁻² |
| 1.00 m | 0 |

At `d_min = 0.50 m`, the area-weightit case (`γ = 2`) gies `F_bur ≈ 1.595 × 10⁻³`. Keep that distinct frae the reciprocal for the volume-weightit case: `1/F_bur ≈ 73.42` for `γ = 3`, whereas `1/F_bur ≈ 626.97` for `γ = 2`. Sae the reciprocal for the volume-weightit case disnae support the wordin “at least 100×”; in aither case, `1/F_bur` isna a probability o survival or establishment.

Thir values are checkit against Taible VI an the sensitivity discussion in version 3 o the preprint. The final displayit digit may differ throu roundin.

## Runnin the tool

The command-line length arguments are in metres. Tae reproduce the taible abuin:

```bash
python3 tools/f_bur.py \
  --beta 3.5 \
  --gamma 3 \
  --r-min-m 0.01 \
  --r-max-sh-m 1 \
  --d-min-m 0.05 0.10 0.50 1.00
```

The default output is CSV, suitable for spreadsheets an ither programs. Add `--format json` for machine-readable JSON. Uise `--gamma 2` for the area-weightit sensitivity case.

The Python function can also be importit:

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

## Automatit tests

Wi Python 3.10 or later, an wioot installin packages, run frae the repository root:

```bash
python3 -m unittest discover -s tests -v
```

Continuous integration repeats the tests on ilka push tae `main`, on pull requests, an whan stairtit manually.

## Primary soorce

Slava G. Turyshev, [*Natural Lithopanspermia tae Yird: Transport, Shieldin, an Survival Limits for Solar-System an Extrasolar Donor Classes*](https://arxiv.org/html/2604.03916v3), arXiv:2604.03916v3, submittit 7 November 2026. The program follaes equations (19)–(21); it disnae remove the assumptions an limitations statit in the paper.
