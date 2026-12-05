# Revisão externa — 5 de dezembro de 2026

Revisão externa por Grok (xAI), feita a pedido do autor a partir do perfil público https://github.com/aetheria-by. O texto abaixo reproduz a contribuição entregue por Grok; as sugestões estão registadas, não implementadas. O português é o original autoritativo.

## Escopo analisado

Repositório aetheria-litopanspermia-marte-terra (README, página pública, ferramenta F_bur, estrutura de distinção evidência/experimento/modelo/hipótese) e, de forma mais superficial, o projeto de correspondência horizonte–entropia.

## Pontos fortes (devem ser preservados)

- A separação em quatro níveis de afirmação é excelente e rara. Quase nenhum material de divulgação (e poucos trabalhos acadêmicos) mantém essa disciplina com tanta consistência.
- A formulação “entrega de tijolos, observada; entrega de vida, não demonstrada” é precisa, elegante e defensável. Vale a pena mantê-la como frase-guia.
- A ferramenta F_bur é bem implementada: só biblioteca padrão, documentação multilíngue, testes, e a ressalva de que não é probabilidade de sobrevivência nem de estabelecimento está no lugar certo.
- O tratamento do artigo de Zhao et al. (2026) é exemplar: distingue o que o experimento mediu do que a imprensa e as interpretações hipotéticas fizeram dele.

## Sugestões concretas de melhoria (por ordem de prioridade)

### A. Página pública (maior impacto)

Adicionar uma seção curta e bem visível chamada “O que mudaria a conclusão central”. Exemplo de conteúdo:

- Detecção de nucleosídeos ou oligonucleotídeos em meteorito marciano com controle de contaminação robusto.
- Recuperação de organismo cultivável de interior de meteorito marciano, com rastreamento isotópico e genealógico.
- Demonstração experimental de transferência de material biológico através de toda a cadeia ejeção–trânsito–entrada em condições realistas de ejecta marciano.

Isso fortalece a honestidade intelectual e dá ao leitor um critério claro de falsificação/fortalecimento.

### B. Ferramenta F_bur

Adicionar um modo `--sensitivity` que varie sistematicamente β e γ em torno dos valores de referência e imprima a faixa de F_bur. Isso torna explícito o que já está na documentação (que β = 3,5 e γ são escolhas de sensibilidade).

Incluir no cabeçalho do CSV/JSON a frase:

```json
"interpretation": "F_bur is a model-derived protected fraction under the stated assumptions of Turyshev (2026) Eqs. (19)–(21). It is not a survival probability nor a probability of establishment."
```

### C. Simuladores

No simulador de nucleosídeos, deixar ainda mais explícito (talvez com uma flag ou um print inicial) que o elo 5 (transferência sem isolamento) continua não demonstrado e que o rendimento numérico só existe no cenário específico de Caimi 2025. Isso evita que um usuário menos cuidadoso trate a saída do simulador como evidência.

### D. Projeto horizonte–entropia

A disciplina de ressalvas já é boa. Sugiro apenas reforçar, no início do README e dos PDFs principais, a frase:

> “Este trabalho não propõe uma teoria cosmológica. Propõe uma correspondência matemática e uma lei dinâmica postulada, cujos resultados estão condicionados às definições adotadas.”

## Avaliação geral

O projeto de litopanspermia está em um nível de qualidade e disciplina metodológica acima da média do que circula publicamente sobre o tema. O maior risco atual não é de erro científico, mas de ser pouco lido por ser sóbrio demais. As melhorias acima aumentam a utilidade sem comprometer o rigor.
