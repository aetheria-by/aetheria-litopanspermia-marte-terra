> La versió portuguesa és l’original autoritatiu d’aquest document.

**Idiomes:**

| 🇧🇷<br>**[Português](architecture.md)** | 🇮🇹<br>**[Italiano](architecture.it.md)** | 🇷🇺<br>**[Русский](architecture.ru.md)** | <a href="architecture.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](architecture.en.md)** | 🇪🇸<br>**[Català](architecture.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Arquitectura científica del prototip

## Abast del model

Aquesta versió és una eina d’anàlisi i comparació de la cadena, no un predictor integrat de l’origen de la vida. Estructura set enllaços: síntesi de nucleòtids activats (Powner 2009), subministrament de purines, purificació/concentració fins a 50 mM, canvi d’entorn (pH 6,5–7 a pH 10–11, aigua sense sals), transferència de síntesi → polimerització sense aïllament (el coll d’ampolla, enllaç 5), oligomerització mitjançant cicles humit-sec (Caimi 2025) i enllaç/oligòmers més llargs (Serrão 2024, Simonis 2026).

La literatura ofereix xifres de protocols en condicions particulars. No avala una població coherent de condicions que permeti integrar els set enllaços en una probabilitat total. Per tant, el prototip no implementa cap model cinètic, propagador d’entorns ni model ecològic. No es presenta cap equació incompleta com a simulador ni s’interpola cap rendiment entre règims.

## Mòduls i estat de l’evidència

1. **Enllaç 1 — Síntesi (Powner):** parcial. Powner produeix 2′,3′-cCMP/cUMP, 1: 32% (proc. A), 46% (proc. B); 33: ~42% després d’UV. Etapes aquoses a pH 7,0 i 6,5 en tampó fosfat 1 M; fosforilació en urea/formamida a 100 °C; UV 254 nm, 82 h, substrat 20 mM. Només pirimidines.
2. **Enllaç 2 — Purines:** no estimable. Powner no produeix A ni G; els millors rendiments de Caimi depenen de G (~70%, 10-mers) i la mescla AUGC necessita les quatre bases.
3. **Enllaç 3 — Purificació/concentració:** no estimable. La ruta tal com s’ha executat no proporciona 50 mM d’1/33 (entrada UV 20 mM, 33 a ~42%, ~8 mM). No s’ha provat mai concentrar fins a 50 mM.
4. **Enllaç 4 — Canvi d’entorn:** no estimable. S’ha demostrat la incompatibilitat en un únic recipient (pH 6,5–7 enfront de 10–11). No s’exclou la transició seqüencial: no s’ha provat.
5. **Enllaç 5 — Transferència sense aïllament (coll d’ampolla):** no estimable. No s’ha trobat cap estudi que porti un producte brut de síntesi, sense aïllament, fins a una etapa de polimerització. Els ponts B1–B4 (Aitken 2023, Zhang 2025, Song 2021, Liu 2020) activen monòmers/oligos subministrats, no sintetitzats en l’estudi, cadascun en el seu propi règim.
6. **Enllaç 6 — Oligomerització (Caimi):** quantitatiu només dins la porta exacta. Monòmer comercial BioLog, 50 mM, aigua sense sals només amb KOH, pH 10–11, 23 °C, fins a 10 cicles humit-sec × 24 h. Assecatge únic: G 65% (pH 10), C 28% (pH 11), A 17% (pH 10), U 19% (pH 12). Cicles: G ~70%, A màx. 33% (n=7, pH 10), C 32% / U 25% (n=5, pH 11), AUGC 36% (pH 11); fins a 10-mers (G). Fora de la porta, no es pot afirmar cap rendiment.
7. **Enllaç 7 — Enllaç:** parcial. Serrão 2024 enllaça oligos >P preformats (màx. 38%, pH 9–11, 5–25 °C, 7 dies); l’enllaç dirigit per motlle es proposa, no s’ha demostrat. Simonis 2026 correspon a un altre règim (pH 2–3, 10–98 °C, N₂, 20–30 cicles), i les seves «~120 unitats» són una escala d’agregat/correlació (420 Å / 3,4 Å assumits), no una cadena covalent.

La cadena no s’ha completat mai: fins i tot en l’escenari exacte de Caimi, l’enllaç 5 continua sense provar-se i els enllaços 2–4 continuen sense provar-se com a seqüència. L’enllaç 6, mesurat aïlladament, és un resultat sobre el protocol de Caimi, no una prova de la cadena.

## La porta exacta (`chain.py: evaluate_scenario`)

Només es retorna un rendiment numèric quan totes les condicions coincideixen amb un protocol realment executat:

- origen = `commercial` (sals BioLog, com a Caimi);
- pH entre 10 i 11, inclosos (l’òptim mesurat; la porta anterior de 9,5–11,5 s’ha estretit en aquesta versió perquè 9,5 i 11,5 no es van executar);
- concentració = 50 mM;
- medi = aigua desionitzada + KOH;
- cicles = 10 → rendiments de fins a 10 cicles;
- cicles = 1 → només els rendiments d’un únic assecatge, cada base al seu pH, sense cap referència als valors de 10 cicles.

La resta retorna «No es pot afirmar cap rendiment», distingint entre bloquejadors i casos mai provats:

- **Bloquejadors:** origen Powner (brut o purificat); pH ≤ 6,5 (oligomerització negligible a pH 6); medi de fosfat 1 M, urea/formamida o sals tipus Phoenix amb perclorat.
- **Mai provats:** pH intermedi (incloent-hi el 7,7 de Phoenix, única mesura directa a Mart), pH > 11, concentració diferent de 50 mM (8 mM és la sortida estimada de Powner; 10 mM és el règim de Simonis; 20 mM és l’entrada de l’etapa UV de Powner), cicles 0, 2–9 o 20–30.

## Registre d’evidències i escenaris

`data/evidence_registry.json` és la font de veritat per als paràmetres candidats i les citacions. Cada paràmetre registra la unitat, el valor o interval que les fonts avalen realment, el tipus d’evidència, les fonts, l’advertiment i si es pot editar al comparador. Quan no hi ha cap interval empíric adequat, el camp roman `null`; els paràmetres hipotètics apareixen com a supòsits de l’usuari.

Un escenari requereix identificador, nom, valor finit, unitat i categoria epistemològica. Les entrades observacionals, experimentals, els resultats de models i les extrapolacions necessiten una font existent. Els supòsits de l’usuari necessiten justificació. Les conversions d’unitats no són implícites. La comparació mostra les diferències entre entrades, procedència i paràmetres absents. No omple mancances, no calcula cap puntuació, no multiplica probabilitats per enllaç i no pressuposa independència.

## Sensibilitat

`one_at_a_time_endpoint_sensitivity` és una utilitat genèrica per a futurs adaptadors, no un model de la cadena. Només s’executa quan rep una funció anomenada explícitament i versionada, equació/algoritme, unitat de sortida, fonts, supòsits, valors de referència i intervals citats o marcats com a supòsits. Varia un paràmetre cada vegada entre els seus extrems i manté els altres en el valor de referència. No és una descomposició de la variància, no inclou interaccions i no garanteix que els extrems de la resposta es trobin als extrems d’entrada. Actualment no hi ha cap adaptador de la cadena registrat, de manera que aquesta versió no identifica cap incertesa dominant. La prova només utilitza una funció lineal sintètica per comprovar la implementació, no com a dada científica.

## Interfície

La interfície a `web/` presenta la cadena, els intervals i les fonts de cada paràmetre, les limitacions i un avaluador interactiu que reprodueix la mateixa porta exacta que Python. Els valors de rendiment no s’emplenen per defecte: fora de la porta, la resposta sempre és «no es pot afirmar cap rendiment». La interfície és adaptable, en portuguès i sense gamificació. No s’envia cap dada a un servidor remot.

## Desviacions marcianes (resum de l’informe d’auditoria)

Cap protocol d’aquesta línia no s’ha provat mai en cap de les condicions marcianes citades. Desviacions demostrades respecte dels valors mesurats (M1–M7 a l’informe `martian-conditions-protocols-20261205`): pH 10–11 de Caimi enfront del lixiviat Phoenix a pH 7,7 ± 0,3 (2,3–3,3 unitats); 10 cicles (Caimi) i 20–30 cicles (Simonis) enfront d’un únic episodi d’assecatge documentat a Sutton Island; aigua sense sals enfront d’uns ~10 mM de sals al lixiviat Phoenix (perclorat 2,7 mM, Mg²⁺ 2,9 mM); 23 °C enfront del màxim mesurat de temperatura de l’aire a Gale, 15,9 °C; tampó fosfat 1 M de Powner sense anàleg marcià; B1/B2 amb 30 mM Mg²⁺ enfront de 2,9 mM mesurats; pH 2–3 de Simonis enfront de pH 7,7. La resta no s’ha provat, incloent-hi les aproximacions més properes (B1/B2 a pH 8, a ~0,3 unitats de 7,7; Powner a pH 6,5–7,0, a ~1 unitat).

## Salvaguardes per a una futura integració quantitativa

Abans d’afegir qualsevol adaptador, cal exigir equacions i versió reproduïbles, rang de validesa, fonts de cada paràmetre, condicions de contorn, denominadors i validació independent. Cal separar l’observació dels resultats del model i de les extrapolacions. No s’han de crear distribucions probabilístiques a partir d’intervals que no les defineixen. La síntesi, la transferència, la polimerització i l’enllaç han de continuar sent resultats diferents. No publiqueu ni integreu el prototip abans que Pedro revisi la interfície i l’abast científic.