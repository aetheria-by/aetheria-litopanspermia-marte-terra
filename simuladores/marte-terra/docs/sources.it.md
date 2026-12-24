> Traduzione italiana di [sources.md](sources.md). L'originale portoghese è autorevole.

**Lingue:**

| 🇧🇷<br>**[Português](sources.md)** | 🇮🇹<br>**[Italiano](sources.it.md)** | 🇷🇺<br>**[Русский](sources.ru.md)** | <a href="sources.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](sources.en.md)** | 🇪🇸<br>**[Català](sources.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Fonti scientifiche e scelte di interpretazione

Il registro completo in `data/evidence_registry.json` collega ogni parametro candidato a identificatori di fonte, unità, tipo di evidenza e avvertenze. I valori qui sotto sono casi pubblicati, non parametri generali per qualsiasi traiettoria Marte→Terra.

## Eiezione

- [Kurosawa, Okamoto e Genda (2018), *Hydrocode modeling of the spallation process during hypervelocity impacts*](https://doi.org/10.1016/j.icarus.2017.09.015), articolo revisionato tra pari con idrocodici iSALE e SPH. Per il caso verticale modellato, materiale con velocità sopra 5 km/s e pressione di picco di 30–50 GPa corrisponde a 0,1–1% in massa del proiettile come eiezione fuggente. La fascia è condizionale; i calcoli vicini all'impatto non includono resistenza del materiale e gravità, e non stimano un tasso universale.
- [Artemieva e Ivanov (2004), *Launch of martian meteorites in oblique impacts*](https://doi.org/10.1016/j.icarus.2004.05.003), simulazioni idrodinamiche tridimensionali. Angolo, velocità, volatili, frammento e atmosfera influiscono sull'eiezione; l'articolo riporta più ejecta solido ad alta velocità in impatti di 30°–45° e risultati specifici per un piccolo cratere. Ciò non fornisce la frequenza di questi angoli.
- [Fritz, Artemieva e Greshake (2005), *Ejection of Martian meteorites*](https://doi.org/10.1111/j.1945-5100.2005.tb00409.x), inferenza per barometria mineralogica e calcolo termodinamico. La fascia di 5–55 GPa descrive pressioni compatibili con meteoriti recuperati, non una distribuzione imparziale di tutti gli impatti.
- [Melosh (1984), *Impact ejection, spallation, and the origin of meteorites*](https://doi.org/10.1016/0019-1035(84)90026-5), base meccanicistica per spallation, con limiti espliciti per estrapolare a velocità di fuga di vari km/s.

## Transito orbitale ed età di meteoriti

- [Gladman e Burns (1996), *Mars Meteorite Transfer: Simulation*](https://doi.org/10.1126/science.274.5285.161b), integrazione orbitale di più di 2.000 particelle in condizioni definite. Il riassunto riporta alcuni per cento delle particelle simulate che raggiungono la Terra, tempi tipici di vari milioni di anni e casi di meno di un anno rarissimi tra le consegne. Sono risultati del modello, non una distribuzione universale.
- [Gladman (1997), *Destination: Earth. Martian Meteorite Delivery*](https://doi.org/10.1006/icar.1997.5828), riporta circa 1 milione di anni per trasportare ejecta a orbite che incrociano la Terra e rimozione dinamica in scala dell'ordine di 10 milioni di anni. Incrociare l'orbita terrestre non significa impattare la superficie.
- [Nyquist et al. (2001), *Ages and Geologic Histories of Martian Meteorites*](https://doi.org/10.1023/A:1011993105172), revisione di misurazioni di laboratorio. Compila età di eiezione di shergottiti di circa 0,7–20 Ma, inclusi 15,0 ± 0,8 Ma per ALH84001. Esposizione cosmica e residenza terrestre non sono necessariamente il tempo puro di transito; i meteoriti recuperati formano un campione selezionato.

## Radiazione e schermatura

- [Zeitlin et al. (2013), *Measurements of Energetic Particle Radiation in Transit to Mars on the Mars Science Laboratory*](https://doi.org/10.1126/science.1235989), misurazioni RAD in crociera MSL. I 253 giorni e 0,66 ± 0,12 Sv sono riferimento della navicella e del caso di missione discusso, non dose in frammento roccioso.
- [Guo et al. (2015), *Variations of dose rate observed by MSL/RAD in transit to Mars*](https://www.aanda.org/articles/aa/full_html/2015/05/aa25680-15/aa25680-15.html), analisi del tasso di dose equivalente, modulazione solare e schermatura angolare non uniforme della MSL. La geometria della navicella non rappresenta la schermatura di un meteorite.
- [Eugster et al. (2006), *Irradiation Records, Cosmic-Ray Exposure Ages, and Transfer Times of Meteorites*](https://ui.adsabs.harvard.edu/abs/2006mess.book..829E/abstract), revisione di registri di irradiazione. L'età CRE è esposizione integrata e richiede interpretazione della storia del campione, non una misura diretta della dose di un organismo in roccia.

**Scelta del prototipo:** la tappa di dose in meteorite resta "non stimabile". Servirebbero spettro di radiazione, storia temporale, composizione e geometria rocciosa, trasporto di particelle secondarie e posizione dell'organismo. I valori RAD non sono convertiti in dose assorbita o sopravvivenza biologica.

## Ingresso atmosferico e vitalità all'arrivo

- [Foucher et al. (2010), esperimento STONE 6](https://doi.org/10.1016/j.icarus.2009.12.014), articolo revisionato tra pari. Campioni di chert di 9–10 mm sono stati recuperati con crosta di fusione di circa 0,8 mm e microfossili/strutture organiche conservati in parti non fuse. Il biofilm vivo testato non è sopravvissuto; la stima di circa 5 cm per protezione termica è specifica del modello dell'esperimento.
- [Brack et al. (2002), esperimento STONE](https://doi.org/10.1016/S0032-0633(02)00018-1), riporta recupero di rocce sedimentarie e frammenti di analogo di regolite dopo volo orbitale e rientro. Non riproduce l'intera traiettoria di un meteoroide naturale.
- [Johnston, Stern e Wheeler (2018), *Radiative Heating of Large Meteoroids During Atmospheric Entry*](https://ntrs.nasa.gov/api/citations/20190025958/downloads/20190025958.pdf), modello CFD con casi di 14–20 km/s, accoppiando radiazione e ablazione. È riferimento di meccanismo e di casi modellati, non distribuzione di velocità di meteoriti Marte→Terra.
- [Slobodkin et al. (2015), esperimento FOTON-M4](https://doi.org/10.1371/journal.pone.0132611), riporta crescita in 4 di 24 pozzetti dopo prova specifica con batterio sporulato in basalto di 1,4 cm a 7,6 km/s. La temperatura interna non è stata misurata e gli autori osservano differenze rispetto ai meteoriti naturali. Il conteggio 4/24 non è probabilità naturale di sopravvivenza.

**Separazione decisiva:** evidenza di meteorite sulla Terra sostiene arrivo fisico; una prova ristretta può sostenere sopravvivenza di quell'organismo nelle condizioni della prova. Nessuna delle fonti fornisce tasso generale di vitalità naturale dopo tutti gli stadi o insediamento ecologico. L'insediamento resta fuori dal calcolo.

## Cosa non è stato parametrizzato come probabilità

Non si sono adattate distribuzioni a intervalli pubblicati, non si sono moltiplicati numeri di studi diversi, non si sono attribuiti pesi a lacune e non si è stimata probabilità totale di panspermia. Il prototipo conserva ipotesi dell'utente come tali e lascia i risultati cumulativi non stimabili finché non ci saranno modelli, basi di dati, denominatori e validazione indipendente adeguati.
