**Idiomas:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria | Gargalo dos Nucleosídeos: análise da cadeia

Protótipo independente em Python para organizar evidências, comparar
pressupostos explícitos e auditar o que pode ou não ser estimado na cadeia
que vai de precursores simples ao oligómero, pelo gargalo dos
nucleosídeos. Esta pasta não pertence ao Universo Fatorial e não altera
outros projetos.

É a versão em Python do simulador da cadeia do gargalo dos
nucleosídeos (antes só existia como página web em JavaScript). Segue a
mesma estrutura do protótipo Marte–Terra da Catalina
(`aetheria-mars-earth-sim-review`): `pyproject.toml`, pacote `src/`,
`tests/`, `data/evidence_registry.json`, `docs/` e interface em `web/`.
O protótipo da Catalina já era Python; este é o seu paralelo, sobre outro
tema, com o mesmo rigor.

## Decisão científica

A literatura apoia alguns resultados quantitativos condicionais — a
síntese de Powner 2009 e a oligomerização de Caimi 2025, cada uma nas suas
condições. Ela não fornece uma transferência entre as duas: nenhum estudo
leva um produto bruto de síntese de nucleotídeos, sem isolamento, a um
passo de polimerização. Por isso, esta entrega implementa uma **ferramenta
de análise da cadeia**, e não um simulador físico quantitativo ponta a
ponta, nem um preditor de origem da vida.

As sete etapas são mantidas separadas: síntese (Powner), purinas,
purificação/concentração, mudança de ambiente, transferência sem
isolamento (o gargalo, elo 5), oligomerização (Caimi) e ligação. Um
rendimento numérico só é devolvido quando todas as condições coincidem
com um protocolo realmente executado — a porta exata de Caimi 2025:
monómero comercial, pH 10–11, 50 mM, 10 ciclos, água desionizada + KOH.
Com 1 ciclo, só aparecem os rendimentos de secagem única. Fora da porta,
a resposta é "nenhum rendimento pode ser afirmado", distinguindo
bloqueadores (incompatibilidade demonstrada) de cenários nunca testados.
Não há probabilidade global da cadeia, nem da vida surgir, nem valores
padrão ocultos, nem interpolação entre regimes.

## Executar localmente

Requer Python 3.10 ou superior, sem dependências externas.

```bash
PYTHONPATH=src python3 -m aetheria_nucleoside audit
PYTHONPATH=src python3 -m aetheria_nucleoside evaluate
PYTHONPATH=src python3 -m aetheria_nucleoside evaluate --origin powner_crude --ph 7.7 --concentration 8 --cycles 10 --medium phoenix_salts
PYTHONPATH=src python3 -m aetheria_nucleoside chain
PYTHONPATH=src python3 -m aetheria_nucleoside compare examples/caimi-exact.json examples/powner-crude-phoenix.json
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --directory .
```

Com o servidor local aberto, visite `http://localhost:8765/web/`. A
interface é estática e reproduz a mesma porta exata em JavaScript; nenhum
dado é enviado a um servidor remoto.

## Estrutura

- `data/evidence_registry.json`: elos, parâmetros candidatos, fontes,
  classificação da evidência e estado de estimabilidade.
- `src/aetheria_nucleoside/`: `domain.py` (validação de proveniência e
  comparação de cenários), `chain.py` (as regras da cadeia de sete elos e
  da porta exata de Caimi), `sensitivity.py` (utilitário genérico de
  sensibilidade, que não representa um modelo da cadeia), `cli.py`.
- `web/`: interface local de avaliação, sem gamificação e sem resultados
  numéricos gerados por padrão.
- `docs/architecture.md`: módulos, contrato de dados e decisões científicas.
- `docs/sources.md`: fontes primárias e limites do que sustentam.
- `tests/`: testes das salvaguardas e da lógica da porta exata; não
  validam química.
- `examples/`: dois cenários JSON — Caimi exato e produto bruto de Powner
  a pH de Phoenix.

## Regras de interpretação

Observações, experimentos, saídas de modelos e extrapolações são
categorias distintas. Um intervalo não deve ser tratado como distribuição
de probabilidade, salvo quando a fonte ou o modelo o justificar
explicitamente. Cada adaptação quantitativa futura precisa registrar
algoritmo, versão, unidades, fontes, faixa de validade, pressupostos e
sensibilidade. Não inferir estabelecimento biológico a partir de chegada
física, nem origem da vida a partir de um elo isolado.

Este é um protótipo para revisão científica, não uma versão publicada,
um preditor de origem da vida ou uma alegação de que a cadeia foi
demonstrada. Não publique nem faça commit antes da revisão explícita do
escopo científico e da interface.

## O que permanece sem verificação

- A SI de Caimi 2025 não foi lida na íntegra (figs. S16–S42 registadas
  como o texto principal as descreve).
- A dose de UV de Powner 2009 permanece sem verificação (sem potência da
  lâmpada, distância, irradiância ou actinometria).
- "Nenhum estudo encontrado" para o elo 5 é um resultado de busca com
  registo, não prova de inexistência.
- Os valores de Powner/Caimi não foram re-verificados contra os PDFs
  primários nesta construção; a verificação aqui é de consistência interna
  entre o código, o registo de evidências e os relatórios de auditoria em
  `~/workspace/research_notes/`.
