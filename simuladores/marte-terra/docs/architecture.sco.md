<!-- Portuguese is the authoritative original. This file is a Scots owersettin. -->
**Leids:**

| 🇧🇷<br>**[Português](architecture.md)** | 🇮🇹<br>**[Italiano](architecture.it.md)** | 🇷🇺<br>**[Русский](architecture.ru.md)** | <a href="architecture.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](architecture.en.md)** | 🇪🇸<br>**[Català](architecture.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Scientific architecture o the prototype

## Model scope

This version is a scenario-analysis an comparison tuil, no an integrated panspermia predictor. It structurs five physical stages: ejection frae Mars, interplanetary transit, radiation exposure, atmospheric entry an viability on arrival. A separate stage, biological establishment, is explicitly keepit ootside the calculation.

The literature offers nummers frae models an tests unner particular conditions. It disnae support a coherent population o initial conditions, trajectories, doses within rock an biological ootcomes that wad allou five stages tae be integrated intae an overall probability. Sae the prototype disnae implement a hydrocode, orbital propagator, radiation transport, re-entry solver or ecological model. Nae incomplete physical equation is presentit as a simulator.

## Modules an evidence status

1. **Ejection:** published hydrocodes allou specific impact scenarios. For example, a vertical-impact result associates ejection abuin 5 km/s an peak pressure o 30–50 GPa wi a conditional escapin yield. Thir parameters are no a universal rate or an impact distribution.
2. **Transit:** orbital integrations offer timescales an rare conditional cases. Exposure ages o recovered meteorites help constrain histories, but selection, pre-exposure an terrestrial residence prevent treatin them as a complete distribution o flight times.
3. **Radiation:** RAD doses in a spacecraft are no absorbed dose inside a meteorite. Withoot the spectrum, geometry, composition an history o the rock, the dose in biological material bides no estimable in this version.
4. **Atmospheric entry:** STONE experiments an CFD models help study ablation an heatin unner specified conditions. On their ain, they dinnae provide a general fraction o natural meteorites that wad reach the surface.
5. **Viability on arrival:** meteorites demonstrate physical arrival; specific experiments may record an organism's viability unner particular conditions. The cumulative natural probability o viability efter the hale route is no estimable frae the sources compiled.

Biological establishment includes release, survival in the environment, reproduction an ecological interaction. It is no inferred frae physical arrival or a re-entry test.

## Evidence an scenario registry

`data/evidence_registry.json` is the source o truth for candidate parameters an citations. Ilka parameter records its unit, supported value or range, evidence type, sources, caveat an whither it can be editit in the comparator. Whaur nae appropriate empirical range exists, the field bides `null`; hypothetical parameters appear as user assumptions. `data/interface_localizations.json` owersets usage notes an source descriptions for the interface, withoot alterin the original scientific record or bibliographic titles.

A scenario requires an identifier, name, finite value, unit an epistemic category. Observational an experimental inputs, model results an extrapolations require an existin source. User assumptions require a rationale. Ranges require explicit limits, maun contain the selected value an maun state their interpretation. Unit conversions are no implicit.

The comparison shaws differences in inputs, provenance an missin parameters. It disnae fill gaps, calculate a score, multiply probabilities by stage or assume independence.

## Sensitivity

`one_at_a_time_endpoint_sensitivity` is a generic utility for future adapters, no a Mars→Yird model. It runs anely whan gien an explicitly named an versioned function, equation/algorithm, ootput unit, sources, assumptions, reference values an ranges cited or markit as assumptions.

The method varies ane parameter at a time atween its endpoints an keeps the ithers at their reference values. It orders ootput ranges conditional on the scenario. It is no a variance decomposition, disnae include interactions an disnae guarantee that response endpoints occur at input endpoints. Thare is currently nae registered physical adapter, sae this version disnae identify a dominant uncertainty. The test uses anely a synthetic linear function tae verify the implementation, no as data or a scientific result.

## Interface

The interface in `web/` presents the physical chain, ranges an sources for ilka parameter, limitations, an editable scenarios in the browser. Values are no pre-filled by default. Reference parameters that cannae be transferred tae a rock, sic as MSL dose or shieldin, are shawn but no editable. Variables withoot an appropriate range can anely be recordit as assumptions wi a rationale. Parameter notes an source summaries/caveats are owerset intae the interface's fower leids; bibliographic titles an metadata retain the original.

The interface is responsive an offers Portuguese, Russian, Scottish English an Catalan. Scenarios are stored in the browser's `localStorage`. The project disnae use the network tae save entries an haes nae integration wi Universo Fatorial.

## Safeguards for future quantitative integration

Afore addin ony physical adapter, require reproducible equations an version, range o validity, sources for ilka parameter, boundary conditions, denominators an independent validation. Separate observation frae model ootput an extrapolation. Dinnae create probability distributions frae ranges that dinnae define them.

Physical arrival, biological viability on arrival an establishment maun bide distinct ootcomes. Dinnae publish or integrate the prototype afore review o the interface an scientific scope.
