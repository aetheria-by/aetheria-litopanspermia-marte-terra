# Arquitetura científica do protótipo

## Escopo do modelo

Esta versão é uma ferramenta de análise e comparação de cenários, não um preditor integrado de panspermia. Ela estrutura cinco etapas físicas: ejeção de Marte, trânsito interplanetário, exposição à radiação, entrada atmosférica e viabilidade na chegada. Uma etapa separada, estabelecimento biológico, é explicitamente mantida fora do cálculo.

A literatura oferece números de modelos e ensaios em condições particulares. Ela não sustenta uma população coerente de condições iniciais, trajetórias, doses em rocha e resultados biológicos que permita integrar cinco estágios numa probabilidade total. Assim, o protótipo não implementa hidrocódigo, propagador orbital, transporte de radiação, solver de reentrada ou modelo ecológico. Nenhuma equação física incompleta é apresentada como simulador.

## Módulos e estado da evidência

1. **Ejeção:** hidrocódigos publicados permitem cenários específicos de impacto. Por exemplo, um resultado de impacto vertical associa ejeção acima de 5 km/s e pressão de pico de 30–50 GPa a um rendimento escapante condicionado. Os parâmetros não são uma taxa universal nem uma distribuição de impactos.
2. **Trânsito:** integrações orbitais oferecem escalas e casos raros condicionais. Idades de exposição de meteoritos recuperados ajudam a restringir histórias, mas seleção, pré-exposição e residência terrestre impedem tratá-las como uma distribuição completa de tempos de voo.
3. **Radiação:** doses RAD em uma espaçonave não são dose absorvida no interior de um meteorito. Sem espectro, geometria, composição e histórico da rocha, a dose em material biológico permanece não estimável nesta versão.
4. **Entrada atmosférica:** experimentos STONE e modelos CFD ajudam a estudar ablação e aquecimento sob condições especificadas. Não fornecem, sozinhos, uma fração geral de meteoritos naturais que alcançaria a superfície.
5. **Viabilidade na chegada:** meteoritos comprovam chegada física; experimentos específicos podem registrar viabilidade de um organismo sob condições particulares. A probabilidade natural acumulada de viabilidade após toda a rota não é estimável pelas fontes compiladas.

O estabelecimento biológico inclui liberação, sobrevivência no ambiente, reprodução e interação ecológica. Não é inferido da chegada física ou de um ensaio de reentrada.

## Registro de evidências e cenários

`data/evidence_registry.json` é a fonte de verdade para os parâmetros candidatos e as citações. Cada parâmetro registra unidade, valor ou faixa efetivamente suportados, tipo de evidência, fontes, ressalva e se pode ser editado no comparador. Quando não existe faixa empírica apropriada, o campo permanece `null`; parâmetros hipotéticos aparecem como pressupostos do usuário. `data/interface_localizations.json` traduz notas de uso e descrições das fontes para a interface, sem alterar o registro científico original nem os títulos bibliográficos.

Um cenário exige identificador, nome, valor finito, unidade e categoria epistemológica. Entradas observacionais, experimentais, resultados de modelo e extrapolações precisam de uma fonte existente. Pressupostos do usuário precisam de justificativa. Intervalos exigem limites explícitos, conter o valor selecionado e declarar sua interpretação. Conversões de unidade não são implícitas.

A comparação mostra diferenças de entradas, proveniência e parâmetros ausentes. Ela não preenche faltas, não calcula um escore, não multiplica probabilidades por estágio e não presume independência.

## Sensibilidade

`one_at_a_time_endpoint_sensitivity` é um utilitário genérico para adaptadores futuros, não um modelo de Marte→Terra. Só executa quando recebe uma função explicitamente nomeada e versionada, equação/algoritmo, unidade de saída, fontes, pressupostos, valores de referência e intervalos citados ou marcados como pressupostos.

O método varia um parâmetro por vez entre seus extremos e mantém os demais no valor de referência. Ordena amplitudes de saída condicionais ao cenário. Não é decomposição de variância, não inclui interações e não garante que os extremos da resposta estejam nas extremidades de entrada. Não há atualmente adaptador físico registrado, então esta versão não identifica uma incerteza dominante. O teste usa apenas uma função linear sintética para verificar a implementação, não como dado ou resultado científico.

## Interface

A interface em `web/` apresenta a cadeia física, as faixas e fontes de cada parâmetro, as limitações, e cenários editáveis no navegador. Valores não são preenchidos por padrão. Parâmetros de referência que não podem ser transpostos para uma rocha, como a dose ou blindagem da MSL, são mostrados mas não editáveis. Variáveis sem faixa apropriada só podem ser registradas como pressupostos com justificativa. As notas dos parâmetros e os resumos/ressalvas das fontes são traduzidos para os quatro idiomas da interface; títulos e metadados bibliográficos mantêm o original.

A interface é responsiva e oferece português, russo, inglês da Escócia e catalão. Os cenários ficam no `localStorage` do navegador. O projeto não usa rede para salvar entradas nem faz integração com Universo Fatorial.

## Salvaguardas para uma integração quantitativa futura

Antes de adicionar qualquer adaptador físico, exigir equações e versão reproduzíveis, faixa de validade, fontes de cada parâmetro, condições de contorno, denominadores e validação independente. Separar observação de saída de modelo e de extrapolação. Não criar distribuições probabilísticas a partir de intervalos que não as definem.

A chegada física, a viabilidade biológica na chegada e o estabelecimento devem continuar como desfechos distintos. Não publicar ou integrar o protótipo antes da revisão de Pedro sobre a interface e o escopo científico.
