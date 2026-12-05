# Arquitetura científica do protótipo

## Escopo do modelo

Esta versão é uma ferramenta de análise e comparação da cadeia, não um
preditor integrado de origem da vida. Ela estrutura sete elos: síntese de
nucleotídeos ativados (Powner 2009), fornecimento de purinas,
purificação/concentração até 50 mM, mudança de ambiente (pH 6,5–7 para
pH 10–11, água sem sais), transferência síntese → polimerização sem
isolamento (o gargalo, elo 5), oligomerização por ciclos húmido-seco
(Caimi 2025) e ligação/oligómeros mais longos (Serrão 2024, Simonis 2026).

A literatura oferece números de protocolos em condições particulares. Ela
não sustenta uma população coerente de condições que permita integrar os
sete elos numa probabilidade total. Assim, o protótipo não implementa um
modelo cinético, um propagador de ambientes ou um modelo ecológico.
Nenhuma equação incompleta é apresentada como simulador, e nenhum
rendimento é interpolado entre regimes.

## Módulos e estado da evidência

1. **Elo 1 — Síntese (Powner):** parcial. Powner faz 2′,3′-cCMP/cUMP,
   1: 32% (proc. A), 46% (proc. B); 33: ~42% após UV. Passos aquosos a
   pH 7,0 e 6,5 em tampão fosfato 1 M; fosforilação em ureia/formamida a
   100 °C; UV 254 nm, 82 h, substrato 20 mM. Só pirimidinas.
2. **Elo 2 — Purinas:** não estimável. Powner não faz A nem G; os
   melhores rendimentos de Caimi dependem de G (~70%, 10-meros) e a
   mistura AUGC precisa das quatro bases.
3. **Elo 3 — Purificação/concentração:** não estimável. A rota como
   executada não entrega 50 mM de 1/33 (entrada UV 20 mM, 33 a ~42%,
   ~8 mM). Concentrar até 50 mM nunca foi testado.
4. **Elo 4 — Mudança de ambiente:** não estimável. Incompatibilidade
   demonstrada para um só pote (pH 6,5–7 contra 10–11). A transição
   sequencial não é excluída — é não testada.
5. **Elo 5 — Transferência sem isolamento (gargalo):** não estimável.
   Nenhum estudo encontrado leva um produto bruto de síntese, sem
   isolamento, a um passo de polimerização. As pontes B1–B4 (Aitken 2023,
   Zhang 2025, Song 2021, Liu 2020) ativam monómeros/oligos fornecidos,
   não sintetizados no estudo, cada uma no seu próprio regime.
6. **Elo 6 — Oligomerização (Caimi):** quantitativo apenas na porta
   exata. Monómero comercial BioLog, 50 mM, água sem sais só com KOH, pH
   10–11, 23 °C, até 10 ciclos húmido-seco × 24 h. Secagem única: G 65%
   (pH 10), C 28% (pH 11), A 17% (pH 10), U 19% (pH 12). Ciclos: G ~70%,
   A máx. 33% (n=7, pH 10), C 32% / U 25% (n=5, pH 11), AUGC 36%
   (pH 11); até 10-meros (G). Fora da porta, nenhum rendimento pode ser
   afirmado.
7. **Elo 7 — Ligação:** parcial. Serrão 2024 liga oligos >P
   pré-formados (máx. 38%, pH 9–11, 5–25 °C, 7 dias); a ligação moldada
   é proposta, não demonstrada. Simonis 2026 é outro regime (pH 2–3,
   10–98 °C, N₂, 20–30 ciclos) e o seu "~120 unidades" é escala de
   agregado/correlação (420 Å / 3,4 Å assumidos), não cadeia covalente.

A cadeia nunca está completa: mesmo no cenário exato de Caimi, o elo 5
continua não testado e os elos 2–4 continuam não testados como sequência.
O elo 6 medido isoladamente é um resultado sobre o protocolo de Caimi,
não uma prova da cadeia.

## A porta exata (`chain.py: evaluate_scenario`)

Um rendimento numérico só é devolvido quando todas as condições
coincidem com um protocolo realmente executado:

- origem = `commercial` (sais BioLog, como Caimi);
- pH entre 10 e 11, inclusive (o ótimo medido; a porta anterior de
  9,5–11,5 foi estreitada nesta versão, porque 9,5 e 11,5 não foram
  executados);
- concentração = 50 mM;
- meio = água desionizada + KOH;
- ciclos = 10 → rendimentos de até 10 ciclos;
- ciclos = 1 → só os rendimentos de secagem única, cada base com o seu
  pH, sem nenhuma menção aos valores de 10 ciclos.

Tudo o resto devolve "Nenhum rendimento pode ser afirmado", com a
distinção entre bloqueadores e nunca testados:

- **Bloqueadores:** origem Powner (bruta ou purificada); pH ≤ 6,5
  (oligomerização negligenciável a pH 6); meio fosfato 1 M, ureia/
  formamida, ou sais tipo Phoenix com perclorato.
- **Nunca testados:** pH intermédio (incluindo 7,7 de Phoenix, única
  medição direta em Marte), pH > 11, concentração diferente de 50 mM
  (8 mM é a saída estimada de Powner; 10 mM é o regime de Simonis;
  20 mM é a entrada do passo UV de Powner), ciclos 0, 2–9 ou 20–30.

## Registro de evidências e cenários

`data/evidence_registry.json` é a fonte de verdade para os parâmetros
candidatos e as citações. Cada parâmetro regista unidade, valor ou faixa
efetivamente suportados, tipo de evidência, fontes, ressalva e se pode ser
editado no comparador. Quando não existe faixa empírica apropriada, o
campo permanece `null`; parâmetros hipotéticos aparecem como pressupostos
do usuário.

Um cenário exige identificador, nome, valor finito, unidade e categoria
epistemológica. Entradas observacionais, experimentais, resultados de
modelo e extrapolações precisam de uma fonte existente. Pressupostos do
usuário precisam de justificativa. Conversões de unidade não são
implícitas. A comparação mostra diferenças de entradas, proveniência e
parâmetros ausentes. Ela não preenche faltas, não calcula um escore, não
multiplica probabilidades por elo e não presume independência.

## Sensibilidade

`one_at_a_time_endpoint_sensitivity` é um utilitário genérico para
adaptadores futuros, não um modelo da cadeia. Só executa quando recebe
uma função explicitamente nomeada e versionada, equação/algoritmo,
unidade de saída, fontes, pressupostos, valores de referência e
intervalos citados ou marcados como pressupostos. Varia um parâmetro por
vez entre os seus extremos e mantém os demais no valor de referência.
Não é decomposição de variância, não inclui interações e não garante que
os extremos da resposta estejam nas extremidades de entrada. Não há
atualmente adaptador da cadeia registado, então esta versão não
identifica uma incerteza dominante. O teste usa apenas uma função linear
sintética para verificar a implementação, não como dado científico.

## Interface

A interface em `web/` apresenta a cadeia, as faixas e fontes de cada
parâmetro, as limitações e um avaliador interativo que reproduz a mesma
porta exata do Python. Valores não são preenchidos por padrão com
rendimento: fora da porta, a resposta é sempre "nenhum rendimento pode
ser afirmado". A interface é responsiva, em português, sem gamificação.
Nenhum dado é enviado a um servidor remoto.

## Desvios marcianos (resumo do relatório de auditoria)

Nenhum protocolo desta frente foi alguma vez testado sob qualquer condição
marciana citada. Desvios demonstrados contra valores medidos (M1–M7 no
relatório `martian-conditions-protocols-20261205`): Caimi pH 10–11 contra
o lixiviado Phoenix pH 7,7 ± 0,3 (2,3–3,3 unidades); 10 ciclos (Caimi) e
20–30 ciclos (Simonis) contra um único evento de secagem documentado em
Sutton Island; água sem sais contra ~10 mM de sais no lixiviado Phoenix
(perclorato 2,7 mM, Mg²⁺ 2,9 mM); 23 °C contra o máximo medido de ar em
Gale, 15,9 °C; tampão fosfato 1 M de Powner sem análogo marciano; B1/B2
com 30 mM Mg²⁺ contra 2,9 mM medidos; Simonis pH 2–3 contra pH 7,7.
Tudo o resto é não testado, incluindo as aproximações mais próximas
(B1/B2 a pH 8, a ~0,3 unidades de 7,7; Powner a pH 6,5–7,0, a ~1 unidade).

## Salvaguardas para uma integração quantitativa futura

Antes de adicionar qualquer adaptador, exigir equações e versão
reproduzíveis, faixa de validade, fontes de cada parâmetro, condições de
contorno, denominadores e validação independente. Separar observação de
saída de modelo e de extrapolação. Não criar distribuições probabilísticas
a partir de intervalos que não as definem. A síntese, a transferência, a
polimerização e a ligação devem continuar como desfechos distintos. Não
publicar ou integrar o protótipo antes da revisão de Pedro sobre a
interface e o escopo científico.
