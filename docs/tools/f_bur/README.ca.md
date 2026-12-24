# F_bur, fracció protegida del material carregat biològicament

**Idiomes:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English (Scotland)](README.en-GB.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

En aquest directori s’ofereix una eina reproduïble per calcular la fracció de càrrega biològica que, segons el model geomètric de Turyshev, roman sota la capa sacrificada d’una roca ejectada. El càlcul segueix les equacions (19)–(21) de la versió 3 del preprint i no depèn de biblioteques externes.

## Què es calcula

Per a un fragment de radi `R` i una profunditat mínima protegida `d_min`, la fracció del seu interior que resta sota la capa sacrificada és

$$
f_{\rm bur}(R,d_{\min})=\Theta(R-d_{\min})\left(1-\frac{d_{\min}}{R}\right)^3.
$$

Si l’espectre de fragments és `dN/dR ∝ R⁻ᵝ` i la càrrega biològica escala com `Rᵞ`, l’eina avalua

$$
F_{\rm bur}^{(\gamma)}=\frac{\int_{R_{\min}}^{R_{\max,sh}}R^{\gamma-\beta}f_{\rm bur}(R,d_{\min})\,dR}{\int_{R_{\min}}^{R_{\max,sh}}R^{\gamma-\beta}\,dR}.
$$

Amb `γ = 3` s’obté la ponderació per volum de l’equació (20). Amb `γ = 2` s’examina la sensibilitat a la ponderació per àrea, segons la generalització de l’equació (21). Les integrals s’avaluen amb quadratura adaptativa de Simpson després de normalitzar els radis per `R_max,sh`; per això, el resultat no depèn de la unitat comuna dels arguments.

## Què no indica el resultat

`F_bur` és la fracció de càrrega biològica que el model considera protegida. En el cas `γ = 3`, és la fracció del volum carregat biològicament que queda sota la capa sacrificada. No és la probabilitat que un organisme sobrevisqui a tot el trajecte ni la probabilitat que s’estableixi després d’arribar.

La profunditat `d_min` es proporciona com a dada: aquest programa no la deriva del temps de vol, la radiació, el xoc, l’entrada atmosfèrica o la fragmentació. Tampoc no simula una ejecció planetària ni una població real de fragments.

L’índex `β = 3,5` és un cas de sensibilitat motivat per espectres de fragments evolucionats per col·lisions, no una llei universal de spall mesurada a Mart. L’article tracta la distribució adoptada com a fenomenològica. Per tant, el resultat depèn dels paràmetres i les hipòtesis declarats.

## Valors numèrics de referència

Per a `β = 3,5`, `R_min = 0,01 m` i `R_max,sh = 1 m`, el cas ponderat per volum (`γ = 3`) reprodueix, arrodonits com a l’article:

| `d_min` | `F_bur` (`γ = 3`) |
|---:|---:|
| 0,05 m | 0,480 |
| 0,10 m | 0,309 |
| 0,50 m | 1,362 × 10⁻² |
| 1,00 m | 0 |

Per a `d_min = 0,50 m`, el cas ponderat per àrea (`γ = 2`) dona `F_bur ≈ 1,595 × 10⁻³`. No s’ha de confondre aquest valor amb el recíproc del cas ponderat per volum: `1/F_bur ≈ 73,42` per a `γ = 3`, mentre que `1/F_bur ≈ 626,97` per a `γ = 2`. Així, el recíproc del cas ponderat per volum no justifica dir «com a mínim 100×»; en cap cas `1/F_bur` no és una probabilitat de supervivència o d’establiment.

Aquests valors es contrasten amb la taula VI i la discussió de sensibilitat de la versió 3 del preprint. L’última xifra pot variar per arrodoniment.

## Execució

Els arguments de longitud de la línia d’ordres s’expressen en metres. Per reproduir la taula anterior:

```bash
python3 tools/f_bur.py \
  --beta 3.5 \
  --gamma 3 \
  --r-min-m 0.01 \
  --r-max-sh-m 1 \
  --d-min-m 0.05 0.10 0.50 1.00
```

La sortida per defecte és CSV, adient per a fulls de càlcul i altres programes. Afegiu `--format json` per obtenir JSON llegible per màquina. Feu servir `--gamma 2` per al cas de sensibilitat ponderat per àrea.

També es pot importar la funció de Python:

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

## Proves automàtiques

Amb Python 3.10 o posterior, i sense instal·lar cap paquet, executeu des de l’arrel del repositori:

```bash
python3 -m unittest discover -s tests -v
```

La integració contínua repeteix les proves a cada `push` a `main`, a cada `pull request` i quan s’activa manualment.

## Font primària

Slava G. Turyshev, [*Natural Lithopanspermia to Earth: Transport, Shielding, and Survival Limits for Solar-System and Extrasolar Donor Classes*](https://arxiv.org/html/2604.03916v3), arXiv:2604.03916v3, presentat el 7 de novembre de 2026. El programa segueix les equacions (19)–(21), però no elimina les hipòtesis ni les limitacions que l’article declara.
