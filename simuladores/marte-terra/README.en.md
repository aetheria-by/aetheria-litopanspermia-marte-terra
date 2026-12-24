<!-- Portuguese is the authoritative original. This file is an English translation. -->
**Languages:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria | Mars–Earth: scenario analysis

Independent prototype to organise evidence, compare explicit assumptions and audit what can and cannot be estimated in the transport of material between Mars and Earth. This folder is not part of Universo Fatorial and does not alter other projects.

## Scientific decision

The literature supports some conditional quantitative results, such as hydrocode ejection scenarios, orbital integrations and re-entry tests. It does not provide coherent data to integrate the stages or estimate representative distributions for all of them. Therefore, this release implements a **scenario-analysis tool**, not an end-to-end quantitative physical simulator.

The stages are kept separate: ejection, interplanetary transit, radiation exposure, atmospheric entry and viability on arrival. Biological establishment is distinct and lies outside the calculation. There is no global probability of panspermia and no hidden default values. A stage can receive a future quantitative calculation only when an implemented model, traceable parameters and documented limits are available. Absence of data or a validated function is shown as “not estimable”, not as zero or an assumed value.

The comparator allows scenarios to be recorded with a value, unit, evidence type and source, or, for a user assumption, an explicit rationale. Sensitivity analysis is only a conditional utility for a future model: it varies endpoints one at a time and is not coupled to physical equations for Mars→Earth. It does not estimate global dominance or include interactions.

## Run locally

Requires Python 3.10 or later, with no external dependencies.

```bash
PYTHONPATH=src python3 -m aetheria_mars_earth audit
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --directory .
```

With the local server running, visit `http://localhost:8765/web/`. The interface is static and scenarios are stored in the browser's local storage. No data is sent to a remote server.

## Structure

- `data/evidence_registry.json`: stages, candidate parameters, sources, evidence classification and estimability status.
- `data/interface_localizations.json`: translations of usage notes and the summaries/caveats shown for sources; bibliographic titles remain in the original language.
- `src/aetheria_mars_earth/`: provenance validation, scenario comparison and generic sensitivity utility, which does not represent a physical model.
- `web/`: review and comparison interface, without gamification and without default-generated numerical results.
- `docs/architecture.md`: modules, data contract and scientific decisions.
- `docs/sources.md`: primary sources/reviews and the limits of what they support.
- `tests/`: tests of safeguards and comparison/sensitivity logic; they do not validate planetary physics.

## Rules of interpretation

Observations, experiments, model outputs and extrapolations are distinct categories. A range must not be treated as a probability distribution unless the source or model explicitly justifies this. Each future quantitative adaptation must record the algorithm, version, units, sources, range of validity, assumptions and sensitivity. Do not infer biological establishment from physical arrival.

This is a prototype for scientific review, not a published version, a panspermia predictor or a claim that life was transported between planets. Do not publish or commit before explicit review of the scientific scope and interface.
