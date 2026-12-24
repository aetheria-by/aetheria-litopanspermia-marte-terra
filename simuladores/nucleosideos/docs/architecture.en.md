<!-- Portuguese is the authoritative original. This file is an English translation. -->
**Languages:**

| 🇧🇷<br>**[Português](architecture.md)** | 🇮🇹<br>**[Italiano](architecture.it.md)** | 🇷🇺<br>**[Русский](architecture.ru.md)** | <a href="architecture.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](architecture.en.md)** | 🇪🇸<br>**[Català](architecture.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Scientific architecture of the prototype

## Model scope

This version is a chain-analysis and comparison tool, not an integrated predictor of the origin of life. It structures seven links: synthesis of activated nucleotides (Powner 2009), supply of purines, purification/concentration to 50 mM, change of environment (pH 6,5–7 to pH 10–11, salt-free water), transfer from synthesis to polymerisation without isolation (the bottleneck, link 5), oligomerisation by wet–dry cycles (Caimi 2025) and ligation/longer oligomers (Serrão 2024, Simonis 2026).

The literature offers protocol figures under particular conditions. It does not support a coherent set of conditions that would allow the seven links to be integrated into an overall probability. Accordingly, the prototype does not implement a kinetic model, an environment propagator or an ecological model. No incomplete equation is presented as a simulator, and no yield is interpolated between regimes.

## Modules and evidence status

1. **Link 1 — Synthesis (Powner):** partial. Powner makes 2′,3′-cCMP/cUMP, 1: 32% (proc. A), 46% (proc. B); 33: ~42% after UV. Aqueous steps at pH 7,0 and 6,5 in 1 M phosphate buffer; phosphorylation in urea/formamide at 100 °C; UV 254 nm, 82 h, substrate 20 mM. Pyrimidines only.
2. **Link 2 — Purines:** not estimable. Powner makes neither A nor G; Caimi's best yields depend on G (~70%, 10-mers), and the AUGC mixture requires all four bases.
3. **Link 3 — Purification/concentration:** not estimable. The route as carried out does not deliver 50 mM of 1/33 (UV input 20 mM, 33 at ~42%, ~8 mM). Concentration to 50 mM has never been tested.
4. **Link 4 — Change of environment:** not estimable. Demonstrated incompatibility for a single pot (pH 6,5–7 versus 10–11). A sequential transition is not ruled out — it is untested.
5. **Link 5 — Transfer without isolation (bottleneck):** not estimable. No study found takes a crude synthesis product, without isolation, into a polymerisation step. Bridges B1–B4 (Aitken 2023, Zhang 2025, Song 2021, Liu 2020) activate supplied monomers/oligos, not synthesised in the study, each under its own regime.
6. **Link 6 — Oligomerisation (Caimi):** quantitative only at the exact gate. Commercial BioLog monomer, 50 mM, salt-free water with KOH only, pH 10–11, 23 °C, up to 10 wet–dry cycles × 24 h. Single drying: G 65% (pH 10), C 28% (pH 11), A 17% (pH 10), U 19% (pH 12). Cycles: G ~70%, A max. 33% (n=7, pH 10), C 32% / U 25% (n=5, pH 11), AUGC 36% (pH 11); up to 10-mers (G). Outside the gate, no yield can be stated.
7. **Link 7 — Ligation:** partial. Serrão 2024 ligates pre-formed >P oligos (max. 38%, pH 9–11, 5–25 °C, 7 days); template-directed ligation is proposed, not demonstrated. Simonis 2026 is a different regime (pH 2–3, 10–98 °C, N₂, 20–30 cycles), and its “~120 units” is an aggregate/correlation scale (420 Å / 3,4 Å assumed), not a covalent chain.

The chain is never complete: even in Caimi's exact scenario, link 5 remains untested and links 2–4 remain untested as a sequence. Link 6 measured in isolation is a result about Caimi's protocol, not proof of the chain.

## The exact gate (`chain.py: evaluate_scenario`)

A numerical yield is returned only when all conditions match a protocol that was actually carried out:

- origin = `commercial` (BioLog salts, as in Caimi);
- pH between 10 and 11, inclusive (the measured optimum; the previous gate of 9,5–11,5 was narrowed in this version because 9,5 and 11,5 were not tested);
- concentration = 50 mM;
- medium = deionised water + KOH;
- cycles = 10 → yields up to 10 cycles;
- cycles = 1 → single-drying yields only, each base at its own pH, with no mention of the 10-cycle values.

Everything else returns “No yield can be stated”, distinguishing blockers from never tested:

- **Blockers:** Powner origin (crude or purified); pH ≤ 6,5 (negligible oligomerisation at pH 6); 1 M phosphate medium, urea/formamide, or Phoenix-type salts with perchlorate.
- **Never tested:** intermediate pH (including Phoenix's 7,7, the only direct measurement on Mars), pH > 11, concentration other than 50 mM (8 mM is Powner's estimated output; 10 mM is Simonis's regime; 20 mM is Powner's UV-step input), cycles 0, 2–9 or 20–30.

## Evidence and scenario registry

`data/evidence_registry.json` is the source of truth for candidate parameters and citations. Each parameter records its unit, supported value or range, evidence type, sources, caveat and whether it can be edited in the comparator. Where no appropriate empirical range exists, the field remains `null`; hypothetical parameters appear as user assumptions.

A scenario requires an identifier, name, finite value, unit and epistemic category. Observational and experimental inputs, model results and extrapolations require an existing source. User assumptions require a rationale. Unit conversions are not implicit. The comparison shows differences in inputs, provenance and missing parameters. It does not fill gaps, calculate a score, multiply probabilities by link or assume independence.

## Sensitivity

`one_at_a_time_endpoint_sensitivity` is a generic utility for future adapters, not a chain model. It runs only when given an explicitly named and versioned function, equation/algorithm, output unit, sources, assumptions, reference values and ranges cited or marked as assumptions. It varies one parameter at a time between its endpoints and keeps the others at their reference values. It is not a variance decomposition, does not include interactions and does not guarantee that response endpoints occur at input endpoints. There is currently no registered chain adapter, so this version does not identify a dominant uncertainty. The test uses only a synthetic linear function to verify the implementation, not as scientific data.

## Interface

The interface in `web/` presents the chain, ranges and sources for each parameter, limitations and an interactive evaluator that reproduces the same exact Python gate. By default, values are not populated with a yield: outside the gate, the response is always “no yield can be stated”. The interface is responsive, in Portuguese, and has no gamification. No data is sent to a remote server.

## Martian deviations (audit-report summary)

No protocol in this research area has ever been tested under any cited Martian condition. Demonstrated deviations from measured values (M1–M7 in report `martian-conditions-protocols-20261205`): Caimi pH 10–11 versus Phoenix leachate pH 7,7 ± 0,3 (2,3–3,3 units); 10 cycles (Caimi) and 20–30 cycles (Simonis) versus a single drying event documented at Sutton Island; salt-free water versus ~10 mM salts in Phoenix leachate (perchlorate 2,7 mM, Mg²⁺ 2,9 mM); 23 °C versus Gale's measured maximum air temperature, 15,9 °C; Powner's 1 M phosphate buffer with no Martian analogue; B1/B2 with 30 mM Mg²⁺ versus 2,9 mM measured; Simonis pH 2–3 versus pH 7,7. Everything else is untested, including the closest approximations (B1/B2 at pH 8, ~0,3 units from 7,7; Powner at pH 6,5–7,0, ~1 unit away).

## Safeguards for future quantitative integration

Before adding any adapter, require reproducible equations and version, range of validity, sources for each parameter, boundary conditions, denominators and independent validation. Separate observation from model output and extrapolation. Do not create probability distributions from ranges that do not define them. Synthesis, transfer, polymerisation and ligation must remain distinct outcomes. Do not publish or integrate the prototype before Pedro's review of the interface and scientific scope.
