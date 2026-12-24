<!-- Portuguese is the authoritative original. This file is a Scots owersettin. -->
**Leids:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria | Mars–Yird: scenario analysis

Independent prototype tae organise evidence, compare explicit assumptions an audit whit can an cannae be estimated in the transport o material atween Mars an Yird. This folder is no pairt o Universo Fatorial an disnae alter ither projects.

## Scientific decision

The literature supports some conditional quantitative results, sic as hydrocode ejection scenarios, orbital integrations an re-entry tests. It disnae provide coherent data tae integrate the stages or estimate representative distributions for aw o them. Sae this release implements a **scenario-analysis tuil**, no an end-tae-end quantitative physical simulator.

The stages are keepit separate: ejection, interplanetary transit, radiation exposure, atmospheric entry an viability on arrival. Biological establishment is distinct an lies ootside the calculation. Thare is nae global probability o panspermia an nae hidden default values. A stage can receive a future quantitative calculation anely whan an implemented model, traceable parameters an documented limits are available. Absence o data or a validated function is shawn as “no estimable”, no as zero or an assumed value.

The comparator allous scenarios tae be recordit wi a value, unit, evidence type an source, or, for a user assumption, an explicit rationale. Sensitivity analysis is anely a conditional utility for a future model: it varies endpoints ane at a time an is no coupled tae physical equations for Mars→Yird. It disnae estimate global dominance or include interactions.

## Run locally

Requires Python 3.10 or later, wi nae external dependencies.

```bash
PYTHONPATH=src python3 -m aetheria_mars_earth audit
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --directory .
```

Wi the local server runnin, visit `http://localhost:8765/web/`. The interface is static an scenarios are stored in the browser's local storage. Nae data is sent tae a remote server.

## Structur

- `data/evidence_registry.json`: stages, candidate parameters, sources, evidence classification an estimability status.
- `data/interface_localizations.json`: owersettins o usage notes an the summaries/caveats shawn for sources; bibliographic titles bide in the original leid.
- `src/aetheria_mars_earth/`: provenance validation, scenario comparison an generic sensitivity utility, whilk disnae represent a physical model.
- `web/`: review an comparison interface, withoot gamification an withoot default-generated numerical results.
- `docs/architecture.md`: modules, data contract an scientific decisions.
- `docs/sources.md`: primary sources/reviews an the limits o whit they support.
- `tests/`: tests o safeguards an comparison/sensitivity logic; they dinnae validate planetary physics.

## Rules o interpretation

Observations, experiments, model ootputs an extrapolations are distinct categories. A range maunnae be treatit as a probability distribution unless the source or model explicitly justifies this. Ilka future quantitative adaptation maun record the algorithm, version, units, sources, range o validity, assumptions an sensitivity. Dinnae infer biological establishment frae physical arrival.

This is a prototype for scientific review, no a published version, a panspermia predictor or a claim that life wis transported atween planets. Dinnae publish or commit afore explicit review o the scientific scope an interface.
