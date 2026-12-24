> Traduzione italiana di [README.md](README.md). L'originale portoghese è autorevole.

# F_bur, frazione protetta del materiale biologicamente carico

**Lingue:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English (Scotland)](README.en-GB.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

Qui si offre uno strumento riproducibile per calcolare la frazione di carico biologico che, secondo il modello geometrico di Turyshev, resta al di sotto dello strato sacrificato di una roccia eiettata. Il calcolo segue le equazioni (19)–(21) della versione 3 del preprint, senza dipendenze esterne.

## Cosa si calcola

Per un frammento di raggio `R` e profondità minima protetta `d_min`, la frazione del suo interno che resta sotto lo strato esposto è

$$
f_{\rm bur}(R,d_{\min})=\Theta(R-d_{\min})\left(1-\frac{d_{\min}}{R}\right)^3.
$$

Nell'ipotesi che la distribuzione di frammenti obbedisca a `dN/dR ∝ R⁻ᵝ`, e che il carico biologico scali come `Rᵞ`, lo strumento valuta

$$
F_{\rm bur}^{(\gamma)}=\frac{\int_{R_{\min}}^{R_{\max,sh}}R^{\gamma-\beta}f_{\rm bur}(R,d_{\min})\,dR}{\int_{R_{\min}}^{R_{\max,sh}}R^{\gamma-\beta}\,dR}.
$$

Con `γ = 3`, si ottiene la ponderazione per volume dell'equazione (20). Con `γ = 2`, si esamina la sensibilità alla ponderazione per area, secondo la generalizzazione dell'equazione (21). L'integrazione è fatta per quadratura adattativa di Simpson, dopo aver normalizzato i raggi per `R_max,sh`; così, la risposta non dipende dall'unità comune usata negli argomenti.

## Cosa il risultato non dice

`F_bur` è una frazione del carico biologico che il modello considera protetto. Nel caso `γ = 3`, corrisponde alla frazione di volume biologicamente carico che resta sotto lo strato sacrificato. Non è la probabilità che un organismo sopravviva all'intero viaggio, né la probabilità che si insedi dopo l'arrivo.

La profondità `d_min` entra come dato fornito: questo programma non la deriva dal tempo di volo, dalla radiazione, dallo shock, dall'ingresso atmosferico o dalla frammentazione. Neppure simula un'eiezione planetaria o una popolazione reale di spore.

L'indice `β = 3,5` è un caso di sensibilità motivato da spettri di frammenti evoluti collisionalmente, non una legge universale di spall misurata su Marte. L'articolo stesso avverte che la distribuzione adottata è fenomenologica. Il risultato dipende, dunque, dai parametri e dalle ipotesi dichiarati.

## Riferimenti numerici

Per `β = 3,5`, `R_min = 0,01 m` e `R_max,sh = 1 m`, la ponderazione volumetrica (`γ = 3`) riproduce, arrotondati come nell'articolo:

| `d_min` | `F_bur` (`γ = 3`) |
|---:|---:|
| 0,05 m | 0,480 |
| 0,10 m | 0,309 |
| 0,50 m | 1,362 × 10⁻² |
| 1,00 m | 0 |

Per `d_min = 0,50 m`, il caso per area (`γ = 2`) dà `F_bur ≈ 1,595 × 10⁻³`. Conviene non scambiare questo valore con il reciproco del caso volumetrico: `1/F_bur ≈ 73,42` per `γ = 3`, mentre `1/F_bur ≈ 626,97` per `γ = 2`. Dunque, per il caso volumetrico, il reciproco non sostiene l'espressione "almeno 100×"; e, in ogni caso, `1/F_bur` non va preso per probabilità di sopravvivenza o insediamento.

Questi risultati sono confrontati con la tabella VI e la discussione di sensibilità della versione 3 del preprint. Gli arrotondamenti possono variare nell'ultima cifra.

## Eseguire

Gli argomenti di lunghezza dell'interfaccia a riga di comando sono espressi in metri. Per riprodurre la tabella qui sopra:

```bash
python3 tools/f_bur.py \
  --beta 3.5 \
  --gamma 3 \
  --r-min-m 0.01 \
  --r-max-sh-m 1 \
  --d-min-m 0.05 0.10 0.50 1.00
```

Il risultato predefinito è CSV, adatto a fogli di calcolo e altri programmi. Per JSON leggibile da macchina, aggiungi `--format json`. Per l'ipotesi ponderata per area, usa `--gamma 2`.

L'interfaccia Python può anche essere importata:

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

## Test automatici

Con Python 3.10 o successivo, senza installare pacchetti, esegui alla radice del repository:

```bash
python3 -m unittest discover -s tests -v
```

Il flusso di integrazione continua ripete i test a ogni `push` su `main`, nelle `pull requests` e quando attivato manualmente.

## Fonte primaria

Slava G. Turyshev, [*Natural Lithopanspermia to Earth: Transport, Shielding, and Survival Limits for Solar-System and Extrasolar Donor Classes*](https://arxiv.org/html/2604.03916v3), arXiv:2604.03916v3, sottomesso il 7 novembre 2026. Il programma segue le equazioni (19)–(21), ma non sostituisce le ipotesi e le lacune che l'articolo dichiara.
