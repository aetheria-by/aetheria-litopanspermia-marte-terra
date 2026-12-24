> Traduzione italiana di [architecture.md](architecture.md). L'originale portoghese è autorevole.

**Lingue:**

| 🇧🇷<br>**[Português](architecture.md)** | 🇮🇹<br>**[Italiano](architecture.it.md)** | 🇷🇺<br>**[Русский](architecture.ru.md)** | <a href="architecture.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](architecture.en.md)** | 🇪🇸<br>**[Català](architecture.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Architettura scientifica del prototipo

## Ambito del modello

Questa versione è uno strumento di analisi e confronto della catena, non un
predittore integrato di origine della vita. Struttura sette anelli: sintesi di
nucleotidi attivati (Powner 2009), fornitura di purine,
purificazione/concentrazione fino a 50 mM, cambio di ambiente (pH 6,5–7 a
pH 10–11, acqua senza sali), trasferimento sintesi → polimerizzazione senza
isolamento (il collo di bottiglia, anello 5), oligomerizzazione per cicli umido-secco
(Caimi 2025) e legame/oligomeri più lunghi (Serrão 2024, Simonis 2026).

La letteratura offre numeri di protocolli in condizioni particolari. Non
sostiene una popolazione coerente di condizioni che permetta di integrare i
sette anelli in una probabilità totale. Così, il prototipo non implementa un
modello cinetico, un propagatore di ambienti o un modello ecologico.
Nessuna equazione incompleta è presentata come simulatore, e nessun
rendimento è interpolato tra regimi.

## Moduli e stato dell'evidenza

1. **Anello 1 — Sintesi (Powner):** parziale. Powner fa 2′,3′-cCMP/cUMP,
   1: 32% (proc. A), 46% (proc. B); 33: ~42% dopo UV. Passi acquosi a
   pH 7,0 e 6,5 in tampone fosfato 1 M; fosforilazione in urea/formammide a
   100 °C; UV 254 nm, 82 h, substrato 20 mM. Solo pirimidine.
2. **Anello 2 — Purine:** non stimabile. Powner non fa A né G; i
   migliori rendimenti di Caimi dipendono da G (~70%, 10-meri) e la
   miscela AUGC richiede le quattro basi.
3. **Anello 3 — Purificazione/concentrazione:** non stimabile. La via come
   eseguita non consegna 50 mM di 1/33 (ingresso UV 20 mM, 33 a ~42%,
   ~8 mM). Concentrare fino a 50 mM non è mai stato testato.
4. **Anello 4 — Cambio di ambiente:** non stimabile. Incompatibilità
   dimostrata per un solo recipiente (pH 6,5–7 contro 10–11). La transizione
   sequenziale non è esclusa — è non testata.
5. **Anello 5 — Trasferimento senza isolamento (collo di bottiglia):** non stimabile.
   Nessuno studio trovato porta un prodotto grezzo di sintesi, senza
   isolamento, a un passo di polimerizzazione. I ponti B1–B4 (Aitken 2023,
   Zhang 2025, Song 2021, Liu 2020) attivano monomeri/oligo forniti,
   non sintetizzati nello studio, ciascuno nel proprio regime.
6. **Anello 6 — Oligomerizzazione (Caimi):** quantitativo solo nella porta
   esatta. Monomero commerciale BioLog, 50 mM, acqua senza sali solo con KOH, pH
   10–11, 23 °C, fino a 10 cicli umido-secco × 24 h. Essiccamento unico: G 65%
   (pH 10), C 28% (pH 11), A 17% (pH 10), U 19% (pH 12). Cicli: G ~70%,
   A mass. 33% (n=7, pH 10), C 32% / U 25% (n=5, pH 11), AUGC 36%
   (pH 11); fino a 10-meri (G). Fuori dalla porta, nessun rendimento può essere
   affermato.
7. **Anello 7 — Legame:** parziale. Serrão 2024 lega oligo >P
   preformati (mass. 38%, pH 9–11, 5–25 °C, 7 giorni); il legame modellato
   è proposto, non dimostrato. Simonis 2026 è un altro regime (pH 2–3,
   10–98 °C, N₂, 20–30 cicli) e il suo "~120 unità" è scala di
   aggregato/correlazione (420 Å / 3,4 Å assunti), non catena covalente.

La catena non è mai completa: anche nello scenario esatto di Caimi, l'anello 5
continua non testato e gli anelli 2–4 continuano non testati come sequenza.
L'anello 6 misurato isolatamente è un risultato sul protocollo di Caimi,
non una prova della catena.

## La porta esatta (`chain.py: evaluate_scenario`)

Un rendimento numerico è restituito solo quando tutte le condizioni
coincidono con un protocollo realmente eseguito:

- origine = `commercial` (sali BioLog, come Caimi);
- pH tra 10 e 11, incluso (l'ottimo misurato; la porta precedente di
  9,5–11,5 è stata ristretta in questa versione, perché 9,5 e 11,5 non sono stati
  eseguiti);
- concentrazione = 50 mM;
- mezzo = acqua deionizzata + KOH;
- cicli = 10 → rendimenti fino a 10 cicli;
- cicli = 1 → solo i rendimenti di essiccamento unico, ogni base con il suo
  pH, senza nessuna menzione dei valori di 10 cicli.

Tutto il resto restituisce "Nessun rendimento può essere affermato", con la
distinzione tra bloccanti e mai testati:

- **Bloccanti:** origine Powner (gretta o purificata); pH ≤ 6,5
  (oligomerizzazione trascurabile a pH 6); mezzo fosfato 1 M, urea/
  formammide, o sali tipo Phoenix con perclorato.
- **Mai testati:** pH intermedio (incluso 7,7 di Phoenix, unica
  misurazione diretta su Marte), pH > 11, concentrazione diversa da 50 mM
  (8 mM è l'uscita stimata di Powner; 10 mM è il regime di Simonis;
  20 mM è l'ingresso del passo UV di Powner), cicli 0, 2–9 o 20–30.

## Registro di evidenze e scenari

`data/evidence_registry.json` è la fonte di verità per i parametri
candidati e le citazioni. Ogni parametro registra unità, valore o fascia
effettivamente sostenuti, tipo di evidenza, fonti, avvertenza e se può essere
modificato nel comparatore. Quando non esiste fascia empirica appropriata, il
campo resta `null`; parametri ipotetici appaiono come presupposti
dell'utente.

Uno scenario richiede identificatore, nome, valore finito, unità e categoria
epistemologica. Voci osservazionali, sperimentali, risultati di modello ed estrapolazioni richiedono una fonte esistente. Presupposti
dell'utente richiedono giustificazione. Conversioni di unità non sono
implicite. Il confronto mostra differenze di voci, provenienza e
parametri assenti. Non colma mancanze, non calcola un punteggio, non
moltiplica probabilità per anello e non presume indipendenza.

## Sensibilità

`one_at_a_time_endpoint_sensitivity` è un'utilità generica per
adattatori futuri, non un modello della catena. Esegue solo quando riceve
una funzione esplicitamente nominata e versionata, equazione/algoritmo,
unità di uscita, fonti, presupposti, valori di riferimento e
intervalli citati o marcati come presupposti. Varia un parametro alla
volta tra i suoi estremi e mantiene gli altri al valore di riferimento.
Non è decomposizione di varianza, non include interazioni e non garantisce che
gli estremi della risposta stiano alle estremità di ingresso. Non c'è
attualmente adattatore della catena registrato, quindi questa versione non
identifica un'incertezza dominante. Il test usa solo una funzione lineare
sintetica per verificare l'implementazione, non come dato scientifico.

## Interfaccia

L'interfaccia in `web/` presenta la catena, le fasce e le fonti di ogni
parametro, le limitazioni e un valutatore interattivo che riproduce la stessa
porta esatta del Python. I valori non sono precompilati per impostazione predefinita con
rendimento: fuori dalla porta, la risposta è sempre "nessun rendimento può
essere affermato". L'interfaccia è responsiva, in portoghese, senza gamification.
Nessun dato è inviato a un server remoto.

## Deviazioni marziane (riassunto del rapporto di audit)

Nessun protocollo di questo fronte è mai stato testato in alcuna condizione
marziana citata. Deviazioni dimostrate contro valori misurati (M1–M7 nel
rapporto `martian-conditions-protocols-20261205`): Caimi pH 10–11 contro
il lisciviato Phoenix pH 7,7 ± 0,3 (2,3–3,3 unità); 10 cicli (Caimi) e
20–30 cicli (Simonis) contro un unico evento di essiccamento documentato a
Sutton Island; acqua senza sali contro ~10 mM di sali nel lisciviato Phoenix
(perclorato 2,7 mM, Mg²⁺ 2,9 mM); 23 °C contro il massimo misurato di aria a
Gale, 15,9 °C; tampone fosfato 1 M di Powner senza analogo marziano; B1/B2
con 30 mM Mg²⁺ contro 2,9 mM misurati; Simonis pH 2–3 contro pH 7,7.
Tutto il resto è non testato, incluse le approssimazioni più vicine
(B1/B2 a pH 8, a ~0,3 unità da 7,7; Powner a pH 6,5–7,0, a ~1 unità).

## Salvaguardie per una futura integrazione quantitativa

Prima di aggiungere qualsiasi adattatore, richiedere equazioni e versione
riproducibili, fascia di validità, fonti di ogni parametro, condizioni al
contorno, denominatori e validazione indipendente. Separare osservazione da
uscita di modello e da estrapolazione. Non creare distribuzioni probabilistiche
da intervalli che non le definiscono. Sintesi, trasferimento,
polimerizzazione e legame devono continuare come esiti distinti. Non
pubblicare o integrare il prototipo prima della revisione di Pedro
sull'interfaccia e sull'ambito scientifico.
