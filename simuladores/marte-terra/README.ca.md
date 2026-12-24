> La versió portuguesa és l’original autoritatiu d’aquest document.

**Idiomes:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria | Mart–Terra: anàlisi d’escenaris

Prototip independent per organitzar evidències, comparar supòsits explícits i auditar què es pot estimar o no en el transport de material entre Mart i la Terra. Aquesta carpeta no forma part de l’Universo Fatorial i no modifica altres projectes.

## Decisió científica

La literatura avala alguns resultats quantitatius condicionals, com ara escenaris d’ejecció per hidrocodi, integracions orbitals i assaigs de reentrada. No proporciona dades coherents per integrar les etapes ni estimar-ne distribucions representatives. Per això, aquest lliurament implementa una **eina d’anàlisi d’escenaris**, no pas un simulador físic quantitatiu integral.

Les etapes es mantenen separades: ejecció, trànsit interplanetari, exposició a la radiació, entrada atmosfèrica i viabilitat a l’arribada. L’establiment biològic és diferent i queda fora del càlcul. No hi ha cap probabilitat global de panspèrmia ni valors predeterminats ocults. Una etapa només podrà rebre un càlcul quantitatiu en el futur quan hi hagi un model implementat, paràmetres traçables i límits documentats. La manca de dades o d’una funció validada es mostra com a «no estimable», no com a zero o valor suposat.

El comparador permet registrar escenaris amb valor, unitat, tipus d’evidència i font, o, si es tracta d’un supòsit de l’usuari, una justificació explícita. L’anàlisi de sensibilitat és només una utilitat condicional per a un model futur: varia els extrems d’un en un i no està acoblada a equacions físiques de Mart→Terra. No estima dominància global ni inclou interaccions.

## Execució local

Requereix Python 3.10 o superior, sense dependències externes.

```bash
PYTHONPATH=src python3 -m aetheria_mars_earth audit
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --directory .
```

Amb el servidor local obert, visiteu `http://localhost:8765/web/`. La interfície és estàtica i els escenaris es desen a l’emmagatzematge local del navegador. No s’envia cap dada a un servidor remot.

## Estructura

- `data/evidence_registry.json`: etapes, paràmetres candidats, fonts, classificació de l’evidència i estat d’estimabilitat.
- `data/interface_localizations.json`: traduccions de les notes d’ús i dels resums/advertiments mostrats per a les fonts; els títols bibliogràfics es mantenen en l’idioma original.
- `src/aetheria_mars_earth/`: validació de procedència, comparació d’escenaris i utilitat genèrica de sensibilitat, que no representa un model físic.
- `web/`: interfície de revisió i comparació, sense gamificació ni resultats numèrics generats per defecte.
- `docs/architecture.md`: mòduls, contracte de dades i decisions científiques.
- `docs/sources.md`: fonts primàries/revisions i límits del que avalen.
- `tests/`: proves de salvaguardes i de la lògica de comparació/sensibilitat; no validen la física planetària.

## Regles d’interpretació

Les observacions, els experiments, els resultats dels models i les extrapolacions són categories diferents. Un interval no s’ha de tractar com una distribució de probabilitat, llevat que la font o el model ho justifiqui explícitament. Cada adaptació quantitativa futura ha de registrar l’algoritme, la versió, les unitats, les fonts, el rang de validesa, els supòsits i la sensibilitat. No s’ha d’inferir l’establiment biològic a partir de l’arribada física.

Aquest és un prototip per a revisió científica, no una versió publicada, un predictor de panspèrmia ni una afirmació que s’hagi transportat vida entre planetes. No el publiqueu ni en feu un commit abans de la revisió explícita de l’abast científic i de la interfície.