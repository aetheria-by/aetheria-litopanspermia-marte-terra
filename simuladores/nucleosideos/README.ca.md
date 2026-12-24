> La versió portuguesa és l’original autoritatiu d’aquest document.

**Idiomes:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria | Coll d’ampolla dels nucleòsids: anàlisi de la cadena

Prototip independent en Python per organitzar evidències, comparar supòsits explícits i auditar què es pot estimar o no en la cadena que va dels precursors simples a l’oligòmer, passant pel coll d’ampolla dels nucleòsids. Aquesta carpeta no forma part de l’Universo Fatorial i no modifica altres projectes.

És la versió en Python del simulador de la cadena del coll d’ampolla dels nucleòsids (abans només existia com a pàgina web en JavaScript). Segueix la mateixa estructura del prototip Mart–Terra de Catalina (`aetheria-mars-earth-sim-review`): `pyproject.toml`, paquet `src/`, `tests/`, `data/evidence_registry.json`, `docs/` i interfície a `web/`. El prototip de Catalina ja era en Python; aquest n’és el paral·lel, sobre un altre tema, amb el mateix rigor.

## Decisió científica

La literatura avala alguns resultats quantitatius condicionals —la síntesi de Powner 2009 i l’oligomerització de Caimi 2025, cadascuna en les seves condicions. No proporciona una transferència entre totes dues: cap estudi porta un producte brut de síntesi de nucleòtids, sense aïllament, fins a una etapa de polimerització. Per això, aquest lliurament implementa una **eina d’anàlisi de la cadena**, no pas un simulador físic quantitatiu integral ni un predictor de l’origen de la vida.

Les set etapes es mantenen separades: síntesi (Powner), purines, purificació/concentració, canvi d’entorn, transferència sense aïllament (el coll d’ampolla, enllaç 5), oligomerització (Caimi) i enllaç. Només es retorna un rendiment numèric quan totes les condicions coincideixen amb un protocol realment executat —la porta exacta de Caimi 2025: monòmer comercial, pH 10–11, 50 mM, 10 cicles, aigua desionitzada + KOH. Amb 1 cicle, només es mostren els rendiments d’una única assecatge. Fora de la porta, la resposta és «no es pot afirmar cap rendiment», distingint entre bloquejadors (incompatibilitat demostrada) i escenaris mai provats. No hi ha cap probabilitat global de la cadena ni que sorgeixi vida, ni valors predeterminats ocults ni interpolació entre règims.

## Execució local

Requereix Python 3.10 o superior, sense dependències externes.

```bash
PYTHONPATH=src python3 -m aetheria_nucleoside audit
PYTHONPATH=src python3 -m aetheria_nucleoside evaluate
PYTHONPATH=src python3 -m aetheria_nucleoside evaluate --origin powner_crude --ph 7.7 --concentration 8 --cycles 10 --medium phoenix_salts
PYTHONPATH=src python3 -m aetheria_nucleoside chain
PYTHONPATH=src python3 -m aetheria_nucleoside compare examples/caimi-exact.json examples/powner-crude-phoenix.json
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --directory .
```

Amb el servidor local obert, visiteu `http://localhost:8765/web/`. La interfície és estàtica i reprodueix la mateixa porta exacta en JavaScript; no s’envia cap dada a un servidor remot.

## Estructura

- `data/evidence_registry.json`: enllaços, paràmetres candidats, fonts, classificació de l’evidència i estat d’estimabilitat.
- `src/aetheria_nucleoside/`: `domain.py` (validació de procedència i comparació d’escenaris), `chain.py` (les regles de la cadena de set enllaços i de la porta exacta de Caimi), `sensitivity.py` (utilitat genèrica de sensibilitat, que no representa un model de la cadena), `cli.py`.
- `web/`: interfície local d’avaluació, sense gamificació ni resultats numèrics generats per defecte.
- `docs/architecture.md`: mòduls, contracte de dades i decisions científiques.
- `docs/sources.md`: fonts primàries i límits del que avalen.
- `tests/`: proves de les salvaguardes i de la lògica de la porta exacta; no validen la química.
- `examples/`: dos escenaris JSON — Caimi exacte i producte brut de Powner a pH de Phoenix.

## Regles d’interpretació

Les observacions, els experiments, els resultats dels models i les extrapolacions són categories diferents. Un interval no s’ha de tractar com una distribució de probabilitat, llevat que la font o el model ho justifiqui explícitament. Cada adaptació quantitativa futura ha de registrar l’algoritme, la versió, les unitats, les fonts, el rang de validesa, els supòsits i la sensibilitat. No s’ha d’inferir l’establiment biològic a partir de l’arribada física ni l’origen de la vida a partir d’un sol enllaç.

Aquest és un prototip per a revisió científica, no una versió publicada, un predictor de l’origen de la vida ni una afirmació que s’hagi demostrat la cadena. No el publiqueu ni en feu un commit abans de la revisió explícita de l’abast científic i de la interfície.

## Allò que continua sense verificar

- La SI de Caimi 2025 no s’ha llegit íntegrament (les figs. S16–S42 consten tal com les descriu el text principal).
- La dosi d’UV de Powner 2009 continua sense verificar (sense potència del llum, distància, irradiància ni actinometria).
- «No s’ha trobat cap estudi» per a l’enllaç 5 és un resultat de cerca registrat, no una prova d’inexistència.
- Els valors de Powner/Caimi no s’han tornat a verificar contra els PDF primaris en aquesta construcció; aquí la verificació és de coherència interna entre el codi, el registre d’evidències i els informes d’auditoria a `~/workspace/research_notes/`.