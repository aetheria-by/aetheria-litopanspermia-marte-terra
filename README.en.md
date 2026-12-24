<!-- Portuguese is the authoritative original. This file is an English translation. -->
**Languages:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria — Mars–Earth Lithopanspermia

**Public page:** https://aetheria-by.github.io/aetheria-litopanspermia-marte-terra/
**Repository:** https://github.com/aetheria-by/aetheria-litopanspermia-marte-terra

This repository brings together what science knows, and does not yet know, about the hypothesis of lithopanspermia between Mars and Earth. Martian rocks have reached Earth; the transfer of life, however, has not been demonstrated.

## Main contents

| Material | Editable source | PDF |
|---|---|---|
| Independent analysis Mars–Earth | [2026-12-05-litopanspermia-marte-terra](docs/research/analises-independentes/2026-12-05-litopanspermia-marte-terra.en.md) | [PDF](docs/research/analises-independentes/2026-12-05-litopanspermia-marte-terra.en.pdf) |

## Simulators

Two Python programmes from this same research initiative, to examine in detail the stages summarised above.

- [Mars–Earth](simuladores/marte-terra/) — analysis of Mars–Earth transport scenarios: ejection, transit, radiation, atmospheric entry and viability on arrival. A scenario-comparison tool, not an end-to-end physical simulator; it does not calculate the global probability of panspermia. 12 tests.
- [Nucleosides](simuladores/nucleosideos/) — the nucleoside bottleneck chain, from precursor synthesis to oligomerisation. Link 5, transfer without isolation, is the bottleneck and has not been demonstrated in any study examined. Numerical yield only in the exact Caimi 2025 scenario. 20 tests.

## Scope

This Portuguese synthesis page addresses the transfer of life between Mars and Earth, with evidence, experiments, models and hypotheses concerning lithopanspermia. The research record also covers the possible origin of life on Mars, biosignatures, their preservation and what missions can detect, always with scientific limits and references.

## What we do not claim

- We do not claim that Martian life was transferred to Earth.
- We do not claim that panspermia occurred.
- We do not treat a model output as observed data.
- We do not use a universal shock-survival curve.

## How to read this page

The page distinguishes four types of claim:

- **Evidence:** what was observed and measured, with a primary source.
- **Experiments:** what was tested in the laboratory or in orbit, under the tested conditions and with explicit limits.
- **Models:** what was calculated from stated assumptions, with ranges and sensitivity; this is not a measurement.
- **Hypotheses:** what remains open, accompanied by the test that could weaken or strengthen it.

## Main conclusions, calibrated

- **Delivery of building blocks, observed:** amino acids, nucleobases, ribose and other compounds have been found in meteorites and pristine samples from Ryugu and Bennu, with isotopic and racemic evidence of extraterrestrial and abiotic origin.
- **Delivery of life, not demonstrated:** no nucleoside, nucleotide, oligonucleotide or assembled membrane has been reported in these inventories; no cited study demonstrates that panspermia actually occurred.
- **Nucleoside bottleneck:** Powner et al. (2009) demonstrated in the laboratory a route to activated pyrimidine ribonucleotides without assembling ribose and base separately. This establishes chemical plausibility, not proof of occurrence on the early Earth; it does not make purines or produce self-replicating RNA or life.
- **Transport:** transit times form a distribution, not a single value. Survival of shock and radiation depends on species, matrix, pressure regime and method. Burchell et al. (2004) measured recovery after simulated impacts with porous ceramic projectiles against agar or ice; they did not observe natural planetary ejection. Pressures are model-estimated, and the initial load may have uncertainty of up to a factor of 10.
- **N_arr:** expected number of viable arrivals, not probability of colonisation. Arrival and establishment are distinct stages. N_arr > 1 is a working threshold, not proof that it occurred.
- **Test of Mars:** biochemical similarity alone does not demonstrate common ancestry; difference alone does not prove independent origins. Convergence, divergence, exchanges between planets and contamination must be considered.
- **Origin of life on Mars:** hydrothermal vents and wet–dry cycles are prebiotic-chemistry scenarios, not accounts of observed abiogenesis. Vesicle experiments model some obstacles, but have not produced life.
- **Biosignatures:** Jezero and Gale findings include organic signals and mineral–organic associations of interest, still without biological confirmation. Geological context and abiotic explanations remain decisive.
- **Chance of observation:** there are no data that allow a reliable overall percentage to be established. The probability depends on life having arisen, its signs having been preserved, the rover sampling the right location and the instruments distinguishing the signal from non-biological alternatives.

## Active research

The update of 4 December 2026 adds the origin of life, detectable biosignatures, preservation and current or planned missions to the research record. The central conclusion about lithopanspermia remains: rock transport is observed; transfer of life is not. [Read the dated record and its sources](docs/research/2026-12-04-origem-e-biossinais.md).

As Aetheria's own contribution, the [5 December note on Mars–Earth transfer](docs/research/2026-12-05-litopanspermia-marte-terra-evidencias-e-limites.md) distinguishes observations, experiments, models, hypotheses and gaps, without changing the conclusions already published.

The detailed study of Bright Angel now has its own [public page](https://aetheria-by.github.io/aetheria-litopanspermia-marte-terra/origem-da-vida-e-biossinais-em-marte/) and its own [repository folder](docs/origem-da-vida-e-biossinais-em-marte/), separate from the page on Mars–Earth lithopanspermia.
The addition brings together rover measurements, 2026 analyses, competing hypotheses and their limits, without replacing the general record already published.

## Reproducible tool: F_bur

To calculate the protected fraction `F_bur` from equations (19)–(21) of Turyshev v3, there is now a dependency-free Python script, automated tests and documentation in five languages. Do not take `F_bur` as a probability of survival or establishment; `β = 3,5` is a sensitivity, not a universal law of spall. The documentation also distinguishes the reciprocals: with `γ = 3`, `1/F_bur ≈ 73,42`; with `γ = 2`, `F_bur ≈ 1,595 × 10⁻³` and `1/F_bur ≈ 626,97` for the reference parameters. [Português](docs/tools/f_bur/README.md) · [Italiano](docs/tools/f_bur/README.it.md) · [Русский](docs/tools/f_bur/README.ru.md) · [English (Scotland)](docs/tools/f_bur/README.en-GB.md) · [Català](docs/tools/f_bur/README.ca.md).

## Repository structure
```
.
├── .github/workflows/
│   └── f-bur-tests.yml       # tests on push, pull request and manual run
├── README.md                 # scope, limits and tools, with language selector
├── tools/
│   └── f_bur.py              # calculation and command-line interface
├── tests/
│   └── test_f_bur.py         # automated tests
└── docs/
    ├── index.html            # public page on Mars–Earth lithopanspermia
    ├── research/
    │   ├── 2026-12-04-origem-e-biossinais.md  # general research synthesis
    │   ├── 2026-12-05-litopanspermia-marte-terra-evidencias-e-limites.md  # research note
    │   └── analises-independentes/  # independent analyses
    ├── tools/f_bur/          # documentation in Portuguese, Russian, Scottish English and Catalan
    └── origem-da-vida-e-biossinais-em-marte/
        ├── index.html
        ├── 2026-12-04-bright-angel.md          # dated addition on Bright Angel
        └── assets/                              # NASA/JPL images with credits
```

- `docs/index.html` remains the lithopanspermia page, in a file with no build dependencies.
- `docs/origem-da-vida-e-biossinais-em-marte/` contains an independent public area, also static, on the origin of life and biosignatures on Mars.
- `docs/research/` preserves the general synthesis and dated updates, without replacing the historical record.
- There is no private data in this repository.

## Main sources

- Burchell, Mann & Bunch (2004). Survival of bacteria and spores under extreme shock pressures. *MNRAS* 352:1273–1278. https://academic.oup.com/mnras/article/352/4/1273/1076022
- Horneck et al. (2008). Microbial rock inhabitants survive hypervelocity impacts on Mars-like host planets. *Astrobiology* 8:17–44. https://oro.open.ac.uk/27306/
- Powner, Gerland & Sutherland (2009). Synthesis of activated pyrimidine ribonucleotides in prebiotically plausible conditions. *Nature* 459:239–242. https://pubmed.ncbi.nlm.nih.gov/19444213/
- Becker et al. / Carell et al. (2019). Unified prebiotically plausible synthesis of pyrimidine and purine RNA ribonucleotides. *Science* 366:76–82. https://pubmed.ncbi.nlm.nih.gov/31604305/
- Dávila (2021). Life on Mars: Independent Genesis or Common Ancestor? *Astrobiology* 21:802–812. https://pubmed.ncbi.nlm.nih.gov/33848439/
- Kawaguchi et al. (2020). Tanpopo: DNA damage and survival time course of deinococcal cell pellets during 3 years of exposure to outer space. *Front. Microbiol.* 11:2050. https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2020.02050/full
- METEORITE / STONE: growth recovered in 4 of 24 wells after orbit and re-entry; STONE-5 and STONE-6 did not recover the organisms tested in their respective configurations and conditions. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0132611
- Martins et al. (2008). Extraterrestrial nucleobases in the Murchison meteorite. *Earth Planet. Sci. Lett.* 270:130–136.
- Furukawa et al. (2019). Extraterrestrial ribose and other sugars in primitive meteorites. *PNAS* 116:24440–24445. https://pmc.ncbi.nlm.nih.gov/articles/PMC6900709/
- Naraoka et al. (2023). Soluble organic molecules in samples of the carbonaceous asteroid (162173) Ryugu. *Science* 379:eabn9033.
- Oba et al. (2023). Uracil in the carbonaceous asteroid (162173) Ryugu. *Nat. Commun.* 14:1292. https://pmc.ncbi.nlm.nih.gov/articles/PMC10030641/
- Glavin et al. (2025). Abundant ammonia and nitrogen-rich soluble organic matter in samples from asteroid (101955) Bennu. *Nat. Astron.* https://www.nature.com/articles/s41550-024-02472-9
- Zhao et al. (2026). Colony formation of *D. radiodurans* after dynamic compression. https://doi.org/10.1038/s41598-026-37134-5 – wet, confined cells, without a classical shock wave; the 2,9 GPa point has imprecise counting. It is not a rock-ejection test.
- Willis et al. (2006). Survival of *E. coli* in suspension after shocks of 220–260 MPa. https://doi.org/10.1016/j.epsl.2006.03.054 – species, regime and methods differ; this is not a direct comparison with Zhao et al.
- Turyshev (2026). Natural Lithopanspermia to Earth, v3, preprint. https://arxiv.org/html/2604.03916 – semi-analytical model, not a measurement. Transport of life is distinct from the initial origin of life.
- National Academies (2026). *A Science Strategy for the Human Exploration of Mars*, Appendix G. https://www.nationalacademies.org/read/28594/chapter/16

The public page's references section contains the complete list, with the verification level for each source.

## Corrections

Corrections supported by primary sources are welcome. When proposing one, indicate the passage, the source and what changes in the conclusion; do not generalise a result to conditions the study did not test.

## Public identity

Aetheria is the public identity of this research project, published by the `aetheria-by` profile.
