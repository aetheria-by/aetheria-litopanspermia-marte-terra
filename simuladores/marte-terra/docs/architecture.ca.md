> La versió portuguesa és l’original autoritatiu d’aquest document.

**Idiomes:**

| 🇧🇷<br>**[Português](architecture.md)** | 🇮🇹<br>**[Italiano](architecture.it.md)** | 🇷🇺<br>**[Русский](architecture.ru.md)** | <a href="architecture.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](architecture.en.md)** | 🇪🇸<br>**[Català](architecture.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Arquitectura científica del prototip

## Abast del model

Aquesta versió és una eina d’anàlisi i comparació d’escenaris, no un predictor integrat de panspèrmia. Estructura cinc etapes físiques: ejecció de Mart, trànsit interplanetari, exposició a la radiació, entrada atmosfèrica i viabilitat a l’arribada. Una etapa separada, l’establiment biològic, queda explícitament fora del càlcul.

La literatura ofereix xifres de models i assaigs en condicions particulars. No avala una població coherent de condicions inicials, trajectòries, dosis a la roca i resultats biològics que permeti integrar cinc etapes en una probabilitat total. Per tant, el prototip no implementa hidrocodi, propagador orbital, transport de radiació, solver de reentrada ni model ecològic. No es presenta cap equació física incompleta com si fos un simulador.

## Mòduls i estat de l’evidència

1. **Ejecció:** els hidrocodis publicats permeten escenaris específics d’impacte. Per exemple, un resultat d’impacte vertical associa ejecció per damunt de 5 km/s i pressió màxima de 30–50 GPa a un rendiment d’escapament condicionat. Els paràmetres no són una taxa universal ni una distribució d’impactes.
2. **Trànsit:** les integracions orbitals ofereixen escales temporals i casos rars condicionals. Les edats d’exposició dels meteorits recuperats ajuden a restringir les històries, però la selecció, la preexposició i la residència terrestre impedeixen tractar-les com una distribució completa dels temps de vol.
3. **Radiació:** les dosis RAD en una nau espacial no són la dosi absorbida a l’interior d’un meteorit. Sense espectre, geometria, composició i historial de la roca, la dosi en material biològic continua sent no estimable en aquesta versió.
4. **Entrada atmosfèrica:** els experiments STONE i els models CFD ajuden a estudiar l’ablació i l’escalfament en condicions especificades. Per si sols, no proporcionen una fracció general de meteorits naturals que arribaria a la superfície.
5. **Viabilitat a l’arribada:** els meteorits demostren l’arribada física; experiments específics poden registrar la viabilitat d’un organisme en condicions particulars. Les fonts recopilades no permeten estimar la probabilitat natural acumulada de viabilitat després de tota la trajectòria.

L’establiment biològic inclou l’alliberament, la supervivència a l’entorn, la reproducció i la interacció ecològica. No se n’infereix res a partir de l’arribada física o d’un assaig de reentrada.

## Registre d’evidències i escenaris

`data/evidence_registry.json` és la font de veritat per als paràmetres candidats i les citacions. Cada paràmetre registra la unitat, el valor o interval que les fonts avalen realment, el tipus d’evidència, les fonts, l’advertiment i si es pot editar al comparador. Quan no hi ha cap interval empíric adequat, el camp roman `null`; els paràmetres hipotètics apareixen com a supòsits de l’usuari. `data/interface_localizations.json` tradueix les notes d’ús i les descripcions de les fonts per a la interfície, sense alterar el registre científic original ni els títols bibliogràfics.

Un escenari requereix identificador, nom, valor finit, unitat i categoria epistemològica. Les entrades observacionals, experimentals, els resultats de models i les extrapolacions necessiten una font existent. Els supòsits de l’usuari necessiten justificació. Els intervals exigeixen límits explícits, han d’incloure el valor seleccionat i n’han de declarar la interpretació. Les conversions d’unitats no són implícites.

La comparació mostra les diferències entre entrades, procedència i paràmetres absents. No omple mancances, no calcula cap puntuació, no multiplica probabilitats per etapa i no pressuposa independència.

## Sensibilitat

`one_at_a_time_endpoint_sensitivity` és una utilitat genèrica per a futurs adaptadors, no un model de Mart→Terra. Només s’executa quan rep una funció anomenada explícitament i versionada, equació/algoritme, unitat de sortida, fonts, supòsits, valors de referència i intervals citats o marcats com a supòsits.

El mètode varia un paràmetre cada vegada entre els seus extrems i manté els altres en el valor de referència. Ordena les amplituds de sortida condicionals a l’escenari. No és una descomposició de la variància, no inclou interaccions i no garanteix que els extrems de la resposta es trobin als extrems d’entrada. Actualment no hi ha cap adaptador físic registrat, de manera que aquesta versió no identifica cap incertesa dominant. La prova només utilitza una funció lineal sintètica per comprovar la implementació, no com a dada o resultat científic.

## Interfície

La interfície a `web/` presenta la cadena física, els intervals i les fonts de cada paràmetre, les limitacions i els escenaris editables al navegador. Els valors no s’emplenen per defecte. Es mostren paràmetres de referència que no es poden traslladar a una roca, com ara la dosi o el blindatge de la MSL, però no són editables. Les variables sense interval adequat només es poden registrar com a supòsits justificats. Les notes dels paràmetres i els resums/advertiments de les fonts es tradueixen als quatre idiomes de la interfície; els títols i les metadades bibliogràfiques mantenen l’original.

La interfície és adaptable i ofereix portuguès, rus, anglès d’Escòcia i català. Els escenaris es desen a `localStorage` del navegador. El projecte no utilitza la xarxa per desar entrades ni s’integra amb Universo Fatorial.

## Salvaguardes per a una futura integració quantitativa

Abans d’afegir qualsevol adaptador físic, cal exigir equacions i versió reproduïbles, rang de validesa, fonts de cada paràmetre, condicions de contorn, denominadors i validació independent. Cal separar l’observació dels resultats del model i de les extrapolacions. No s’han de crear distribucions probabilístiques a partir d’intervals que no les defineixen.

L’arribada física, la viabilitat biològica a l’arribada i l’establiment han de continuar sent resultats diferents. No publiqueu ni integreu el prototip abans que Pedro revisi la interfície i l’abast científic.