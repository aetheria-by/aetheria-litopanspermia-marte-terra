**Languages:**

| 🇧🇷<br>**[Português](README.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|

> English translation of [README.md](README.md). The Portuguese original is authoritative.

# Aetheria — Lithopanspermia Mars–Earth

**Public page:** https://aetheria-by.github.io/aetheria-litopanspermia-marte-terra/
**Repository:** https://github.com/aetheria-by/aetheria-litopanspermia-marte-terra

This repository gathers what science knows, and does not yet know, about the hypothesis of lithopanspermia between Mars and Earth. Martian rocks have reached Earth; the transfer of life, however, has not been demonstrated.

## Scope

This synthesis page, in Portuguese, deals with the transfer of life between Mars and Earth, with evidence, experiments, models and hypotheses about lithopanspermia. The research history also covers the possible origin of life on Mars, biosignatures, their preservation and what missions can detect, always with limits and scientific references.

## What we do not claim

- We do not claim that Martian life was transferred to Earth.
- We do not claim that panspermia occurred.
- We do not treat the output of a model as observed data.
- We do not use a universal shock-survival curve.

## How to read

The page distinguishes four kinds of claim:

- **Evidence:** what was observed and measured, with a primary source.
- **Experiments:** what was tested in the laboratory or in orbit, under the conditions tested and with explicit limits.
- **Models:** what was calculated from stated hypotheses, with ranges and sensitivity; it is not a measurement.
- **Hypotheses:** what remains open, together with the test that could weaken or strengthen it.

## Main conclusions, with calibration

- **Delivery of building blocks, observed:** amino acids, nucleobases, ribose and other compounds were found in meteorites and in pristine samples from Ryugu and Bennu, with isotopic and racemic evidence of extraterrestrial and abiotic origin.
- **Delivery of life, not demonstrated:** no nucleoside, nucleotide, oligonucleotide or assembled membrane was reported in these inventories; no cited study demonstrates that panspermia actually occurred.
- **The nucleoside bottleneck:** Powner et al. (2009) demonstrated in the laboratory a route to activated pyrimidine ribonucleotides, without assembling ribose and base separately. This establishes chemical plausibility, not proof of occurrence on the early Earth; it does not make purines, nor does it produce self-replicating RNA or life.
- **Transport:** transit times form a distribution, not a single value. Shock and radiation survival depend on the species, the matrix, the pressure regime and the method. Burchell et al. (2004) measured recovery after simulated impacts with porous ceramic projectiles against agar or ice; they did not observe natural planetary ejection. Pressures are estimated by model, and the initial load may have uncertainty of up to a factor of 10.
- **N_arr:** the expected number of viable arrivals, not the probability of colonisation. Arrival and establishment are distinct steps. N_arr > 1 is a working threshold, not proof of occurrence.
- **The Mars test:** biochemical similarity, on its own, does not demonstrate common ancestry; difference, on its own, does not prove independent origins. Convergence, divergence, exchanges between planets and contamination must be considered.
- **Origin of life on Mars:** hydrothermal sources and wet–dry cycles are scenarios of prebiotic chemistry, not reports of observed abiogenesis. Vesicle experiments model some obstacles, but did not produce life.
- **Biosignatures:** the findings from Jezero and Gale include organic signals and mineral–organic associations of interest, still without biological confirmation. Geological context and abiotic explanations remain decisive.
- **Chance of observation:** there are no data that allow a reliable total percentage to be established. The probability depends on life having arisen, on its signals having been preserved, on the rover sampling the right place, and on the instruments distinguishing the signal from non-biological alternatives.

## Active research

The update of 4 December 2026 adds to the history the origin of life, detectable biosignatures, preservation and current or planned missions. The central conclusion on lithopanspermia remains: rock transport is observed; the transfer of life is not. [Read the dated record and its sources](docs/research/2026-12-04-origem-e-biossinais.md).

As Aetheria's own contribution, the [note of 5 December on Mars–Earth transfer](docs/research/2026-12-05-litopanspermia-marte-terra-evidencias-e-limites.md) distinguishes observations, experiments, models, hypotheses and gaps, without altering the conclusions already published.

The detailed Bright Angel study now has its own [public page](https://aetheria-by.github.io/aetheria-litopanspermia-marte-terra/origem-da-vida-e-biossinais-em-marte/) and its own [folder in the repository](docs/origem-da-vida-e-biossinais-em-marte/), distinct from the page on Mars–Earth lithopanspermia. The addition brings together rover measurements, 2026 analyses, competing hypotheses and their limits, without replacing the general record already published.

## Repository structure

```
.
├── README.md          # this file: what it is, what it does not claim, how to read
└── docs/
    ├── index.html      # public page on Mars–Earth lithopanspermia
    ├── research/
    │   ├── 2026-12-04-origem-e-biossinais.md  # general research synthesis
    │   └── 2026-12-05-litopanspermia-marte-terra-evidencias-e-limites.md  # research note
    └── origem-da-vida-e-biossinais-em-marte/
        ├── index.html
        ├── 2026-12-04-bright-angel.md          # dated addition on Bright Angel
        └── assets/                              # NASA/JPL images with credits
```

- `docs/index.html` remains the lithopanspermia page, in a single file with no build dependencies.
- `docs/origem-da-vida-e-biossinais-em-marte/` contains an independent public area, also static, on the origin of life and biosignatures on Mars.
- `docs/research/` preserves the general synthesis and dated updates, without replacing the history.
- There are no private data in this repository.

## Main sources

- Burchell, Mann & Bunch (2004). Survival of bacteria and spores under extreme shock pressures. *MNRAS* 352:1273–1278. https://academic.oup.com/mnras/article/352/4/1273/1076022
- Horneck et al. (2008). Microbial rock inhabitants survive hypervelocity impacts on Mars-like host planets. *Astrobiology* 8:17–44. https://oro.open.ac.uk/27306/
- Powner, Gerland & Sutherland (2009). Synthesis of activated pyrimidine ribonucleotides in prebiotically plausible conditions. *Nature* 459:239–242. https://pubmed.ncbi.nlm.nih.gov/19444213/
- Becker et al. / Carell et al. (2019). Unified prebiotically plausible synthesis of pyrimidine and purine RNA ribonucleotides. *Science* 366:76–82. https://pubmed.ncbi.nlm.nih.gov/31604305/
- Dávila (2021). Life on Mars: Independent Genesis or Common Ancestor? *Astrobiology* 21:802–812. https://pubmed.ncbi.nlm.nih.gov/33848439/
- Kawaguchi et al. (2020). Tanpopo: DNA damage and survival time course of deinococcal cell pellets during 3 years of exposure to outer space. *Front. Microbiol.* 11:2050. https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2020.02050/full
- METEORITE / STONE: growth recovered in 4 of 24 wells after orbit and re-entry; STONE-5 and STONE-6 did not recover the organisms tested in their respective setups and conditions. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0132611
- Martins et al. (2008). Extraterrestrial nucleobases in the Murchison meteorite. *Earth Planet. Sci. Lett.* 270:130–136.
- Furukawa et al. (2019). Extraterrestrial ribose and other sugars in primitive meteorites. *PNAS* 116:24440–24445. https://pmc.ncbi.nlm.nih.gov/articles/PMC6900709/
- Naraoka et al. (2023). Soluble organic molecules in samples of the carbonaceous asteroid (162173) Ryugu. *Science* 379:eabn9033.
- Oba et al. (2023). Uracil in the carbonaceous asteroid (162173) Ryugu. *Nat. Commun.* 14:1292. https://pmc.ncbi.nlm.nih.gov/articles/PMC10030641/
- Glavin et al. (2025). Abundant ammonia and nitrogen-rich soluble organic matter in samples from asteroid (101955) Bennu. *Nat. Astron.* https://www.nature.com/articles/s41550-024-02472-9
- Zhao et al. (2026). Colony formation of *D. radiodurans* after dynamic compression. https://doi.org/10.1038/s41598-026-37134-5 — wet and confined cells, without a classical shock wave; the 2.9 GPa point has an imprecise count. It is not a rock-ejection assay.
- Willis et al. (2006). Survival of *E. coli* in suspension after shocks of 220–260 MPa. https://doi.org/10.1016/j.epsl.2006.03.054 — species, regime and methods differ; it is not a direct comparison with Zhao et al.
- Turyshev (2026). Natural Lithopanspermia to Earth, v3, preprint. https://arxiv.org/html/2604.03916 — semi-analytic model, not a measurement. Transport of life is distinct from the initial origin of life.
- National Academies (2026). *A Science Strategy for the Human Exploration of Mars*, Appendix G. https://www.nationalacademies.org/read/28594/chapter/16

The complete list is in the references section of the public page, with the verification level of each source.

## Corrections

Corrections supported by a primary source are welcome. When proposing one, indicate the passage, the source and what changes in the conclusion; do not generalise a result to conditions the study did not test.

## Public identity

Aetheria is the public identity of this research project, published by the profile `aetheria-by`.
