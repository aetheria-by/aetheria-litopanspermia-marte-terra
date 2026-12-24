# F_bur, fração protegida do material biologicamente carregado

**Idiomas:**

| 🇧🇷<br>**[Português](README.md)** | 🇮🇹<br>**[Italiano](README.it.md)** | 🇷🇺<br>**[Русский](README.ru.md)** | <a href="README.sco.md"><img alt="🏴󠁧󠁢󠁳󠁣󠁴󠁿 Scots" src="https://img.shields.io/badge/Scots-0065BF?style=for-the-badge&logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCA2MCAzNiI%2BPHJlY3Qgd2lkdGg9IjYwIiBoZWlnaHQ9IjM2IiBmaWxsPSIjMDA2NUJGIi8%2BPHBhdGggZD0iTTAgMCBMNjAgMzYgTTYwIDAgTDAgMzYiIHN0cm9rZT0iI2ZmZiIgc3Ryb2tlLXdpZHRoPSI3Ii8%2BPC9zdmc%2B"></a> | 🇬🇧<br>**[English (Scotland)](README.en-GB.md)** | 🇪🇸<br>**[Català](README.ca.md)** |
|:---:|:---:|:---:|:---:|:---:|:---:|

Aqui se oferece uma ferramenta reprodutível para calcular a fração de carga biológica que, sob o modelo geométrico de Turyshev, permanece aquém da camada sacrificada de uma rocha ejetada. O cálculo segue as equações (19)–(21) da versão 3 do preprint, sem dependências externas.

## O que se calcula

Para um fragmento de raio `R` e profundidade mínima protegida `d_min`, a fração de seu interior que resta sob a camada exposta é

$$
f_{\rm bur}(R,d_{\min})=\Theta(R-d_{\min})\left(1-\frac{d_{\min}}{R}\right)^3.
$$

Na hipótese de que a distribuição de fragmentos obedeça a `dN/dR ∝ R⁻ᵝ`, e de que a carga biológica escale como `Rᵞ`, a ferramenta avalia

$$
F_{\rm bur}^{(\gamma)}=\frac{\int_{R_{\min}}^{R_{\max,sh}}R^{\gamma-\beta}f_{\rm bur}(R,d_{\min})\,dR}{\int_{R_{\min}}^{R_{\max,sh}}R^{\gamma-\beta}\,dR}.
$$

Com `γ = 3`, obtém-se a ponderação por volume da equação (20). Com `γ = 2`, examina-se a sensibilidade à ponderação por área, conforme a generalização da equação (21). A integração é feita por quadratura adaptativa de Simpson, após normalizar os raios por `R_max,sh`; assim, a resposta independe da unidade comum usada nos argumentos.

## O que o resultado não diz

`F_bur` é uma fração do carregamento biológico que o modelo considera protegido. No caso `γ = 3`, corresponde à fração de volume biologicamente carregado que resta sob a camada sacrificada. Não é a probabilidade de um organismo sobreviver a toda a viagem, nem a probabilidade de se estabelecer após a chegada.

A profundidade `d_min` entra como dado fornecido: este programa não a deriva do tempo de voo, da radiação, do choque, da entrada atmosférica ou da fragmentação. Tampouco simula uma ejeção planetária ou uma população real de esporos.

O índice `β = 3,5` é um caso de sensibilidade motivado por espectros de fragmentos evoluídos colisionalmente, não uma lei universal de spall medida em Marte. O próprio artigo ressalva que a distribuição adotada é fenomenológica. O resultado depende, pois, dos parâmetros e hipóteses declarados.

## Referências numéricas

Para `β = 3,5`, `R_min = 0,01 m` e `R_max,sh = 1 m`, a ponderação volumétrica (`γ = 3`) reproduz, arredondados como no artigo:

| `d_min` | `F_bur` (`γ = 3`) |
|---:|---:|
| 0,05 m | 0,480 |
| 0,10 m | 0,309 |
| 0,50 m | 1,362 × 10⁻² |
| 1,00 m | 0 |

Para `d_min = 0,50 m`, o caso por área (`γ = 2`) dá `F_bur ≈ 1,595 × 10⁻³`. Convém não trocar esse valor pelo recíproco do caso volumétrico: `1/F_bur ≈ 73,42` para `γ = 3`, enquanto `1/F_bur ≈ 626,97` para `γ = 2`. Logo, para o caso volumétrico, o recíproco não sustenta a expressão “pelo menos 100×”; e, em qualquer caso, `1/F_bur` não se há de tomar por probabilidade de sobrevivência ou estabelecimento.

Esses resultados são comparados à tabela VI e à discussão de sensibilidade da versão 3 do preprint. Arredondamentos podem variar na última casa.

## Executar

Os argumentos de comprimento da interface de linha de comando são expressos em metros. Para reproduzir a tabela acima:

```bash
python3 tools/f_bur.py \
  --beta 3.5 \
  --gamma 3 \
  --r-min-m 0.01 \
  --r-max-sh-m 1 \
  --d-min-m 0.05 0.10 0.50 1.00
```

O resultado padrão é CSV, adequado a planilhas e outros programas. Para JSON legível por máquina, acrescente `--format json`. Para a hipótese ponderada por área, use `--gamma 2`.

A interface Python também pode ser importada:

```python
from tools.f_bur import calculate_f_bur

fraction = calculate_f_bur(
    beta=3.5,
    gamma=3.0,
    r_min=0.01,
    r_max_sh=1.0,
    d_min=0.5,
)
```

## Testes automáticos

Com Python 3.10 ou posterior, sem instalar pacotes, execute na raiz do repositório:

```bash
python3 -m unittest discover -s tests -v
```

O fluxo de integração contínua repete os testes em cada `push` para `main`, em `pull requests` e quando disparado manualmente.

## Fonte primária

Slava G. Turyshev, [*Natural Lithopanspermia to Earth: Transport, Shielding, and Survival Limits for Solar-System and Extrasolar Donor Classes*](https://arxiv.org/html/2604.03916v3), arXiv:2604.03916v3, submetido em 7 de novembro de 2026. O programa acompanha as equações (19)–(21), mas não substitui as hipóteses e lacunas que o artigo declara.
