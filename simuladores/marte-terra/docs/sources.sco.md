<!-- Portuguese is the authoritative original. This file is a Scots owersettin. -->
**Leids:**

| 🇧🇷<br>**[Português](sources.md)** | 🇮🇹<br>**[Italiano](sources.it.md)** | 🇷🇺<br>**[Русский](sources.ru.md)** | <a href="sources.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](sources.en.md)** | 🇪🇸<br>**[Català](sources.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Scientific sources an interpretative choices

The complete registry in `data/evidence_registry.json` links ilka candidate parameter tae source identifiers, units, evidence type an caveats. The values ablow are published cases, no general parameters for ony Mars→Yird trajectory.

## Ejection

- [Kurosawa, Okamoto and Genda (2018), *Hydrocode modeling of the spallation process during hypervelocity impacts*](https://doi.org/10.1016/j.icarus.2017.09.015), a peer-reviewed paper usin iSALE an SPH hydrocodes. For the modelled vertical case, material movin abuin 5 km/s an peak pressure o 30–50 GPa corresponds tae 0,1–1% o the impactor's mass as escapin ejecta. The range is conditional; calculations near the impact dinnae include material strength an gravity, an dinnae estimate a universal rate.
- [Artemieva and Ivanov (2004), *Launch of martian meteorites in oblique impacts*](https://doi.org/10.1016/j.icarus.2004.05.003), three-dimensional hydrodynamic simulations. Angle, velocity, volatiles, fragment an atmosphere affect ejection; the paper reports mair high-velocity solid ejecta in impacts at 30°–45° an specific results for a wee crater. This disnae provide the frequency o thae angles.
- [Fritz, Artemieva and Greshake (2005), *Ejection of Martian meteorites*](https://doi.org/10.1111/j.1945-5100.2005.tb00409.x), inference usin mineral barometry an thermodynamic calculation. The range o 5–55 GPa describes pressures compatible wi recovered meteorites, no an unbiased distribution o aw impacts.
- [Melosh (1984), *Impact ejection, spallation, and the origin of meteorites*](https://doi.org/10.1016/0019-1035(84)90026-5), a mechanistic basis for spallation, wi explicit limits on extrapolation tae escape velocities o several km/s.

## Orbital transit an meteorite ages

- [Gladman and Burns (1996), *Mars Meteorite Transfer: Simulation*](https://doi.org/10.1126/science.274.5285.161b), orbital integration o mair nor 2.000 particles unner defined conditions. The abstract reports a few per cent o simulated particles reachin Yird, typical times o several million years an cases o less nor ane year that were extremely rare amang deliveries. Thir are model results, no a universal distribution.
- [Gladman (1997), *Destination: Earth. Martian Meteorite Delivery*](https://doi.org/10.1006/icar.1997.5828), reports aroond 1 million years tae transport ejecta tae Yird-crossin orbits an dynamical removal on a timescale o the order o 10 million years. Crossin Yird's orbit disnae mean impactin the surface.
- [Nyquist et al. (2001), *Ages and Geologic Histories of Martian Meteorites*](https://doi.org/10.1023/A:1011993105172), review o laboratory measurements. It compiles ejection ages for shergottites o aroond 0,7–20 Ma, includin 15,0 ± 0,8 Ma for ALH84001. Cosmic-ray exposure an terrestrial residence are no necessarily pure transit time; recovered meteorites form a selected sample.

## Radiation an shieldin

- [Zeitlin et al. (2013), *Measurements of Energetic Particle Radiation in Transit to Mars on the Mars Science Laboratory*](https://doi.org/10.1126/science.1235989), RAD measurements durin MSL cruise. The 253 days an 0,66 ± 0,12 Sv are a reference for the spacecraft an mission case discussed, no a dose in a rock fragment.
- [Guo et al. (2015), *Variations of dose rate observed by MSL/RAD in transit to Mars*](https://www.aanda.org/articles/aa/full_html/2015/05/aa25680-15/aa25680-15.html), analysis o equivalent dose rate, solar modulation an MSL's non-uniform angular shieldin. The spacecraft geometry disnae represent the shieldin o a meteorite.
- [Eugster et al. (2006), *Irradiation Records, Cosmic-Ray Exposure Ages, and Transfer Times of Meteorites*](https://ui.adsabs.harvard.edu/abs/2006mess.book..829E/abstract), review o irradiation records. CRE age is integrated exposure an requires interpretation o the sample's history, no a direct measurement o the dose tae an organism in rock.

**Prototype decision:** the meteorite-dose stage is “no estimable”. A radiation spectrum, temporal history, rock composition an geometry, secondary-particle transport an the organism's position wad be needit. RAD values are no converted intae absorbed dose or biological survival.

## Atmospheric entry an viability on arrival

- [Foucher et al. (2010), STONE 6 experiment](https://doi.org/10.1016/j.icarus.2009.12.014), a peer-reviewed paper. Chert samples 9–10 mm across were recovered wi a fusion crust o aroond 0,8 mm an microfossils/organic structures preserved in unmelted pairts. The tested livin biofilm didnae survive; the estimate o aroond 5 cm for thermal protection is specific tae the experiment's model.
- [Brack et al. (2002), STONE experiment](https://doi.org/10.1016/S0032-0633(02)00018-1), reports recovery o sedimentary rocks an regolith-analogue fragments efter orbital flight an re-entry. It disnae reproduce the hale trajectory o a natural meteoroid.
- [Johnston, Stern and Wheeler (2018), *Radiative Heating of Large Meteoroids During Atmospheric Entry*](https://ntrs.nasa.gov/api/citations/20190025958/downloads/20190025958.pdf), CFD model wi cases o 14–20 km/s, couplin radiation an ablation. It is a reference for the mechanism an modelled cases, no a velocity distribution for Mars→Yird meteorites.
- [Slobodkin et al. (2015), FOTON-M4 experiment](https://doi.org/10.1371/journal.pone.0132611), reports growth in 4 o 24 wells efter a specific test wi a spore-formin bacterium in 1,4 cm basalt at 7,6 km/s. Internal temperature wis no measured an the authors note differences frae natural meteorites. The 4/24 coont is no a natural survival probability.

**Decisive distinction:** evidence o a meteorite on Yird supports physical arrival; a narrow test may support survival o that organism unner the test conditions. Nane o the sources provides a general rate o natural viability efter aw stages or ecological establishment. Establishment bides ootside the calculation.

## Whit wis no parameterised as a probability

Nae distributions were fitted tae published ranges, nummers frae different studies were no multiplied, nae weights were assigned tae gaps an nae overall probability o panspermia wis estimated. The prototype stores user assumptions as sic an leaves cumulative results no estimable until suitable models, datasets, denominators an independent validation are available.
