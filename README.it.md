> Traduzione italiana di [README.md](README.md). L'originale portoghese è autorevole.

**Lingue:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria — Litopanspermia Marte–Terra

**Pagina pubblica:** https://aetheria-by.github.io/aetheria-litopanspermia-marte-terra/
**Repository:** https://github.com/aetheria-by/aetheria-litopanspermia-marte-terra

In questo repository si riunisce quanto la scienza sa, e ancora non sa, sull'ipotesi di litopanspermia tra Marte e la Terra. Sulla Terra sono arrivate rocce marziane; il trasferimento di vita, però, non è stato dimostrato.

## Contenuto principale

| Materiale | Fonte modificabile | PDF |
|---|---|---|
| Analisi indipendente Marte–Terra | [2026-12-05-litopanspermia-marte-terra](docs/research/analises-independentes/2026-12-05-litopanspermia-marte-terra.it.md) | [PDF](docs/research/analises-independentes/2026-12-05-litopanspermia-marte-terra.it.pdf) |

## Simulatori

Due programmi in Python, in questo stesso fronte di ricerca, per esaminare dall'interno le tappe che la sintesi qui sopra riassume.

- [Marte–Terra](simuladores/marte-terra/) — analisi di scenari di trasporto Marte–Terra: eiezione, transito, radiazione, ingresso atmosferico e vitalità all'arrivo. Strumento di confronto di scenari, non simulatore fisico completo; non calcola la probabilità globale di panspermia. 12 test.
- [Nucleosidi](simuladores/nucleosideos/) — catena del collo di bottiglia dei nucleosidi, dalla sintesi dei precursori all'oligomerizzazione. L'anello 5, trasferimento senza isolamento, è il collo di bottiglia e non è stato dimostrato in nessuno studio esaminato. Rendimento numerico solo nello scenario esatto di Caimi 2025. 20 test.

## Ambito

Di trasferimento di vita tra Marte e la Terra tratta questa pagina di sintesi in portoghese, con evidenze, esperimenti, modelli e ipotesi sulla litopanspermia. Accompagnano anche lo storico della ricerca la possibile origine della vita su Marte, i biosegnali, la loro conservazione e ciò che le missioni riescono a rilevare, sempre con limiti e riferimenti scientifici.

## Cosa non affermiamo

- Non affermiamo che vita marziana sia stata trasferita sulla Terra.
- Non affermiamo che la panspermia sia avvenuta.
- Non trattiamo l'uscita di un modello come dato osservato.
- Non usiamo una curva universale di sopravvivenza allo shock.

## Come leggere

Quattro tipi di affermazione distingue la pagina:

- **Evidenze:** ciò che si è osservato e misurato, con fonte primaria.
- **Esperimenti:** ciò che si è testato in laboratorio o in orbita, nelle condizioni testate e con limiti espliciti.
- **Modelli:** ciò che si è calcolato a partire da ipotesi dichiarate, con intervalli e sensibilità; non è una misurazione.
- **Ipotesi:** ciò che resta aperto, accompagnato dal test che potrebbe indebolirlo o rafforzarlo.

## Conclusioni principali, con calibrazione

- **Consegna di mattoni, osservata:** amminoacidi, nucleobasi, ribosio e altri composti si sono trovati in meteoriti e in campioni incontaminati di Ryugu e Bennu, con evidenza isotopica e racemica di origine extraterrestre e abiotica.
- **Consegna di vita, non dimostrata:** nessun nucleoside, nucleotide, oligonucleotide o membrana assemblata è stato riportato in questi inventari; nessuno studio citato dimostra che la panspermia sia realmente avvenuta.
- **Collo di bottiglia del nucleoside:** Powner et al. (2009) hanno dimostrato in laboratorio una via per ribonucleotidi pirimidinici attivati, senza assemblare ribosio e base separatamente. Ciò stabilisce plausibilità chimica, non prova di occorrenza sulla Terra primitiva; non produce purine né RNA autoreplicante o vita.
- **Trasporto:** i tempi di transito formano una distribuzione, non un valore unico. La sopravvivenza allo shock e alla radiazione dipende dalla specie, dalla matrice, dal regime di pressione e dal metodo. Burchell et al. (2004) hanno misurato il recupero dopo impatti simulati con proiettili ceramici porosi contro agar o ghiaccio; non hanno osservato eiezione planetaria naturale. Le pressioni sono stimate da modello, e il carico iniziale può avere un'incertezza fino a un fattore 10.
- **N_arr:** numero atteso di arrivi vitali, non probabilità di colonizzazione. Arrivo e insediamento sono tappe distinte. N_arr > 1 è una soglia di lavoro, non prova di occorrenza.
- **Test di Marte:** la somiglianza biochimica, da sola, non dimostra ascendenza comune; la differenza, da sola, non prova origini indipendenti. Occorre considerare convergenza, divergenza, scambi tra pianeti e contaminazione.
- **Origine della vita su Marte:** fonti idrotermali e cicli umido-secco sono scenari di chimica prebiotica, non resoconti di abiogenesi osservata. Esperimenti con vescicole modellano alcuni ostacoli, ma non hanno prodotto vita.
- **Biosegnali:** i ritrovamenti di Jezero e Gale includono segnali organici e associazioni minerale-organiche di interesse, ancora senza conferma biologica. Il contesto geologico e le spiegazioni abiotiche restano decisivi.
- **Probabilità di osservazione:** non ci sono dati che permettano di stabilire una percentuale totale affidabile. La probabilità dipende dal fatto che la vita sia sorta, che i suoi segnali si siano conservati, che il rover campioni il luogo giusto e che gli strumenti distinguano il segnale da alternative non biologiche.

## Ricerca attiva

Nell'aggiornamento del 4 dicembre 2026 si aggiungono allo storico l'origine della vita, i biosegnali rilevabili, la conservazione e le missioni attuali o pianificate. La conclusione centrale sulla litopanspermia resta: si osserva il trasporto di rocce; il trasferimento di vita, no. [Leggi il registro datato e le sue fonti](docs/research/2026-12-04-origem-e-biossinais.md).

Come contributo proprio di Aetheria, la [nota del 5 dicembre sul trasferimento Marte–Terra](docs/research/2026-12-05-litopanspermia-marte-terra-evidencias-e-limites.md) distingue osservazioni, esperimenti, modelli, ipotesi e lacune, senza alterare le conclusioni già pubblicate.

Lo studio dettagliato di Bright Angel dispone ora di una [pagina pubblica propria](https://aetheria-by.github.io/aetheria-litopanspermia-marte-terra/origem-da-vida-e-biossinais-em-marte/) e di una [cartella propria nel repository](docs/origem-da-vida-e-biossinais-em-marte/), distinte dalla pagina sulla litopanspermia Marte–Terra.
L'aggiunta riunisce misurazioni del rover, analisi del 2026, ipotesi concorrenti e i loro limiti, senza sostituire il registro generale già pubblicato.

## Strumento riproducibile: F_bur

Per calcolare la frazione protetta `F_bur` delle equazioni (19)–(21) di Turyshev v3, c'è ora uno script Python senza dipendenze, test automatici e documentazione in cinque lingue. Non si prenda `F_bur` per probabilità di sopravvivenza o di insediamento; `β = 3,5` è sensibilità, non legge universale di spall. La documentazione distingue anche i reciproci: con `γ = 3`, `1/F_bur ≈ 73,42`; con `γ = 2`, `F_bur ≈ 1,595 × 10⁻³` e `1/F_bur ≈ 626,97` per i parametri di riferimento. [Português](docs/tools/f_bur/README.md) · [Italiano](docs/tools/f_bur/README.it.md) · [Русский](docs/tools/f_bur/README.ru.md) · [English (Scotland)](docs/tools/f_bur/README.en-GB.md) · [Català](docs/tools/f_bur/README.ca.md).

## Struttura del repository
```
.
├── .github/workflows/
│   └── f-bur-tests.yml       # test su push, pull request ed esecuzione manuale
├── README.md                 # ambito, limiti e strumenti, con selettore di lingue
├── tools/
│   └── f_bur.py              # calcolo e interfaccia a riga di comando
├── tests/
│   └── test_f_bur.py         # test automatici
└── docs/
    ├── index.html            # pagina pubblica sulla litopanspermia Marte–Terra
    ├── research/
    │   ├── 2026-12-04-origem-e-biossinais.md  # sintesi generale di ricerca
    │   ├── 2026-12-05-litopanspermia-marte-terra-evidencias-e-limites.md  # nota di ricerca
    │   └── analises-independentes/  # analisi indipendenti
    ├── tools/f_bur/          # documentazione in portoghese, italiano, russo, inglese scozzese e catalano
    └── origem-da-vida-e-biossinais-em-marte/
        ├── index.html
        ├── 2026-12-04-bright-angel.md          # aggiunta datata su Bright Angel
        └── assets/                              # immagini NASA/JPL con crediti
```

- `docs/index.html` continua a essere la pagina di litopanspermia, in un file senza dipendenze di build.
- `docs/origem-da-vida-e-biossinais-em-marte/` contiene un'area pubblica indipendente, anch'essa statica, su origine della vita e biosegnali su Marte.
- `docs/research/` conserva la sintesi generale e gli aggiornamenti datati, senza sostituire lo storico.
- Non ci sono dati privati in questo repository.

## Fonti principali

- Burchell, Mann & Bunch (2004). Survival of bacteria and spores under extreme shock pressures. *MNRAS* 352:1273–1278. https://academic.oup.com/mnras/article/352/4/1273/1076022
- Horneck et al. (2008). Microbial rock inhabitants survive hypervelocity impacts on Mars-like host planets. *Astrobiology* 8:17–44. https://oro.open.ac.uk/27306/
- Powner, Gerland & Sutherland (2009). Synthesis of activated pyrimidine ribonucleotides in prebiotically plausible conditions. *Nature* 459:239–242. https://pubmed.ncbi.nlm.nih.gov/19444213/
- Becker et al. / Carell et al. (2019). Unified prebiotically plausible synthesis of pyrimidine and purine RNA ribonucleotides. *Science* 366:76–82. https://pubmed.ncbi.nlm.nih.gov/31604305/
- Dávila (2021). Life on Mars: Independent Genesis or Common Ancestor? *Astrobiology* 21:802–812. https://pubmed.ncbi.nlm.nih.gov/33848439/
- Kawaguchi et al. (2020). Tanpopo: DNA damage and survival time course of deinococcal cell pellets during 3 years of exposure to outer space. *Front. Microbiol.* 11:2050. https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2020.02050/full
- METEORITE / STONE: crescita recuperata in 4 di 24 pozzetti dopo orbita e rientro; STONE-5 e STONE-6 non hanno recuperato gli organismi testati nelle rispettive configurazioni e condizioni. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0132611
- Martins et al. (2008). Extraterrestrial nucleobases in the Murchison meteorite. *Earth Planet. Sci. Lett.* 270:130–136.
- Furukawa et al. (2019). Extraterrestrial ribose and other sugars in primitive meteorites. *PNAS* 116:24440–24445. https://pmc.ncbi.nlm.nih.gov/articles/PMC6900709/
- Naraoka et al. (2023). Soluble organic molecules in samples of the carbonaceous asteroid (162173) Ryugu. *Science* 379:eabn9033.
- Oba et al. (2023). Uracil in the carbonaceous asteroid (162173) Ryugu. *Nat. Commun.* 14:1292. https://pmc.ncbi.nlm.nih.gov/articles/PMC10030641/
- Glavin et al. (2025). Abundant ammonia and nitrogen-rich soluble organic matter in samples from asteroid (101955) Bennu. *Nat. Astron.* https://www.nature.com/articles/s41550-024-02472-9
- Zhao et al. (2026). Colony formation of *D. radiodurans* after dynamic compression. https://doi.org/10.1038/s41598-026-37134-5 – cellule umide e confinate, senza onda d'urto classica; punto di 2,9 GPa con conteggio impreciso. Non è un test di eiezione in roccia.
- Willis et al. (2006). Survival of *E. coli* in suspension after shocks of 220–260 MPa. https://doi.org/10.1016/j.epsl.2006.03.054 – specie, regime e metodi differiscono; non è un confronto diretto con Zhao et al.
- Turyshev (2026). Natural Lithopanspermia to Earth, v3, preprint. https://arxiv.org/html/2604.03916 – modello semianalitico, non misurazione. Il trasporto di vita è distinto dall'origine iniziale della vita.
- National Academies (2026). *A Science Strategy for the Human Exploration of Mars*, Appendix G. https://www.nationalacademies.org/read/28594/chapter/16

Nella sezione dei riferimenti della pagina pubblica si trova l'elenco completo, con il livello di verifica di ogni fonte.

## Correzioni

Benvenute sono le correzioni sostenute da fonte primaria. Nel proporne una, indica il brano, la fonte e ciò che cambia nella conclusione; non generalizzare un risultato a condizioni che lo studio non ha testato.

## Identità pubblica

Aetheria è l'identità pubblica di questo progetto di ricerca, pubblicato dal profilo `aetheria-by`.
