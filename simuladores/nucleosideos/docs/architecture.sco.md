<!-- Portuguese is the authoritative original. This file is a Scots owersettin. -->
**Leids:**

| 🇧🇷<br>**[Português](architecture.md)** | 🇮🇹<br>**[Italiano](architecture.it.md)** | 🇷🇺<br>**[Русский](architecture.ru.md)** | <a href="architecture.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](architecture.en.md)** | 🇪🇸<br>**[Català](architecture.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Scientific architecture o the prototype

## Model scope

This version is a chain-analysis an comparison tuil, no an integrated predictor o the origin o life. It structurs seiven links: synthesis o activated nucleotides (Powner 2009), supply o purines, purification/concentration tae 50 mM, chynge o environment (pH 6,5–7 tae pH 10–11, salt-free watter), transfer frae synthesis tae polymerisation withoot isolation (the bottleneck, link 5), oligomerisation by wet–dry cycles (Caimi 2025) an ligation/longer oligomers (Serrão 2024, Simonis 2026).

The literature offers protocol figures unner particular conditions. It disnae support a coherent set o conditions that wad allou the seiven links tae be integrated intae an overall probability. Sae the prototype disnae implement a kinetic model, an environment propagator or an ecological model. Nae incomplete equation is presentit as a simulator, an nae yield is interpolated atween regimes.

## Modules an evidence status

1. **Link 1 — Synthesis (Powner):** partial. Powner maks 2′,3′-cCMP/cUMP, 1: 32% (proc. A), 46% (proc. B); 33: ~42% efter UV. Aqueous steps at pH 7,0 an 6,5 in 1 M phosphate buffer; phosphorylation in urea/formamide at 100 °C; UV 254 nm, 82 h, substrate 20 mM. Pyrimidines anely.
2. **Link 2 — Purines:** no estimable. Powner maks neither A nor G; Caimi's best yields depend on G (~70%, 10-mers), an the AUGC mixture requires aw fower bases.
3. **Link 3 — Purification/concentration:** no estimable. The route as cairried oot disnae deliver 50 mM o 1/33 (UV input 20 mM, 33 at ~42%, ~8 mM). Concentration tae 50 mM haes never been tested.
4. **Link 4 — Chynge o environment:** no estimable. Demonstrated incompatibility for a single pot (pH 6,5–7 versus 10–11). A sequential transition is no ruled oot — it is untested.
5. **Link 5 — Transfer withoot isolation (bottleneck):** no estimable. Nae study found taks a crude synthesis product, withoot isolation, intae a polymerisation step. Bridges B1–B4 (Aitken 2023, Zhang 2025, Song 2021, Liu 2020) activate supplied monomers/oligos, no synthesised in the study, ilka ane unner its ain regime.
6. **Link 6 — Oligomerisation (Caimi):** quantitative anely at the exact gate. Commercial BioLog monomer, 50 mM, salt-free watter wi KOH anely, pH 10–11, 23 °C, up tae 10 wet–dry cycles × 24 h. Single drying: G 65% (pH 10), C 28% (pH 11), A 17% (pH 10), U 19% (pH 12). Cycles: G ~70%, A max. 33% (n=7, pH 10), C 32% / U 25% (n=5, pH 11), AUGC 36% (pH 11); up tae 10-mers (G). Ootside the gate, nae yield can be stated.
7. **Link 7 — Ligation:** partial. Serrão 2024 ligates pre-formed >P oligos (max. 38%, pH 9–11, 5–25 °C, 7 days); template-directed ligation is proposed, no demonstrated. Simonis 2026 is a different regime (pH 2–3, 10–98 °C, N₂, 20–30 cycles), an its “~120 units” is an aggregate/correlation scale (420 Å / 3,4 Å assumed), no a covalent chain.

The chain is never complete: even in Caimi's exact scenario, link 5 bides untested an links 2–4 bide untested as a sequence. Link 6 measured in isolation is a result aboot Caimi's protocol, no proof o the chain.

## The exact gate (`chain.py: evaluate_scenario`)

A numerical yield is returned anely whan aw conditions match a protocol that wis actually cairried oot:

- origin = `commercial` (BioLog salts, as in Caimi);
- pH atween 10 an 11, inclusive (the measured optimum; the previous gate o 9,5–11,5 wis narrowed in this version acause 9,5 an 11,5 were no tested);
- concentration = 50 mM;
- medium = deionised watter + KOH;
- cycles = 10 → yields up tae 10 cycles;
- cycles = 1 → single-drying yields anely, ilka base at its ain pH, wi nae mention o the 10-cycle values.

Awthin else returns “Nae yield can be stated”, distinguishin blockers frae never tested:

- **Blockers:** Powner origin (crude or purified); pH ≤ 6,5 (negligible oligomerisation at pH 6); 1 M phosphate medium, urea/formamide, or Phoenix-type salts wi perchlorate.
- **Never tested:** intermediate pH (includin Phoenix's 7,7, the anely direct measurement on Mars), pH > 11, concentration ither nor 50 mM (8 mM is Powner's estimated ootput; 10 mM is Simonis's regime; 20 mM is Powner's UV-step input), cycles 0, 2–9 or 20–30.

## Evidence an scenario registry

`data/evidence_registry.json` is the source o truth for candidate parameters an citations. Ilka parameter records its unit, supported value or range, evidence type, sources, caveat an whither it can be editit in the comparator. Whaur nae appropriate empirical range exists, the field bides `null`; hypothetical parameters appear as user assumptions.

A scenario requires an identifier, name, finite value, unit an epistemic category. Observational an experimental inputs, model results an extrapolations require an existin source. User assumptions require a rationale. Unit conversions are no implicit. The comparison shaws differences in inputs, provenance an missin parameters. It disnae fill gaps, calculate a score, multiply probabilities by link or assume independence.

## Sensitivity

`one_at_a_time_endpoint_sensitivity` is a generic utility for future adapters, no a chain model. It runs anely whan gien an explicitly named an versioned function, equation/algorithm, ootput unit, sources, assumptions, reference values an ranges cited or markit as assumptions. It varies ane parameter at a time atween its endpoints an keeps the ithers at their reference values. It is no a variance decomposition, disnae include interactions an disnae guarantee that response endpoints occur at input endpoints. Thare is currently nae registered chain adapter, sae this version disnae identify a dominant uncertainty. The test uses anely a synthetic linear function tae verify the implementation, no as scientific data.

## Interface

The interface in `web/` presents the chain, ranges an sources for ilka parameter, limitations an an interactive evaluator that reproduces the same exact Python gate. By default, values are no populated wi a yield: ootside the gate, the response is aye “nae yield can be stated”. The interface is responsive, in Portuguese, an haes nae gamification. Nae data is sent tae a remote server.

## Martian deviations (audit-report summary)

Nae protocol in this research area haes ever been tested unner ony cited Martian condition. Demonstrated deviations frae measured values (M1–M7 in report `martian-conditions-protocols-20261205`): Caimi pH 10–11 versus Phoenix leachate pH 7,7 ± 0,3 (2,3–3,3 units); 10 cycles (Caimi) an 20–30 cycles (Simonis) versus a single drying event documented at Sutton Island; salt-free watter versus ~10 mM salts in Phoenix leachate (perchlorate 2,7 mM, Mg²⁺ 2,9 mM); 23 °C versus Gale's measured maximum air temperature, 15,9 °C; Powner's 1 M phosphate buffer wi nae Martian analogue; B1/B2 wi 30 mM Mg²⁺ versus 2,9 mM measured; Simonis pH 2–3 versus pH 7,7. Awthin else is untested, includin the closest approximations (B1/B2 at pH 8, ~0,3 units frae 7,7; Powner at pH 6,5–7,0, ~1 unit awa).

## Safeguards for future quantitative integration

Afore addin ony adapter, require reproducible equations an version, range o validity, sources for ilka parameter, boundary conditions, denominators an independent validation. Separate observation frae model ootput an extrapolation. Dinnae create probability distributions frae ranges that dinnae define them. Synthesis, transfer, polymerisation an ligation maun bide distinct ootcomes. Dinnae publish or integrate the prototype afore review o the interface an scientific scope.
