> Traduzione italiana di [architecture.md](architecture.md). L'originale portoghese è autorevole.

**Lingue:**

| 🇧🇷<br>**[Português](architecture.md)** | 🇮🇹<br>**[Italiano](architecture.it.md)** | 🇷🇺<br>**[Русский](architecture.ru.md)** | <a href="architecture.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](architecture.en.md)** | 🇪🇸<br>**[Català](architecture.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Architettura scientifica del prototipo

## Ambito del modello

Questa versione è uno strumento di analisi e confronto di scenari, non un predittore integrato di panspermia. Struttura cinque tappe fisiche: eiezione da Marte, transito interplanetario, esposizione alla radiazione, ingresso atmosferico e vitalità all'arrivo. Una tappa separata, l'insediamento biologico, è esplicitamente mantenuta fuori dal calcolo.

La letteratura offre numeri di modelli e prove in condizioni particolari. Non sostiene una popolazione coerente di condizioni iniziali, traiettorie, dosi in roccia e risultati biologici che permetta di integrare cinque stadi in una probabilità totale. Così, il prototipo non implementa idrocodice, propagatore orbitale, trasporto di radiazione, solutore di rientro o modello ecologico. Nessuna equazione fisica incompleta è presentata come simulatore.

## Moduli e stato dell'evidenza

1. **Eiezione:** idrocodici pubblicati permettono scenari specifici di impatto. Per esempio, un risultato di impatto verticale associa eiezione sopra 5 km/s e pressione di picco di 30–50 GPa a un rendimento fuggente condizionato. I parametri non sono un tasso universale né una distribuzione di impatti.
2. **Transito:** integrazioni orbitali offrono scale e casi rari condizionali. Età di esposizione di meteoriti recuperati aiutano a restringere storie, ma selezione, pre-esposizione e residenza terrestre impediscono di trattarle come una distribuzione completa di tempi di volo.
3. **Radiazione:** dosi RAD in una navicella non sono dose assorbita all'interno di un meteorite. Senza spettro, geometria, composizione e storia della roccia, la dose in materiale biologico resta non stimabile in questa versione.
4. **Ingresso atmosferico:** esperimenti STONE e modelli CFD aiutano a studiare ablazione e riscaldamento in condizioni specificate. Non forniscono, da soli, una frazione generale di meteoriti naturali che raggiungerebbe la superficie.
5. **Vitalità all'arrivo:** i meteoriti comprovano arrivo fisico; esperimenti specifici possono registrare vitalità di un organismo in condizioni particolari. La probabilità naturale accumulata di vitalità dopo l'intera rotta non è stimabile dalle fonti compilate.

L'insediamento biologico include liberazione, sopravvivenza nell'ambiente, riproduzione e interazione ecologica. Non è inferito dall'arrivo fisico o da una prova di rientro.

## Registro di evidenze e scenari

`data/evidence_registry.json` è la fonte di verità per i parametri candidati e le citazioni. Ogni parametro registra unità, valore o fascia effettivamente sostenuti, tipo di evidenza, fonti, avvertenza e se può essere modificato nel comparatore. Quando non esiste fascia empirica appropriata, il campo resta `null`; parametri ipotetici appaiono come presupposti dell'utente. `data/interface_localizations.json` traduce note d'uso e descrizioni delle fonti per l'interfaccia, senza alterare il registro scientifico originale né i titoli bibliografici.

Uno scenario richiede identificatore, nome, valore finito, unità e categoria epistemologica. Voci osservazionali, sperimentali, risultati di modello ed estrapolazioni richiedono una fonte esistente. Presupposti dell'utente richiedono giustificazione. Intervalli richiedono limiti espliciti, contenere il valore selezionato e dichiarare la loro interpretazione. Conversioni di unità non sono implicite.

Il confronto mostra differenze di voci, provenienza e parametri assenti. Non colma mancanze, non calcola un punteggio, non moltiplica probabilità per stadio e non presume indipendenza.

## Sensibilità

`one_at_a_time_endpoint_sensitivity` è un'utilità generica per adattatori futuri, non un modello di Marte→Terra. Esegue solo quando riceve una funzione esplicitamente nominata e versionata, equazione/algoritmo, unità di uscita, fonti, presupposti, valori di riferimento e intervalli citati o marcati come presupposti.

Il metodo varia un parametro alla volta tra i suoi estremi e mantiene gli altri al valore di riferimento. Ordina ampiezze di uscita condizionali allo scenario. Non è decomposizione di varianza, non include interazioni e non garantisce che gli estremi della risposta stiano alle estremità di ingresso. Non c'è attualmente adattatore fisico registrato, quindi questa versione non identifica un'incertezza dominante. Il test usa solo una funzione lineare sintetica per verificare l'implementazione, non come dato o risultato scientifico.

## Interfaccia

L'interfaccia in `web/` presenta la catena fisica, le fasce e le fonti di ogni parametro, le limitazioni, e scenari modificabili nel browser. I valori non sono precompilati per impostazione predefinita. Parametri di riferimento che non possono essere trasposti a una roccia, come la dose o la schermatura della MSL, sono mostrati ma non modificabili. Variabili senza fascia appropriata possono essere registrate solo come presupposti con giustificazione. Le note dei parametri e i riassunti/avvertenze delle fonti sono tradotti nelle quattro lingue dell'interfaccia; titoli e metadati bibliografici mantengono l'originale.

L'interfaccia è responsiva e offre portoghese, russo, inglese di Scozia e catalano. Gli scenari restano nel `localStorage` del browser. Il progetto non usa rete per salvare voci né fa integrazione con Universo Fatorial.

## Salvaguardie per una futura integrazione quantitativa

Prima di aggiungere qualsiasi adattatore fisico, richiedere equazioni e versione riproducibili, fascia di validità, fonti di ogni parametro, condizioni al contorno, denominatori e validazione indipendente. Separare osservazione da uscita di modello e da estrapolazione. Non creare distribuzioni probabilistiche da intervalli che non le definiscono.

L'arrivo fisico, la vitalità biologica all'arrivo e l'insediamento devono continuare come esiti distinti. Non pubblicare o integrare il prototipo prima della revisione di Pedro sull'interfaccia e sull'ambito scientifico.
