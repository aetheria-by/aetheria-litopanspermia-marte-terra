> Traduzione italiana di [README.md](README.md). L'originale portoghese è autorevole.

**Lingue:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria | Collo di bottiglia dei nucleosidi: analisi della catena

Prototipo indipendente in Python per organizzare evidenze, confrontare
presupposti espliciti e verificare ciò che può o non può essere stimato nella catena
che va da precursori semplici all'oligomero, attraverso il collo di bottiglia dei
nucleosidi. Questa cartella non appartiene all'Universo Fatorial e non altera
altri progetti.

È la versione in Python del simulatore della catena del collo di bottiglia dei
nucleosidi (prima esisteva solo come pagina web in JavaScript). Segue la
stessa struttura del prototipo Marte–Terra di Catalina
(`aetheria-mars-earth-sim-review`): `pyproject.toml`, pacchetto `src/`,
`tests/`, `data/evidence_registry.json`, `docs/` e interfaccia in `web/`.
Il prototipo di Catalina era già Python; questo è il suo parallelo, su altro
tema, con lo stesso rigore.

## Decisione scientifica

La letteratura sostiene alcuni risultati quantitativi condizionali — la
sintesi di Powner 2009 e l'oligomerizzazione di Caimi 2025, ciascuna nelle sue
condizioni. Non fornisce un trasferimento tra le due: nessuno studio
porta un prodotto grezzo di sintesi di nucleotidi, senza isolamento, a un
passo di polimerizzazione. Per questo, questa consegna implementa uno **strumento
di analisi della catena**, e non un simulatore fisico quantitativo completo,
né un predittore di origine della vita.

Le sette tappe sono mantenute separate: sintesi (Powner), purine,
purificazione/concentrazione, cambio di ambiente, trasferimento senza
isolamento (il collo di bottiglia, anello 5), oligomerizzazione (Caimi) e legame. Un
rendimento numerico è restituito solo quando tutte le condizioni coincidono
con un protocollo realmente eseguito — la porta esatta di Caimi 2025:
monomero commerciale, pH 10–11, 50 mM, 10 cicli, acqua deionizzata + KOH.
Con 1 ciclo, compaiono solo i rendimenti di essiccamento unico. Fuori dalla porta,
la risposta è "nessun rendimento può essere affermato", distinguendo
bloccanti (incompatibilità dimostrata) da scenari mai testati.
Non c'è probabilità globale della catena, né della vita che sorge, né valori
predefiniti nascosti, né interpolazione tra regimi.

## Eseguire localmente

Richiede Python 3.10 o superiore, senza dipendenze esterne.

```bash
PYTHONPATH=src python3 -m aetheria_nucleoside audit
PYTHONPATH=src python3 -m aetheria_nucleoside evaluate
PYTHONPATH=src python3 -m aetheria_nucleoside evaluate --origin powner_crude --ph 7.7 --concentration 8 --cycles 10 --medium phoenix_salts
PYTHONPATH=src python3 -m aetheria_nucleoside chain
PYTHONPATH=src python3 -m aetheria_nucleoside compare examples/caimi-exact.json examples/powner-crude-phoenix.json
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --directory .
```

Con il server locale aperto, visita `http://localhost:8765/web/`. L'
interfaccia è statica e riproduce la stessa porta esatta in JavaScript; nessun
dato è inviato a un server remoto.

## Struttura

- `data/evidence_registry.json`: anelli, parametri candidati, fonti,
  classificazione dell'evidenza e stato di stimabilità.
- `src/aetheria_nucleoside/`: `domain.py` (validazione di provenienza e
  confronto di scenari), `chain.py` (le regole della catena di sette anelli e
  della porta esatta di Caimi), `sensitivity.py` (utilità generica di
  sensibilità, che non rappresenta un modello della catena), `cli.py`.
- `web/`: interfaccia locale di valutazione, senza gamification e senza risultati
  numerici generati per impostazione predefinita.
- `docs/architecture.md`: moduli, contratto di dati e decisioni scientifiche.
- `docs/sources.md`: fonti primarie e limiti di ciò che sostengono.
- `tests/`: test delle salvaguardie e della logica della porta esatta; non
  validano chimica.
- `examples/`: due scenari JSON — Caimi esatto e prodotto grezzo di Powner
  a pH di Phoenix.

## Regole di interpretazione

Osservazioni, esperimenti, uscite di modelli ed estrapolazioni sono
categorie distinte. Un intervallo non deve essere trattato come distribuzione
di probabilità, salvo quando la fonte o il modello lo giustifichino
esplicitamente. Ogni adattamento quantitativo futuro deve registrare
algoritmo, versione, unità, fonti, fascia di validità, presupposti e
sensibilità. Non inferire insediamento biologico da arrivo fisico, né origine della vita da un anello isolato.

Questo è un prototipo per revisione scientifica, non una versione pubblicata,
un predittore di origine della vita o un'affermazione che la catena sia stata
dimostrata. Non pubblicare né fare commit prima della revisione esplicita
dell'ambito scientifico e dell'interfaccia.

## Cosa resta senza verifica

- La SI di Caimi 2025 non è stata letta per intero (figg. S16–S42 registrate
  come il testo principale le descrive).
- La dose di UV di Powner 2009 resta senza verifica (senza potenza della
  lampada, distanza, irradianza o actinometria).
- "Nessuno studio trovato" per l'anello 5 è un risultato di ricerca con
  registro, non prova di inesistenza.
- I valori di Powner/Caimi non sono stati riverificati contro i PDF
  primari in questa costruzione; la verifica qui è di consistenza interna
  tra il codice, il registro di evidenze e i rapporti di audit in
  `~/workspace/research_notes/`.
