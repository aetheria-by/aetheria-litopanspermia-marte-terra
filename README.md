# Aetheria — Litopanspermia Marte–Terra

**Página pública:** https://aetheria-by.github.io/aetheria-litopanspermia-marte-terra/

**Repositório:** https://github.com/aetheria-by/aetheria-litopanspermia-marte-terra

Aetheria é a identidade pública das pesquisas independentes publicadas na conta neutra `pesquisas-independentes`. Este repositório apresenta o que a ciência sabe — e o que ainda não sabe — sobre a hipótese de litopanspermia entre Marte e a Terra: rochas marcianas chegaram à Terra, mas a transferência de vida ainda não foi demonstrada.

## O que é

Uma página de síntese, em português, que separa evidências, experimentos, modelos e hipóteses sobre a transferência de vida entre Marte e a Terra. O histórico de pesquisa também acompanha a possível origem da vida em Marte, biossinais, preservação e o que as missões conseguem detectar, sempre com limites e referências científicas.

## O que não afirma

- Não afirma que vida marciana foi transferida para a Terra.
- Não afirma que a panspermia ocorreu.
- Não apresenta saída de modelo como dado observado.
- Não usa uma curva universal de sobrevivência ao choque.

## Como ler

A página distingue quatro tipos de afirmação:

- **Evidências:** o que foi observado e medido, com fonte primária.
- **Experimentos:** o que foi testado em laboratório ou em órbita, nas condições testadas, com limites explícitos.
- **Modelos:** o que foi calculado a partir de hipóteses declaradas, com intervalos e sensibilidade — não é medição.
- **Hipóteses:** o que ainda está aberto, com o teste que poderia enfraquecê-lo ou fortalecê-lo.

## Principais conclusões, com calibração

- **Entrega de tijolos, observada:** aminoácidos, nucleobases, ribose e outros compostos foram encontrados em meteoritos e em amostras pristinas de Ryugu e Bennu, com evidência isotópica e racêmica de origem extraterrestre e abiótica.
- **Entrega de vida, não demonstrada:** nenhum nucleosídeo, nucleotídeo, oligonucleotídeo ou membrana montada foi relatado nesses inventários, e nenhum estudo citado demonstra que a panspermia realmente ocorreu.
- **Gargalo do nucleosídeo:** Powner et al. (2009) demonstraram em laboratório uma rota para ribonucleotídeos pirimidínicos ativados, sem montar ribose e base separadamente. É plausibilidade química, não prova de ocorrência na Terra primitiva, não faz purinas e não produz RNA autorreplicante ou vida.
- **Transporte:** tempos de trânsito são uma distribuição, não um valor único. A sobrevivência ao choque e à radiação depende de espécie, matriz, regime de pressão e método. Burchell et al. (2004) mediram recuperação após impactos simulados com projéteis cerâmicos porosos contra ágar ou gelo — não observaram ejeção planetária natural. As pressões são estimadas por modelo e a carga inicial pode ter incerteza de até um fator 10.
- **N_arr:** número esperado de chegadas viáveis, não probabilidade de colonização. Chegada e estabelecimento são etapas distintas. N_arr > 1 é um limiar de trabalho, não prova de ocorrência.
- **Teste de Marte:** semelhança bioquímica, sozinha, não demonstra ancestralidade comum, e diferença, sozinha, não prova origens independentes. Convergência, divergência, trocas entre planetas e contaminação precisam ser consideradas.
- **Origem da vida em Marte:** fontes hidrotermais e ciclos úmido-seco são cenários de química prebiótica, não relatos de abiogênese observada. Experimentos com vesículas modelam alguns obstáculos, mas não produziram vida.
- **Biossinais:** os achados de Jezero e Gale incluem sinais orgânicos e associações mineral-orgânicas de interesse, ainda sem confirmação biológica. Contexto geológico e explicações abióticas continuam decisivos.
- **Chance de observação:** não há dados para uma porcentagem total confiável. A probabilidade depende de vida ter surgido, seus sinais terem sido preservados, o rover amostrar o local certo e os instrumentos distinguirem o sinal de alternativas não biológicas.

## Pesquisa ativa

A atualização de 4 de dezembro de 2026 amplia o histórico para origem da vida, biossinais detectáveis, preservação e missões atuais ou planejadas. Ela não altera a conclusão central sobre litopanspermia: o transporte de rochas é observado, a transferência de vida não. [Leia o registro datado e suas fontes](docs/research/2026-12-04-origem-e-biossinais.md).

O estudo detalhado de Bright Angel agora tem uma [página pública](https://aetheria-by.github.io/aetheria-litopanspermia-marte-terra/origem-da-vida-e-biossinais-em-marte/) e uma [pasta própria no repositório](docs/origem-da-vida-e-biossinais-em-marte/), separadas da página de litopanspermia Marte–Terra. A adição reúne medições do rover, análises de 2026, hipóteses concorrentes e limites, sem substituir o registro geral já publicado.

## Estrutura do repositório

```
.
├── README.md          # este arquivo: o que é, o que não afirma, como ler
└── docs/
    ├── index.html      # página pública sobre litopanspermia Marte–Terra
    ├── research/
    │   └── 2026-12-04-origem-e-biossinais.md  # síntese geral de pesquisa
    └── origem-da-vida-e-biossinais-em-marte/
        ├── index.html
        ├── 2026-12-04-bright-angel.md          # adição datada sobre Bright Angel
        └── assets/                              # imagens NASA/JPL com créditos
```

- `docs/index.html` continua sendo a página de litopanspermia, em um arquivo sem dependências de build.
- `docs/origem-da-vida-e-biossinais-em-marte/` contém uma área pública independente, também estática, sobre origem da vida e biossinais em Marte.
- `docs/research/` preserva a síntese geral e atualizações datadas sem substituir o histórico.
- Não há dados privados neste repositório.

## Fontes principais

- Burchell, Mann & Bunch (2004). Survival of bacteria and spores under extreme shock pressures. *MNRAS* 352:1273–1278. https://academic.oup.com/mnras/article/352/4/1273/1076022
- Horneck et al. (2008). Microbial rock inhabitants survive hypervelocity impacts on Mars-like host planets. *Astrobiology* 8:17–44. https://oro.open.ac.uk/27306/
- Powner, Gerland & Sutherland (2009). Synthesis of activated pyrimidine ribonucleotides in prebiotically plausible conditions. *Nature* 459:239–242. https://pubmed.ncbi.nlm.nih.gov/19444213/
- Becker et al. / Carell et al. (2019). Unified prebiotically plausible synthesis of pyrimidine and purine RNA ribonucleotides. *Science* 366:76–82. https://pubmed.ncbi.nlm.nih.gov/31604305/
- Dávila (2021). Life on Mars: Independent Genesis or Common Ancestor? *Astrobiology* 21:802–812. https://pubmed.ncbi.nlm.nih.gov/33848439/
- Kawaguchi et al. (2020). Tanpopo: DNA damage and survival time course of deinococcal cell pellets during 3 years of exposure to outer space. *Front. Microbiol.* 11:2050. https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2020.02050/full
- METEORITE / STONE: crescimento recuperado em 4 de 24 poços após órbita e reentrada; STONE-5 e STONE-6 não recuperaram os organismos testados nas respectivas montagens e condições. https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0132611
- Martins et al. (2008). Extraterrestrial nucleobases in the Murchison meteorite. *Earth Planet. Sci. Lett.* 270:130–136.
- Furukawa et al. (2019). Extraterrestrial ribose and other sugars in primitive meteorites. *PNAS* 116:24440–24445. https://pmc.ncbi.nlm.nih.gov/articles/PMC6900709/
- Naraoka et al. (2023). Soluble organic molecules in samples of the carbonaceous asteroid (162173) Ryugu. *Science* 379:eabn9033.
- Oba et al. (2023). Uracil in the carbonaceous asteroid (162173) Ryugu. *Nat. Commun.* 14:1292. https://pmc.ncbi.nlm.nih.gov/articles/PMC10030641/
- Glavin et al. (2025). Abundant ammonia and nitrogen-rich soluble organic matter in samples from asteroid (101955) Bennu. *Nat. Astron.* https://www.nature.com/articles/s41550-024-02472-9
- Zhao et al. (2026). Colony formation of *D. radiodurans* after dynamic compression. https://doi.org/10.1093/pnasnexus/pgag018 — células úmidas e confinadas, sem onda de choque clássica; ponto de 2,9 GPa com contagem imprecisa. Não é ensaio de ejeção em rocha.
- Willis et al. (2006). Survival of *E. coli* in suspension after shocks of 220–260 MPa. https://doi.org/10.1016/j.epsl.2006.03.054 — espécies, regime e métodos diferem; não é comparação direta com Zhao et al.
- Turyshev (2026). Natural Lithopanspermia to Earth, v3, pré-publicação. https://arxiv.org/html/2604.03916 — modelo semianalítico, não medição. Transporte de vida é distinto da origem inicial da vida.
- National Academies (2026). *A Science Strategy for the Human Exploration of Mars*, Appendix G. https://www.nationalacademies.org/read/28594/chapter/16

A lista completa, com o nível de verificação de cada fonte, está na seção de referências da página pública.

## Correções

Correções são bem-vindas com fonte primária. Ao propor uma correção, indique o trecho, a fonte e o que muda na conclusão — sem generalizar um resultado para condições que o estudo não testou.

## Aetheria

Aetheria é o nome público das publicações desta conta neutra de pesquisa, sem nome pessoal. A conta `pesquisas-independentes` é usada para pesquisas diversas.
