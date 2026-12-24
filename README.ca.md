> La versió portuguesa és l’original autoritatiu d’aquest document.

**Idiomes:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria — Litopanspèrmia Mart–Terra

**Pàgina pública:** https://aetheria-by.github.io/aetheria-litopanspermia-marte-terra/
**Repositori:** https://github.com/aetheria-by/aetheria-litopanspermia-marte-terra

Aquest repositori aplega el que la ciència sap, i encara no sap, sobre la hipòtesi de litopanspèrmia entre Mart i la Terra. Han arribat a la Terra roques marcianes; en canvi, la transferència de vida no s’ha demostrat.

## Contingut principal

| Material | Font editable | PDF |
|---|---|---|
| Anàlisi independent Mart–Terra | [2026-12-05-litopanspermia-marte-terra](docs/research/analises-independentes/2026-12-05-litopanspermia-marte-terra.ca.md) | [PDF](docs/research/analises-independentes/2026-12-05-litopanspermia-marte-terra.ca.pdf) |

## Simuladors

Dos programes en Python, dins d’aquesta mateixa línia de recerca, per examinar amb detall les etapes que resumeix la síntesi anterior.

- [Mart–Terra](simuladores/marte-terra/) — anàlisi d’escenaris de transport Mart–Terra: ejecció, trànsit, radiació, entrada atmosfèrica i viabilitat a l’arribada. Eina de comparació d’escenaris, no pas un simulador físic integral; no calcula la probabilitat global de panspèrmia. 12 proves.
- [Nucleòsids](simuladores/nucleosideos/) — cadena del coll d’ampolla dels nucleòsids, des de la síntesi de precursors fins a l’oligomerització. L’enllaç 5, transferència sense aïllament, és el coll d’ampolla i no s’ha demostrat en cap estudi examinat. Rendiment numèric només en l’escenari exacte de Caimi 2025. 20 proves.

## Abast

Aquesta pàgina de síntesi en portuguès tracta la transferència de vida entre Mart i la Terra, amb evidències, experiments, models i hipòtesis sobre la litopanspèrmia. També segueix l’historial de recerca sobre el possible origen de la vida a Mart, els biosenyals, la seva preservació i allò que les missions poden detectar, sempre amb límits i referències científiques.

## Què no afirmem

- No afirmem que s’hagi transferit vida marciana a la Terra.
- No afirmem que s’hagi produït panspèrmia.
- No tractem el resultat d’un model com una dada observada.
- No fem servir una corba universal de supervivència al xoc.

## Com llegir-ho

La pàgina distingeix quatre tipus d’afirmació:

- **Evidències:** allò que s’ha observat i mesurat, amb font primària.
- **Experiments:** allò que s’ha provat al laboratori o en òrbita, en les condicions provades i amb límits explícits.
- **Models:** allò que s’ha calculat a partir d’hipòtesis declarades, amb intervals i sensibilitat; no és una mesura.
- **Hipòtesis:** allò que continua obert, acompanyat de la prova que podria afeblir-ho o reforçar-ho.

## Conclusions principals, amb calibratge

- **Lliurament de components, observat:** s’han trobat aminoàcids, nucleobases, ribosa i altres compostos en meteorits i en mostres prístines de Ryugu i Bennu, amb evidència isotòpica i racèmica d’origen extraterrestre i abiòtic.
- **Lliurament de vida, no demostrat:** no s’ha comunicat cap nucleòsid, nucleòtid, oligonucleòtid o membrana formada en aquests inventaris; cap estudi citat demostra que la panspèrmia s’hagi produït realment.
- **Coll d’ampolla del nucleòsid:** Powner et al. (2009) van demostrar al laboratori una via per obtenir ribonucleòtids pirimidínics activats, sense muntar per separat la ribosa i la base. Això estableix plausibilitat química, no prova que passés a la Terra primitiva; no produeix purines ni genera RNA autoreplicant o vida.
- **Transport:** els temps de trànsit formen una distribució, no un valor únic. La supervivència al xoc i a la radiació depèn de l’espècie, la matriu, el règim de pressió i el mètode. Burchell et al. (2004) van mesurar la recuperació després d’impactes simulats amb projectils ceràmics porosos contra agar o gel; no van observar ejecció planetària natural. Les pressions s’estimen mitjançant un model, i la càrrega inicial pot tenir una incertesa de fins a un factor 10.
- **N_arr:** nombre esperat d’arribades viables, no probabilitat de colonització. L’arribada i l’establiment són etapes diferents. N_arr > 1 és un llindar de treball, no una prova que s’hagi produït.
- **Prova de Mart:** la semblança bioquímica, per si sola, no demostra un ancestre comú; la diferència, per si sola, no prova orígens independents. Cal considerar la convergència, la divergència, els intercanvis entre planetes i la contaminació.
- **Origen de la vida a Mart:** les fonts hidrotermals i els cicles humit-sec són escenaris de química prebiòtica, no relats d’abiogènesi observada. Els experiments amb vesícules modelen alguns obstacles, però no han produït vida.
- **Biosenyals:** les troballes de Jezero i Gale inclouen senyals orgànics i associacions mineral-orgàniques d’interès, encara sense confirmació biològica. El context geològic i les explicacions abiòtiques continuen sent decisius.
- **Possibilitat d’observació:** no hi ha dades que permetin establir un percentatge total fiable. La probabilitat depèn que la vida hagi sorgit, que els seus senyals s’hagin preservat, que el rover mostregi el lloc adequat i que els instruments distingeixin el senyal de les alternatives no biològiques.

## Recerca activa

L’actualització del 4 de desembre de 2026 afegeix a l’historial l’origen de la vida, els biosenyals detectables, la preservació i les missions actuals o planificades. La conclusió central sobre la litopanspèrmia no canvia: s’observa el transport de roques; la transferència de vida, no. [Llegiu el registre datat i les seves fonts](docs/research/2026-12-04-origem-e-biossinais.md).

Com a contribució pròpia d’Aetheria, la [nota del 5 de desembre sobre la transferència Mart–Terra](docs/research/2026-12-05-litopanspermia-marte-terra-evidencias-e-limites.md) distingeix observacions, experiments, models, hipòtesis i mancances, sense alterar les conclusions ja publicades.

L’estudi detallat de Bright Angel disposa ara d’una [pàgina pública pròpia](https://aetheria-by.github.io/aetheria-litopanspermia-marte-terra/origem-da-vida-e-biossinais-em-marte/) i d’una [carpeta pròpia al repositori](docs/origem-da-vida-e-biossinais-em-marte/), diferents de la pàgina sobre litopanspèrmia Mart–Terra.
L’addició aplega mesures del rover, anàlisis de 2026, hipòtesis concurrents i els seus límits, sense substituir el registre general ja publicat.

## Eina reproduïble: F_bur

Per calcular la fracció protegida `F_bur` de les equacions (19)–(21) de Turyshev v3, ara hi ha un script Python sense dependències, proves automàtiques i documentació en cinc idiomes. No s’ha d’interpretar `F_bur` com una probabilitat de supervivència o d’establiment; `β = 3,5` és una anàlisi de sensibilitat, no una llei universal de spall. La documentació també distingeix els recíprocs: amb `γ = 3`, `1/F_bur ≈ 73,42`; amb `γ = 2`, `F_bur ≈ 1,595 × 10⁻³` i `1/F_bur ≈ 626,97` per als paràmetres de referència. [Português](docs/tools/f_bur/README.md) · [Italiano](docs/tools/f_bur/README.it.md) · [Русский](docs/tools/f_bur/README.ru.md) · [English (Scotland)](docs/tools/f_bur/README.en-GB.md) · [Català](docs/tools/f_bur/README.ca.md).

## Estructura del repositori
```
.
├── .github/workflows/
│   └── f-bur-tests.yml       # proves en push, pull request i execució manual
├── README.md                 # abast, límits i eines, amb selector d’idiomes
├── tools/
│   └── f_bur.py              # càlcul i interfície de línia d’ordres
├── tests/
│   └── test_f_bur.py         # proves automàtiques
└── docs/
    ├── index.html            # pàgina pública sobre litopanspèrmia Mart–Terra
    ├── research/
    │   ├── 2026-12-04-origem-e-biossinais.md  # síntesi general de recerca
    │   ├── 2026-12-05-litopanspermia-marte-terra-evidencias-e-limites.md  # nota de recerca
    │   └── analises-independentes/  # anàlisis independents
    ├── tools/f_bur/          # documentació en portuguès, rus, anglès escocès i català
    └── origem-da-vida-e-biossinais-em-marte/
        ├── index.html
        ├── 2026-12-04-bright-angel.md          # addició datada sobre Bright Angel
        └── assets/                              # imatges NASA/JPL amb crèdits
```

- `docs/index.html` continua sent la pàgina de litopanspèrmia, en un fitxer sense dependències de compilació.
- `docs/origem-da-vida-e-biossinais-em-marte/` conté una àrea pública independent, també estàtica, sobre l’origen de la vida i els biosenyals a Mart.
- `docs/research/` preserva la síntesi general i les actualitzacions datades, sense substituir l’historial.
- Aquest repositori no conté dades privades.

## Fonts principals

- Burchell, Mann & Bunch (2004). Survival of bacteria and spores under extreme shock pressures. *MNRAS* 352:1273–1278. https://academic.oup.com/mnras/article/352/4/1273/1076022
- Horneck et al. (2008). Microbial rock inhabitants survive hypervelocity impacts on Mars-like host planets. *Astrobiology* 8:17–44. https://oro.open.ac.uk/27306/
- Powner, Gerland & Sutherland (2009). Synthesis of activated pyrimidine ribonucleotides in prebiotically plausible conditions. *Nature* 459:239–242. https://pubmed.ncbi.nlm.nih.gov/19444213/
- Becker et al. / Carell et al. (2019). Unified prebiotically plausible synthesis of pyrimidine and purine RNA ribonucleotides. *Science* 366:76–82. https://pubmed.ncbi.nlm.nih.gov/31604305/
- Dávila (2021). Life on Mars: Independent Genesis or Common Ancestor? *Astrobiology* 21:802–812. https://pubmed.ncbi.nlm.nih.gov/33848439/
- Kawaguchi et al. (2020). Tanpopo: DNA damage and survival time course of deinococcal cell pellets during 3 years of exposure to outer space. *Front. Microbiol.* 11:2050. https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2020.02050/full
- METEORITE / STONE: es va recuperar creixement en 4 de 24 pous després de l’òrbita i la reentrada; STONE-5 i STONE-6 no van recuperar els organismes provats en els muntatges i les condicions respectives. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0132611
- Martins et al. (2008). Extraterrestrial nucleobases in the Murchison meteorite. *Earth Planet. Sci. Lett.* 270:130–136.
- Furukawa et al. (2019). Extraterrestrial ribose and other sugars in primitive meteorites. *PNAS* 116:24440–24445. https://pmc.ncbi.nlm.nih.gov/articles/PMC6900709/
- Naraoka et al. (2023). Soluble organic molecules in samples of the carbonaceous asteroid (162173) Ryugu. *Science* 379:eabn9033.
- Oba et al. (2023). Uracil in the carbonaceous asteroid (162173) Ryugu. *Nat. Commun.* 14:1292. https://pmc.ncbi.nlm.nih.gov/articles/PMC10030641/
- Glavin et al. (2025). Abundant ammonia and nitrogen-rich soluble organic matter in samples from asteroid (101955) Bennu. *Nat. Astron.* https://www.nature.com/articles/s41550-024-02472-9
- Zhao et al. (2026). Colony formation of *D. radiodurans* after dynamic compression. https://doi.org/10.1038/s41598-026-37134-5 – cèl·lules humides i confinades, sense ona de xoc clàssica; punt de 2,9 GPa amb recompte imprecís. No és un assaig d’ejecció en roca.
- Willis et al. (2006). Survival of *E. coli* in suspension after shocks of 220–260 MPa. https://doi.org/10.1016/j.epsl.2006.03.054 – les espècies, el règim i els mètodes difereixen; no és una comparació directa amb Zhao et al.
- Turyshev (2026). Natural Lithopanspermia to Earth, v3, prepublicació. https://arxiv.org/html/2604.03916 – model semi-analític, no una mesura. El transport de vida és diferent de l’origen inicial de la vida.
- National Academies (2026). *A Science Strategy for the Human Exploration of Mars*, Appendix G. https://www.nationalacademies.org/read/28594/chapter/16

A la secció de referències de la pàgina pública hi ha la llista completa, amb el nivell de verificació de cada font.

## Correccions

Són benvingudes les correccions avalades per fonts primàries. En proposar-ne una, indiqueu el fragment, la font i què canvia en la conclusió; no generalitzeu un resultat a condicions que l’estudi no va provar.

## Identitat pública

Aetheria és la identitat pública d’aquest projecte de recerca, publicat pel perfil `aetheria-by`.
