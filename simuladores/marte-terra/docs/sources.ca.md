> La versió portuguesa és l’original autoritatiu d’aquest document.

**Idiomes:**

| 🇧🇷<br>**[Português](sources.md)** | 🇮🇹<br>**[Italiano](sources.it.md)** | 🇷🇺<br>**[Русский](sources.ru.md)** | <a href="sources.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](sources.en.md)** | 🇪🇸<br>**[Català](sources.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Fonts científiques i decisions d’interpretació

El registre complet a `data/evidence_registry.json` vincula cada paràmetre candidat amb identificadors de font, unitats, tipus d’evidència i advertiments. Els valors següents són casos publicats, no paràmetres generals per a qualsevol trajectòria Mart→Terra.

## Ejecció

- [Kurosawa, Okamoto e Genda (2018), *Hydrocode modeling of the spallation process during hypervelocity impacts*](https://doi.org/10.1016/j.icarus.2017.09.015), article revisat per parells amb hidrocodis iSALE i SPH. Per al cas vertical modelat, el material amb velocitat superior a 5 km/s i pressió màxima de 30–50 GPa correspon a un 0,1–1% de la massa del projectil com a ejecció d’escapament. L’interval és condicional; els càlculs propers a l’impacte no inclouen la resistència del material ni la gravetat i no estimen una taxa universal.
- [Artemieva e Ivanov (2004), *Launch of martian meteorites in oblique impacts*](https://doi.org/10.1016/j.icarus.2004.05.003), simulacions hidrodinàmiques tridimensionals. L’angle, la velocitat, els volàtils, el fragment i l’atmosfera afecten l’ejecció; l’article informa de més ejecta sòlida d’alta velocitat en impactes de 30°–45° i de resultats específics per a un cràter petit. Això no proporciona la freqüència d’aquests angles.
- [Fritz, Artemieva e Greshake (2005), *Ejection of Martian meteorites*](https://doi.org/10.1111/j.1945-5100.2005.tb00409.x), inferència mitjançant barometria mineralògica i càlcul termodinàmic. L’interval de 5–55 GPa descriu pressions compatibles amb meteorits recuperats, no una distribució imparcial de tots els impactes.
- [Melosh (1984), *Impact ejection, spallation, and the origin of meteorites*](https://doi.org/10.1016/0019-1035(84)90026-5), base mecanística per a l’spallation, amb límits explícits per extrapolar a velocitats d’escapament de diversos km/s.

## Trànsit orbital i edats dels meteorits

- [Gladman e Burns (1996), *Mars Meteorite Transfer: Simulation*](https://doi.org/10.1126/science.274.5285.161b), integració orbital de més de 2.000 partícules sota condicions definides. El resum informa que alguns per cent de les partícules simulades arriben a la Terra, temps típics de diversos milions d’anys i casos de menys d’un any, molt rars entre els lliuraments. Són resultats del model, no una distribució universal.
- [Gladman (1997), *Destination: Earth. Martian Meteorite Delivery*](https://doi.org/10.1006/icar.1997.5828), informa d’aproximadament 1 milió d’anys per transportar ejecta a òrbites que creuen la Terra i d’eliminació dinàmica en una escala de l’ordre de 10 milions d’anys. Creuar l’òrbita terrestre no significa impactar la superfície.
- [Nyquist et al. (2001), *Ages and Geologic Histories of Martian Meteorites*](https://doi.org/10.1023/A:1011993105172), revisió de mesures de laboratori. Recopila edats d’ejecció de shergottites d’aproximadament 0,7–20 Ma, incloent-hi 15,0 ± 0,8 Ma per a ALH84001. L’exposició còsmica i la residència terrestre no són necessàriament el temps pur de trànsit; els meteorits recuperats constitueixen una mostra seleccionada.

## Radiació i blindatge

- [Zeitlin et al. (2013), *Measurements of Energetic Particle Radiation in Transit to Mars on the Mars Science Laboratory*](https://doi.org/10.1126/science.1235989), mesures RAD durant el creuer de la MSL. Els 253 dies i 0,66 ± 0,12 Sv són una referència de la nau i del cas de missió estudiat, no la dosi en un fragment rocós.
- [Guo et al. (2015), *Variations of dose rate observed by MSL/RAD in transit to Mars*](https://www.aanda.org/articles/aa/full_html/2015/05/aa25680-15/aa25680-15.html), anàlisi de la taxa de dosi equivalent, la modulació solar i el blindatge angular no uniforme de la MSL. La geometria de la nau no representa el blindatge d’un meteorit.
- [Eugster et al. (2006), *Irradiation Records, Cosmic-Ray Exposure Ages, and Transfer Times of Meteorites*](https://ui.adsabs.harvard.edu/abs/2006mess.book..829E/abstract), revisió dels registres d’irradiació. L’edat CRE és una exposició integrada i requereix interpretar la història de la mostra; no és una mesura directa de la dosi d’un organisme dins d’una roca.

**Decisió del prototip:** l’etapa de dosi en meteorit és «no estimable». Caldrien l’espectre de radiació, l’historial temporal, la composició i la geometria de la roca, el transport de partícules secundàries i la posició de l’organisme. Els valors RAD no es converteixen en dosi absorbida ni en supervivència biològica.

## Entrada atmosfèrica i viabilitat a l’arribada

- [Foucher et al. (2010), experiment STONE 6](https://doi.org/10.1016/j.icarus.2009.12.014), article revisat per parells. Es van recuperar mostres de sílex de 9–10 mm amb una crosta de fusió d’uns 0,8 mm i microfòssils/estructures orgàniques preservats a les parts no foses. El biofilm viu provat no va sobreviure; l’estimació d’uns 5 cm per a la protecció tèrmica és específica del model experimental.
- [Brack et al. (2002), experiment STONE](https://doi.org/10.1016/S0032-0633(02)00018-1), informa de la recuperació de roques sedimentàries i fragments d’anàleg de regolita després d’un vol orbital i la reentrada. No reprodueix tota la trajectòria d’un meteoroide natural.
- [Johnston, Stern e Wheeler (2018), *Radiative Heating of Large Meteoroids During Atmospheric Entry*](https://ntrs.nasa.gov/api/citations/20190025958/downloads/20190025958.pdf), model CFD amb casos de 14–20 km/s, amb acoblament de radiació i ablació. És una referència de mecanisme i de casos modelats, no una distribució de velocitats de meteorits Mart→Terra.
- [Slobodkin et al. (2015), experiment FOTON-M4](https://doi.org/10.1371/journal.pone.0132611), informa de creixement en 4 de 24 pous després d’un assaig específic amb bacteris esporulats en basalt d’1,4 cm a 7,6 km/s. No es va mesurar la temperatura interna i els autors observen diferències respecte dels meteorits naturals. El recompte 4/24 no és una probabilitat de supervivència natural.

**Distinció decisiva:** l’evidència d’un meteorit a la Terra avala l’arribada física; un assaig restringit pot avalar la supervivència d’aquell organisme en les condicions de l’assaig. Cap font proporciona una taxa general de viabilitat natural després de totes les etapes ni d’establiment ecològic. L’establiment queda fora del càlcul.

## Allò que no s’ha parametrizat com a probabilitat

No s’han ajustat distribucions als intervals publicats, no s’han multiplicat xifres d’estudis diferents, no s’han assignat pesos a les mancances ni s’ha estimat la probabilitat total de panspèrmia. El prototip conserva com a tals els supòsits de l’usuari i deixa els resultats acumulats com a no estimables fins que hi hagi models, bases de dades, denominadors i validació independent adequats.