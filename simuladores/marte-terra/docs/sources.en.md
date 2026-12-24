<!-- Portuguese is the authoritative original. This file is an English translation. -->
**Languages:**

| 🇧🇷<br>**[Português](sources.md)** | 🇮🇹<br>**[Italiano](sources.it.md)** | 🇷🇺<br>**[Русский](sources.ru.md)** | <a href="sources.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](sources.en.md)** | 🇪🇸<br>**[Català](sources.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Scientific sources and interpretative choices

The complete registry in `data/evidence_registry.json` links each candidate parameter to source identifiers, units, evidence type and caveats. The values below are published cases, not general parameters for any Mars→Earth trajectory.

## Ejection

- [Kurosawa, Okamoto and Genda (2018), *Hydrocode modeling of the spallation process during hypervelocity impacts*](https://doi.org/10.1016/j.icarus.2017.09.015), a peer-reviewed paper using iSALE and SPH hydrocodes. For the modelled vertical case, material moving above 5 km/s and peak pressure of 30–50 GPa corresponds to 0,1–1% of the impactor's mass as escaping ejecta. The range is conditional; calculations near the impact do not include material strength and gravity, and do not estimate a universal rate.
- [Artemieva and Ivanov (2004), *Launch of martian meteorites in oblique impacts*](https://doi.org/10.1016/j.icarus.2004.05.003), three-dimensional hydrodynamic simulations. Angle, velocity, volatiles, fragment and atmosphere affect ejection; the paper reports more high-velocity solid ejecta in impacts at 30°–45° and specific results for a small crater. This does not provide the frequency of those angles.
- [Fritz, Artemieva and Greshake (2005), *Ejection of Martian meteorites*](https://doi.org/10.1111/j.1945-5100.2005.tb00409.x), inference using mineral barometry and thermodynamic calculation. The range of 5–55 GPa describes pressures compatible with recovered meteorites, not an unbiased distribution of all impacts.
- [Melosh (1984), *Impact ejection, spallation, and the origin of meteorites*](https://doi.org/10.1016/0019-1035(84)90026-5), a mechanistic basis for spallation, with explicit limits on extrapolation to escape velocities of several km/s.

## Orbital transit and meteorite ages

- [Gladman and Burns (1996), *Mars Meteorite Transfer: Simulation*](https://doi.org/10.1126/science.274.5285.161b), orbital integration of more than 2.000 particles under defined conditions. The abstract reports a few per cent of simulated particles reaching Earth, typical times of several million years and cases of less than one year that were extremely rare among deliveries. These are model results, not a universal distribution.
- [Gladman (1997), *Destination: Earth. Martian Meteorite Delivery*](https://doi.org/10.1006/icar.1997.5828), reports around 1 million years to transport ejecta to Earth-crossing orbits and dynamical removal on a timescale of the order of 10 million years. Crossing Earth's orbit does not mean impacting the surface.
- [Nyquist et al. (2001), *Ages and Geologic Histories of Martian Meteorites*](https://doi.org/10.1023/A:1011993105172), review of laboratory measurements. It compiles ejection ages for shergottites of around 0,7–20 Ma, including 15,0 ± 0,8 Ma for ALH84001. Cosmic-ray exposure and terrestrial residence are not necessarily pure transit time; recovered meteorites form a selected sample.

## Radiation and shielding

- [Zeitlin et al. (2013), *Measurements of Energetic Particle Radiation in Transit to Mars on the Mars Science Laboratory*](https://doi.org/10.1126/science.1235989), RAD measurements during MSL cruise. The 253 days and 0,66 ± 0,12 Sv are a reference for the spacecraft and mission case discussed, not a dose in a rock fragment.
- [Guo et al. (2015), *Variations of dose rate observed by MSL/RAD in transit to Mars*](https://www.aanda.org/articles/aa/full_html/2015/05/aa25680-15/aa25680-15.html), analysis of equivalent dose rate, solar modulation and MSL's non-uniform angular shielding. The spacecraft geometry does not represent the shielding of a meteorite.
- [Eugster et al. (2006), *Irradiation Records, Cosmic-Ray Exposure Ages, and Transfer Times of Meteorites*](https://ui.adsabs.harvard.edu/abs/2006mess.book..829E/abstract), review of irradiation records. CRE age is integrated exposure and requires interpretation of the sample's history, not a direct measurement of the dose to an organism in rock.

**Prototype decision:** the meteorite-dose stage is “not estimable”. A radiation spectrum, temporal history, rock composition and geometry, secondary-particle transport and the organism's position would be needed. RAD values are not converted into absorbed dose or biological survival.

## Atmospheric entry and viability on arrival

- [Foucher et al. (2010), STONE 6 experiment](https://doi.org/10.1016/j.icarus.2009.12.014), a peer-reviewed paper. Chert samples 9–10 mm across were recovered with a fusion crust of around 0,8 mm and microfossils/organic structures preserved in unmelted parts. The tested living biofilm did not survive; the estimate of around 5 cm for thermal protection is specific to the experiment's model.
- [Brack et al. (2002), STONE experiment](https://doi.org/10.1016/S0032-0633(02)00018-1), reports recovery of sedimentary rocks and regolith-analogue fragments after orbital flight and re-entry. It does not reproduce the entire trajectory of a natural meteoroid.
- [Johnston, Stern and Wheeler (2018), *Radiative Heating of Large Meteoroids During Atmospheric Entry*](https://ntrs.nasa.gov/api/citations/20190025958/downloads/20190025958.pdf), CFD model with cases of 14–20 km/s, coupling radiation and ablation. It is a reference for the mechanism and modelled cases, not a velocity distribution for Mars→Earth meteorites.
- [Slobodkin et al. (2015), FOTON-M4 experiment](https://doi.org/10.1371/journal.pone.0132611), reports growth in 4 of 24 wells after a specific test with a spore-forming bacterium in 1,4 cm basalt at 7,6 km/s. Internal temperature was not measured and the authors note differences from natural meteorites. The 4/24 count is not a natural survival probability.

**Decisive distinction:** evidence of a meteorite on Earth supports physical arrival; a narrow test may support survival of that organism under the test conditions. None of the sources provides a general rate of natural viability after all stages or ecological establishment. Establishment remains outside the calculation.

## What was not parameterised as a probability

No distributions were fitted to published ranges, numbers from different studies were not multiplied, no weights were assigned to gaps and no overall probability of panspermia was estimated. The prototype stores user assumptions as such and leaves cumulative results not estimable until suitable models, datasets, denominators and independent validation are available.
