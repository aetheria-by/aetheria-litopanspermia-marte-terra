> Traduzione italiana di [README.md](README.md). L'originale portoghese è autorevole.

**Lingue:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria | Marte–Terra: analisi di scenari

Prototipo indipendente per organizzare evidenze, confrontare presupposti espliciti e verificare ciò che può o non può essere stimato nel trasporto di materiale tra Marte e la Terra. Questa cartella non appartiene all'Universo Fatorial e non altera altri progetti.

## Decisione scientifica

La letteratura sostiene alcuni risultati quantitativi condizionali, come scenari di eiezione da idrocodice, integrazioni orbitali e prove di rientro. Non fornisce dati coerenti per integrare le tappe né stimare distribuzioni rappresentative di tutte esse. Per questo, questa consegna implementa uno **strumento di analisi di scenari**, e non un simulatore fisico quantitativo completo.

Le tappe sono mantenute separate: eiezione, transito interplanetario, esposizione alla radiazione, ingresso atmosferico e vitalità all'arrivo. L'insediamento biologico è distinto e resta fuori dal calcolo. Non c'è probabilità globale di panspermia, né valori predefiniti nascosti. Una tappa può ricevere un calcolo quantitativo futuro solo quando ci sarà modello implementato, parametri tracciabili e limiti documentati. Assenza di dati o di funzione validata appare come "non stimabile", non come zero o valore presunto.

Il comparatore permette di registrare scenari con valore, unità, tipo di evidenza e fonte, o, quando si tratta di un presupposto dell'utente, una giustificazione esplicita. L'analisi di sensibilità è solo un'utilità condizionale per un modello futuro: varia estremi uno a uno e non è accoppiata a equazioni fisiche di Marte→Terra. Non stima dominanza globale né include interazioni.

## Eseguire localmente

Richiede Python 3.10 o superiore, senza dipendenze esterne.

```bash
PYTHONPATH=src python3 -m aetheria_mars_earth audit
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --directory .
```

Con il server locale aperto, visita `http://localhost:8765/web/`. L'interfaccia è statica e gli scenari restano nella memoria locale del browser. Nessun dato è inviato a un server remoto.

## Struttura

- `data/evidence_registry.json`: tappe, parametri candidati, fonti, classificazione dell'evidenza e stato di stimabilità.
- `data/interface_localizations.json`: traduzioni delle note d'uso e dei riassunti/avvertenze mostrati per le fonti; i titoli bibliografici restano nella lingua originale.
- `src/aetheria_mars_earth/`: validazione di provenienza, confronto di scenari e utilità generica di sensibilità, che non rappresenta un modello fisico.
- `web/`: interfaccia di revisione e confronto, senza gamification e senza risultati numerici generati per impostazione predefinita.
- `docs/architecture.md`: moduli, contratto di dati e decisioni scientifiche.
- `docs/sources.md`: fonti primarie/revisioni e limiti di ciò che sostengono.
- `tests/`: test di salvaguardie e della logica di confronto/sensibilità; non validano fisica planetaria.

## Regole di interpretazione

Osservazioni, esperimenti, uscite di modelli ed estrapolazioni sono categorie distinte. Un intervallo non deve essere trattato come distribuzione di probabilità, salvo quando la fonte o il modello lo giustifichino esplicitamente. Ogni adattamento quantitativo futuro deve registrare algoritmo, versione, unità, fonti, fascia di validità, presupposti e sensibilità. Non inferire insediamento biologico da arrivo fisico.

Questo è un prototipo per revisione scientifica, non una versione pubblicata, un predittore di panspermia o un'affermazione che la vita sia stata trasportata tra pianeti. Non pubblicare né fare commit prima della revisione esplicita dell'ambito scientifico e dell'interfaccia.
