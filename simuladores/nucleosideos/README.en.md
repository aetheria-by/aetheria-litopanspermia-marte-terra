<!-- Portuguese is the authoritative original. This file is an English translation. -->
**Languages:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria | Nucleoside Bottleneck: chain analysis

Independent Python prototype to organise evidence, compare explicit assumptions and audit what can and cannot be estimated in the chain from simple precursors to oligomer, through the nucleoside bottleneck. This folder is not part of Universo Fatorial and does not alter other projects.

This is the Python version of the nucleoside-bottleneck-chain simulator (previously available only as a JavaScript web page). It follows the same structure as Catalina's Mars–Earth prototype (`aetheria-mars-earth-sim-review`): `pyproject.toml`, package `src/`, `tests/`, `data/evidence_registry.json`, `docs/` and interface in `web/`. Catalina's prototype was already in Python; this is its parallel, on another subject, with the same rigour.

## Scientific decision

The literature supports some conditional quantitative results — the synthesis of Powner 2009 and the oligomerisation of Caimi 2025, each under its own conditions. It does not provide a transfer between the two: no study takes a crude nucleotide-synthesis product, without isolation, into a polymerisation step. Therefore, this release implements a **chain-analysis tool**, not an end-to-end quantitative physical simulator or a predictor of the origin of life.

The seven stages are kept separate: synthesis (Powner), purines, purification/concentration, change of environment, transfer without isolation (the bottleneck, link 5), oligomerisation (Caimi) and ligation. A numerical yield is returned only when all conditions match a protocol that was actually carried out — Caimi 2025's exact gate: commercial monomer, pH 10–11, 50 mM, 10 cycles, deionised water + KOH. With 1 cycle, only the single-drying yields are shown. Outside the gate, the response is “no yield can be stated”, distinguishing blockers (demonstrated incompatibility) from scenarios never tested. There is no overall probability for the chain or for life to arise, no hidden default values and no interpolation between regimes.

## Run locally

Requires Python 3.10 or later, with no external dependencies.

```bash
PYTHONPATH=src python3 -m aetheria_nucleoside audit
PYTHONPATH=src python3 -m aetheria_nucleoside evaluate
PYTHONPATH=src python3 -m aetheria_nucleoside evaluate --origin powner_crude --ph 7.7 --concentration 8 --cycles 10 --medium phoenix_salts
PYTHONPATH=src python3 -m aetheria_nucleoside chain
PYTHONPATH=src python3 -m aetheria_nucleoside compare examples/caimi-exact.json examples/powner-crude-phoenix.json
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --directory .
```

With the local server running, visit `http://localhost:8765/web/`. The interface is static and reproduces the same exact gate in JavaScript; no data is sent to a remote server.

## Structure

- `data/evidence_registry.json`: links, candidate parameters, sources, evidence classification and estimability status.
- `src/aetheria_nucleoside/`: `domain.py` (provenance validation and scenario comparison), `chain.py` (the rules for the seven-link chain and Caimi's exact gate), `sensitivity.py` (generic sensitivity utility, which does not represent a chain model), `cli.py`.
- `web/`: local evaluation interface, without gamification and without default-generated numerical results.
- `docs/architecture.md`: modules, data contract and scientific decisions.
- `docs/sources.md`: primary sources and limits of what they support.
- `tests/`: tests of safeguards and exact-gate logic; they do not validate chemistry.
- `examples/`: two JSON scenarios — exact Caimi and crude Powner product at Phoenix pH.

## Rules of interpretation

Observations, experiments, model outputs and extrapolations are distinct categories. A range must not be treated as a probability distribution unless the source or model explicitly justifies this. Each future quantitative adaptation must record the algorithm, version, units, sources, range of validity, assumptions and sensitivity. Do not infer biological establishment from physical arrival, or the origin of life from an isolated link.

This is a prototype for scientific review, not a published version, a predictor of the origin of life or a claim that the chain has been demonstrated. Do not publish or commit before explicit review of the scientific scope and interface.

## What remains unverified

- The SI for Caimi 2025 has not been read in full (figs. S16–S42 recorded as described by the main text).
- The UV dose for Powner 2009 remains unverified (no lamp power, distance, irradiance or actinometry).
- “No study found” for link 5 is a recorded search result, not proof of non-existence.
- The Powner/Caimi values were not re-verified against the primary PDFs in this build; verification here concerns internal consistency between the code, evidence registry and audit reports in `~/workspace/research_notes/`.
