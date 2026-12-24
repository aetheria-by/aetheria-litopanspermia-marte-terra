<!-- Portuguese is the authoritative original. This file is an English translation. -->
**Languages:**

| 🇧🇷<br>**[Português](architecture.md)** | 🇮🇹<br>**[Italiano](architecture.it.md)** | 🇷🇺<br>**[Русский](architecture.ru.md)** | <a href="architecture.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](architecture.en.md)** | 🇪🇸<br>**[Català](architecture.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Scientific architecture of the prototype

## Model scope

This version is a scenario-analysis and comparison tool, not an integrated panspermia predictor. It structures five physical stages: ejection from Mars, interplanetary transit, radiation exposure, atmospheric entry and viability on arrival. A separate stage, biological establishment, is explicitly kept outside the calculation.

The literature offers numbers from models and tests under particular conditions. It does not support a coherent population of initial conditions, trajectories, doses within rock and biological outcomes that would allow five stages to be integrated into an overall probability. Accordingly, the prototype does not implement a hydrocode, orbital propagator, radiation transport, re-entry solver or ecological model. No incomplete physical equation is presented as a simulator.

## Modules and evidence status

1. **Ejection:** published hydrocodes allow specific impact scenarios. For example, a vertical-impact result associates ejection above 5 km/s and peak pressure of 30–50 GPa with a conditional escaping yield. These parameters are not a universal rate or an impact distribution.
2. **Transit:** orbital integrations offer timescales and rare conditional cases. Exposure ages of recovered meteorites help constrain histories, but selection, pre-exposure and terrestrial residence prevent treating them as a complete distribution of flight times.
3. **Radiation:** RAD doses in a spacecraft are not absorbed dose inside a meteorite. Without the spectrum, geometry, composition and history of the rock, the dose in biological material remains not estimable in this version.
4. **Atmospheric entry:** STONE experiments and CFD models help study ablation and heating under specified conditions. On their own, they do not provide a general fraction of natural meteorites that would reach the surface.
5. **Viability on arrival:** meteorites demonstrate physical arrival; specific experiments may record an organism's viability under particular conditions. The cumulative natural probability of viability after the entire route is not estimable from the sources compiled.

Biological establishment includes release, survival in the environment, reproduction and ecological interaction. It is not inferred from physical arrival or a re-entry test.

## Evidence and scenario registry

`data/evidence_registry.json` is the source of truth for candidate parameters and citations. Each parameter records its unit, supported value or range, evidence type, sources, caveat and whether it can be edited in the comparator. Where no appropriate empirical range exists, the field remains `null`; hypothetical parameters appear as user assumptions. `data/interface_localizations.json` translates usage notes and source descriptions for the interface, without altering the original scientific record or bibliographic titles.

A scenario requires an identifier, name, finite value, unit and epistemic category. Observational and experimental inputs, model results and extrapolations require an existing source. User assumptions require a rationale. Ranges require explicit limits, must contain the selected value and must state their interpretation. Unit conversions are not implicit.

The comparison shows differences in inputs, provenance and missing parameters. It does not fill gaps, calculate a score, multiply probabilities by stage or assume independence.

## Sensitivity

`one_at_a_time_endpoint_sensitivity` is a generic utility for future adapters, not a Mars→Earth model. It runs only when given an explicitly named and versioned function, equation/algorithm, output unit, sources, assumptions, reference values and ranges cited or marked as assumptions.

The method varies one parameter at a time between its endpoints and keeps the others at their reference values. It orders output ranges conditional on the scenario. It is not a variance decomposition, does not include interactions and does not guarantee that response endpoints occur at input endpoints. There is currently no registered physical adapter, so this version does not identify a dominant uncertainty. The test uses only a synthetic linear function to verify the implementation, not as data or a scientific result.

## Interface

The interface in `web/` presents the physical chain, ranges and sources for each parameter, limitations, and editable scenarios in the browser. Values are not pre-filled by default. Reference parameters that cannot be transferred to a rock, such as MSL dose or shielding, are shown but not editable. Variables without an appropriate range can only be recorded as assumptions with a rationale. Parameter notes and source summaries/caveats are translated into the interface's four languages; bibliographic titles and metadata retain the original.

The interface is responsive and offers Portuguese, Russian, Scottish English and Catalan. Scenarios are stored in the browser's `localStorage`. The project does not use the network to save entries and has no integration with Universo Fatorial.

## Safeguards for future quantitative integration

Before adding any physical adapter, require reproducible equations and version, range of validity, sources for each parameter, boundary conditions, denominators and independent validation. Separate observation from model output and extrapolation. Do not create probability distributions from ranges that do not define them.

Physical arrival, biological viability on arrival and establishment must remain distinct outcomes. Do not publish or integrate the prototype before Pedro's review of the interface and scientific scope.
