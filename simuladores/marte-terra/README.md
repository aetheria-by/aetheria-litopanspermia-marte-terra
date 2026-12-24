**Idiomas:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English](README.en.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

# Aetheria | Marte–Terra: análise de cenários

Protótipo independente para organizar evidências, comparar pressupostos explícitos e auditar o que pode ou não ser estimado no transporte de material entre Marte e a Terra. Esta pasta não pertence ao Universo Fatorial e não altera outros projetos.

## Decisão científica

A literatura apoia alguns resultados quantitativos condicionais, como cenários de ejeção por hidrocódigo, integrações orbitais e ensaios de reentrada. Ela não fornece dados coerentes para integrar as etapas nem estimar distribuições representativas de todas elas. Por isso, esta entrega implementa uma **ferramenta de análise de cenários**, e não um simulador físico quantitativo ponta a ponta.

As etapas são mantidas separadas: ejeção, trânsito interplanetário, exposição à radiação, entrada atmosférica e viabilidade na chegada. Estabelecimento biológico é distinto e fica fora do cálculo. Não há probabilidade global de panspermia, nem valores padrão ocultos. Uma etapa só pode receber um cálculo quantitativo futuro quando houver modelo implementado, parâmetros rastreáveis e limites documentados. Ausência de dados ou de função validada aparece como “não estimável”, não como zero ou valor presumido.

O comparador permite registrar cenários com valor, unidade, tipo de evidência e fonte, ou, quando se tratar de um pressuposto do usuário, uma justificativa explícita. A análise de sensibilidade é apenas um utilitário condicional para um modelo futuro: varia extremos um-a-um e não vem acoplada a equações físicas de Marte→Terra. Não estima dominância global nem inclui interações.

## Executar localmente

Requer Python 3.10 ou superior, sem dependências externas.

```bash
PYTHONPATH=src python3 -m aetheria_mars_earth audit
PYTHONPATH=src python3 -m unittest discover -s tests -v
python3 -m http.server 8765 --directory .
```

Com o servidor local aberto, visite `http://localhost:8765/web/`. A interface é estática e os cenários ficam no armazenamento local do navegador. Nenhum dado é enviado a um servidor remoto.

## Estrutura

- `data/evidence_registry.json`: etapas, parâmetros candidatos, fontes, classificação da evidência e estado de estimabilidade.
- `data/interface_localizations.json`: traduções das notas de uso e dos resumos/ressalvas exibidos para fontes; os títulos bibliográficos permanecem no idioma original.
- `src/aetheria_mars_earth/`: validação de proveniência, comparação de cenários e utilitário genérico de sensibilidade, que não representa um modelo físico.
- `web/`: interface de revisão e comparação, sem gamificação e sem resultados numéricos gerados por padrão.
- `docs/architecture.md`: módulos, contrato de dados e decisões científicas.
- `docs/sources.md`: fontes primárias/revisões e limites do que sustentam.
- `tests/`: testes de salvaguardas e da lógica de comparação/sensibilidade; não validam física planetária.

## Regras de interpretação

Observações, experimentos, saídas de modelos e extrapolações são categorias distintas. Um intervalo não deve ser tratado como distribuição de probabilidade, salvo quando a fonte ou o modelo o justificar explicitamente. Cada adaptação quantitativa futura precisa registrar algoritmo, versão, unidades, fontes, faixa de validade, pressupostos e sensibilidade. Não inferir estabelecimento biológico a partir de chegada física.

Este é um protótipo para revisão científica, não uma versão publicada, um preditor de panspermia ou uma alegação de que vida foi transportada entre planetas. Não publique nem faça commit antes da revisão explícita do escopo científico e da interface.
