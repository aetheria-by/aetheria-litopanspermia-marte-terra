<!-- Portuguese is the authoritative original. This file is a Scots owersettin. -->
**Leids:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria | Nucleoside Bottleneck: chain analysis

Independent Python prototype tae organise evidence, compare explicit assumptions an audit whit can an cannae be estimated in the chain frae simple precursors tae oligomer, through the nucleoside bottleneck. This folder is no pairt o Universo Fatorial an disnae alter ither projects.

This is the Python version o the nucleoside-bottleneck-chain simulator (afore available anely as a JavaScript web page). It follaes the same structur as Catalina's Mars–Yird prototype (`aetheria-mars-earth-sim-review`): `pyproject.toml`, package `src/`, `tests/`, `data/evidence_registry.json`, `docs/` an interface in `web/`. Catalina's prototype wis awready in Python; this is its parallel, on anither subject, wi the same rigour.

## Scientific decision

The literature supports some conditional quantitative results — the synthesis o Powner 2009 an the oligomerisation o Caimi 2025, ilka ane unner its ain conditions. It disnae provide a transfer atween the twa: nae study taks a crude nucleotide-synthesis product, withoot isolation, intae a polymerisation step. Sae this release implements a **chain-analysis tuil**, no an end-tae-end quantitative physical simulator or a predictor o the origin o life.

The seiven stages are keepit separate: synthesis (Powner), purines, purification/concentration, chynge o environment, transfer withoot isolation (the bottleneck, link 5), oligomerisation (Caimi) an ligation. A numerical yield is returned anely whan aw conditions match a protocol that wis actually cairried oot — Caimi 2025's exact gate: commercial monomer, pH 10–11, 50 mM, 10 cycles, deionised watter + KOH. Wi 1 cycle, anely the single-drying yields are shawn. Ootside the gate, the response is “nae yield can be stated”, distinguishin blockers (demonstrated incompatibility) frae scenarios never tested. Thare is nae overall probability for the chain or for life tae arise, nae hidden default values an nae interpolation atween regimes.

## Run locally

Requires Python 3.10 or later, wi nae external dependencies.

```bash
PYTHONPATH=src python3 -m aetheria_nucleoside audit
PYTHONPATH=src python3 -m aetheria_nucleoside evaluate
PYTHONPATH=src python3 -m aetheria_nucleoside evaluate --origin powner_crude --ph 7.7 --concentration 8 --cycles 10 --medium phoenix_salts
PYTHONPATH=src python3 -m aetheria_nucleoside chain
PYTHONPATH=src python3 -m aetheria_nucleoside compare examples/caimi-exact.json examples/powner-crude-phoenix.json
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --directory .
```

Wi the local server runnin, visit `http://localhost:8765/web/`. The interface is static an reproduces the same exact gate in JavaScript; nae data is sent tae a remote server.

## Structur

- `data/evidence_registry.json`: links, candidate parameters, sources, evidence classification an estimability status.
- `src/aetheria_nucleoside/`: `domain.py` (provenance validation an scenario comparison), `chain.py` (the rules for the seiven-link chain an Caimi's exact gate), `sensitivity.py` (generic sensitivity utility, whilk disnae represent a chain model), `cli.py`.
- `web/`: local evaluation interface, withoot gamification an withoot default-generated numerical results.
- `docs/architecture.md`: modules, data contract an scientific decisions.
- `docs/sources.md`: primary sources an limits o whit they support.
- `tests/`: tests o safeguards an exact-gate logic; they dinnae validate chemistry.
- `examples/`: twa JSON scenarios — exact Caimi an crude Powner product at Phoenix pH.

## Rules o interpretation

Observations, experiments, model ootputs an extrapolations are distinct categories. A range maunnae be treatit as a probability distribution unless the source or model explicitly justifies this. Ilka future quantitative adaptation maun record the algorithm, version, units, sources, range o validity, assumptions an sensitivity. Dinnae infer biological establishment frae physical arrival, or the origin o life frae an isolated link.

This is a prototype for scientific review, no a published version, a predictor o the origin o life or a claim that the chain haes been demonstrated. Dinnae publish or commit afore explicit review o the scientific scope an interface.

## Whit bides unverified

- The SI for Caimi 2025 haes no been read in full (figs. S16–S42 recordit as described by the main text).
- The UV dose for Powner 2009 bides unverified (nae lamp power, distance, irradiance or actinometry).
- “Nae study found” for link 5 is a recordit search result, no proof o non-existence.
- The Powner/Caimi values were no re-verified agin the primary PDFs in this build; verification here concerns internal consistency atween the code, evidence registry an audit reports in `~/workspace/research_notes/`.
