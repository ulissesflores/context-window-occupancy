<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img src="assets/brand/banner-pt-BR-light.svg" alt="Ocupação da janela de contexto: em 720 células sintéticas pré-registradas, o sinal da variação da AUC seguiu a forma fechada em 2.011 de 2.011 comparações testadas (0 discordâncias)">
</picture>

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

**Em um modelo fluido gaussiano com leitor ótimo (hipóteses (i)–(v)), quando uma janela fixa de tokens
já está saturada antes da chegada de uma nova fonte de eventos, adicionar uma fonte com taxa de chegada positiva cuja
separabilidade por token `ρ_S = d_S²/k_S` é inferior à média ponderada pela ocupação `ρ̄` reduz o teto
da AUC de qualquer leitor dessa janela.**

[![Code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.12-blue.svg)](.github/workflows/ci.yml)
[![Tests](https://img.shields.io/badge/tests-published_numbers_asserted-brightgreen.svg)](tests/test_paper_numbers.py)
[![Provenance](https://img.shields.io/badge/reproducible-SHA--256_chain-success.svg)](REPRODUCIBILITY.md)
[![Pre-registered](https://img.shields.io/badge/simulations-pre--registered-informational.svg)](data/prereg/)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18562/badge)](https://www.bestpractices.dev/projects/18562)

Última versão arquivada `0.1.0`, 2026-09-28 (esta árvore é a 0.1.1, não lançada) · [Versão no GitHub](https://github.com/ulissesflores/context-window-occupancy/releases/tag/v0.1.0) · DOI [10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566)

</div>

> [!IMPORTANT]
> **Resultado.** Em uma replicação sintética pré-registrada (720 células, `N = 200.000` usuários por combinação
> e semente, 5 sementes), o sinal da variação média da AUC nas cinco sementes ao adicionar uma fonte seguiu a forma fechada em todas
> as comparações testadas: **0 discordâncias em 2.011** (outras 149 ficaram abaixo do efeito mínimo
> pré-registrado e fora do teste de sinais; nenhuma outra foi excluída). Um teste literal do orçamento de tokens com custo
> heterogêneo por evento satisfez o critério de sinal em **8 de 8 células (40 de 40 sinais em nível de semente, 0 empates)** e
> o critério de nível em **16 de 16 combinações** (maior desvio de 0,0019 na AUC), incluindo um
> par em regime misto no qual mudar apenas a taxa da nova fonte inverte o sinal.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img src="assets/brand/cards-pt-BR-light.svg" alt="Quatro resultados: 0 de 2.011 comparações de sinal testadas discordam da forma fechada; 8 de 8 células do orçamento de tokens concordam em sinal; maior desvio da AUC de 0,0019; estimativa de 3,9 vezes o número de transações por janela de contexto com codificação compacta">
</picture>
</p>

Este repositório reúne o material complementar de um estudo de caso técnico sobre o **nuFormer**, o modelo
fundacional de transações do Nubank descrito por Braithwaite et al. (2025,
[arXiv:2507.23267](https://arxiv.org/abs/2507.23267); consultado na versão 2, submetida em 2026-08-10,
[arXiv:2507.23267v2](https://arxiv.org/abs/2507.23267v2)), e sobre a plataforma ao seu redor. Inclui o
modelo em forma fechada, as seis simulações pré-registradas (uma replicação do deslocamento, um teste literal
do orçamento de tokens e quatro famílias de acompanhamento), as estimativas de ordem de grandeza e o registro
de afirmações que fundamentam o estudo de caso. O texto do estudo de caso não integra este pacote.

## Contribuições

1. **Uma forma fechada para uma janela fixa de tokens.** Quando a janela está saturada, sua separabilidade é
   `Δ² = K·Σ_s φ_s ρ_s`: a janela distribui a capacidade segundo a ocupação `φ_s = λ_s k_s / Σ_r λ_r k_r`,
   enquanto o valor vem da separabilidade por token `ρ_s = d_s²/k_s`. Dessa expressão e da fórmula
   fluida geral `h = min(T, K/Σλk)` decorrem um limiar de admissão no regime saturado
   (Corolário 1), um limiar mais baixo `θ·ρ̄` no regime misto, com
   `θ = W_R·(T·W′ − K) / (K·λ_S k_S) ∈ [0, 1)`, em que `W_R = Σ_R λ_r k_r` é a taxa de chegada de tokens da
   mistura atual `R` e `W′` a mesma taxa após a inclusão da nova fonte `S` (Observação sobre o regime
   misto), a monotonicidade quando não há saturação nem com a nova fonte (Corolário 3),
   a tokenização como meio de ajustar o canal (Corolário 4) e a alocação ótima
   como problema da mochila contínua (Corolário 5). Não há matemática nova: os resultados são
   a desigualdade da mediante, o lema de Neyman–Pearson e a regra da razão de Dantzig aplicados à
   composição da entrada de um modelo fundacional de transações. Enunciados, demonstrações e escopo exato:
   [`docs/THEORY.md`](docs/THEORY.md).
2. **Seis simulações pré-registradas das previsões de sinal**, cada uma congelada, segundo seu registro datado, antes do código da simulação
   ([`data/prereg/`](data/prereg/)): uma replicação do deslocamento com custo uniforme por evento; um teste literal
   do orçamento de tokens com custo heterogêneo por evento em que cada célula refuta uma regra ingênua identificada; e
   quatro famílias de acompanhamento (fluxo de trabalho B) para os limites que o teste deixou em aberto e os dois
   corolários até então apenas analíticos: o expoente de `d`, ponderação por ocupação versus por taxa,
   fusão de eventos e cotas ([`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks)).
3. **Estimativas de ordem de grandeza** da capacidade de contexto, inferência em lote, ajuste fino, pré-treinamento,
   all-reduce de gradientes, vazão em lote e um cenário contrafactual do caminho síncrono, calculadas a partir dos
   números publicados. Cada entrada do arquivo de entradas recebe o rótulo `FACT`, `SPEC` ou `ASSUMPTION` e um localizador
   ([`configs/estimates_inputs.json`](configs/estimates_inputs.json)), e um registro de afirmações documenta
   os números e as afirmações factuais do estudo de caso com a fonte, o localizador, como foram
   obtidos e, quando houver, o código ou a nota de verificação ([`data/claims-ledger.md`](data/claims-ledger.md)).
   O registro não lista todos os números deste repositório: os exemplos resolvidos de
   [`docs/THEORY.md`](docs/THEORY.md) são recalculados pelo respectivo teste de regressão, e os testes
   conferem os números publicados com as saídas seladas.
4. **Uma cadeia de proveniência SHA-256** recalculável a partir do disco que vincula ambiente, código,
   pré-registros e entradas às saídas.

## Visão geral

| Item | Valor |
|---|---|
| Modelo | Atributo gaussiano por evento, leitor ótimo baseado na razão de verossimilhanças, horizonte fluido `h = min(T, K/Σλk)`; hipóteses (i)–(vi) em [`docs/THEORY.md`](docs/THEORY.md#notation) |
| Replicação do deslocamento | 720 células, todas as combinações das fontes `A`, `B`, `C`, 5 sementes, `N = 200.000` usuários por combinação e semente, custo uniforme |
| KAT de tokens | 8 células (5 saturadas, 2 mistas, 1 não saturada), `R` e `R ∪ S`, 5 sementes, `N = 100.000` usuários por combinação e semente, dois custos por evento |
| Estimativas | capacidade de contexto, inferência em lote, ajuste fino, pré-treinamento, all-reduce, vazão em lote, cenário contrafactual do caminho síncrono (`output/estimativas.json`, `output/tables/`) |
| Números publicados | resultados das simulações e estimativas agregados em [`output/results.json`](output/results.json) e conferidos em [`tests/test_paper_numbers.py`](tests/test_paper_numbers.py) |
| Selo | `environment -> code -> prereg -> data -> scores -> figures`, árvores de Merkle conforme a RFC 6962 ligadas a uma única raiz |
| Ambiente | selado no CPython 3.14.7 ([`env.json`](env.json), [`requirements.lock`](requirements.lock), com pillow mais novo que o da execução selada, veja abaixo); integração contínua no Python 3.12 e 3.14 |

## Início rápido

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -r requirements.lock
python make_provenance.py --verify   # the committed seal recomputes from the files on disk
python run_all.py --smoke            # small N into output/smoke/ -> tests -> seal (what CI runs, ~4 min)
python run_all.py                    # full pre-registered run into output/replicated/, byte-compared (~15 min)
```

Final esperado de uma execução no ambiente selado (fora dele, a execução completa pode terminar com código de erro quando só mudam campos de versão ou últimos dígitos):

```text
[OK] tests (…)
[OK] chain verified: root <sha256> · chain_head <sha256>
[OK] provenance verify (…)
run_all: GREEN
```

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="Gravação do terminal: make_provenance.py --verify exibe a raiz e a ponta verificadas da cadeia e, em seguida, o autoteste da ferramenta da cadeia passa" width="820">
</picture>
</p>

O resultado `run_all: GREEN` de ponta a ponta, com cada `resumo.json` idêntico byte a byte à cópia selada, foi medido
apenas no CPython 3.14.7 com as versões exatas da execução selada, que são as de [`requirements.lock`](requirements.lock) exceto o pillow (12.3.0 então, 13.0.0 no lock desde a 0.1.1; as três figuras PNG saem idênticas byte a byte no CPython 3.14.10, [ADR 0006](docs/adr/0006-pillow-is-updated-the-sealed-numbers-do-not-depend-on-it.md)) (`env.json`
registra o ambiente selado). Fora dessa combinação, cada `resumo.json` registra suas próprias versões de Python, numpy
e scipy, de modo que uma divergência nessas versões gera `DIFF` para esse resumo e para
[`results.json`](output/results.json) (que calcula o hash do resumo da replicação) em vez de `[SAME]`; os testes
conferem os resultados selados, não os regenerados; leia essas diferenças diretamente. O contrato dos dois selos, o tempo medido da execução completa e um dicionário em inglês das chaves
em português congeladas nas saídas estão em [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Resultados

### Replicação do deslocamento (critérios de falseamento pré-registrados)

| Critério | Resultado |
|---|---|
| Q1 — com a janela saturada e `d_C = 0`, a AUC diminui estritamente à medida que a taxa de `C` cresce | 248 pares testados, 0 violações |
| Q2 — sinal da variação da AUC ao adicionar `C` (`A -> AC`, `B -> BC`, `AB -> ABC`) | 0 discordâncias em 2.011 comparações testadas; 149 das 2.160 comparações abaixo do efeito mínimo, nenhuma outra excluída |
| Q3 — padrão registrado de seis condições, extraído da Tabela 4 de Braithwaite et al. (2025); conta duas das três adições de `B` da tabela | 410 de 720 células (forma fechada: 407; 393 células também satisfazem a terceira adição); concordância célula a célula com a forma fechada em 717 de 720 |
| Ordenação completa dessa tabela | 55 de 720 células (forma fechada: 50) |

Nenhum dos três critérios falha. Q3 é uma afirmação de existência no espaço de parâmetros do modelo,
não um ajuste à tabela. Fontes: [`output/replication/resumo.json`](output/replication/resumo.json)
e o pré-registro
[`data/prereg/01-displacement-replication.md`](data/prereg/01-displacement-replication.md).

<p align="center">
  <img src="output/figures/fig3_replication.png" alt="Figura 3: variação da AUC ao adicionar a fonte C; painel (a) regime misto, o sinal se inverte no ponto de equilíbrio analítico de cada contexto; painel (b) regime saturado, o sinal independe da taxa de C" width="820">
</p>

**Figura 3.** Painel (a), regime misto (a janela só satura com `C`): o sinal do efeito de
adicionar `C` se inverte no ponto de equilíbrio em forma fechada de cada contexto, abaixo do limiar do Corolário 1.
Painel (b), saturação com e sem `C`: a taxa de `C` determina a magnitude, nunca o
sinal. As curvas representam a previsão em forma fechada com contagens esperadas; os pontos são as médias de 5 sementes;
os pontos, os pontos de equilíbrio e os parâmetros do gráfico estão em [`output/figures/fig3_values.json`](output/figures/fig3_values.json) (as curvas contínuas são desenhadas por `code/figure3.py` a partir da forma fechada).
Os valores de equilíbrio são deduzidos em [`docs/THEORY.md`](docs/THEORY.md#mixed-regime).

### KAT de tokens (custo heterogêneo por evento, orçamento literal de tokens)

| Critério | Resultado |
|---|---|
| KT-S — sinal da variação da AUC por célula | 8 de 8 células concordam; 40 de 40 sinais em nível de semente; 0 empates; 0 discordâncias |
| KT-N — nível da AUC dentro da tolerância da forma fluida | 16 de 16 combinações; 0 casos acima da tolerância; maior desvio absoluto de 0,0019 na AUC |

Células: `S1a`, `S1b`, `S2a`, `S2b`, `S3` saturadas; `MIX1`, `MIX2` mistas; `N1` não saturada. O
resultado sustentado pelo resumo selado, na redação fixada pelo desvio datado
[`data/prereg/04-token-kat-deviations-b.md`](data/prereg/04-token-kat-deviations-b.md): com a
janela já saturada antes da nova fonte e custo heterogêneo `k_s`, a separabilidade
relevante é `ρ_s = d_s²/k_s`, comparada à média ponderada pela ocupação; no regime misto o
limiar cai para `θ·ρ̄`; se não houver saturação nem com a nova fonte, qualquer fonte que chegue com `d_S > 0`
ajuda. `MIX1` melhora em todas as sementes e `MIX2`, com as mesmas fontes e mudança apenas na taxa de `S`,
piora em todas as sementes. Fonte: [`output/kat_token/resumo.json`](output/kat_token/resumo.json).

### Estimativas de ordem de grandeza

| Grandeza | Valor |
|---|---|
| Transações por janela de contexto, codificação compacta versus texto simples | ≈146 versus ≈37 (razão 3,9) |
| Inferência diária em lote conforme publicada: usuários por A100-segundo; utilização implícita da A100 | 92,6; 0,462 (0,24–0,48 na faixa publicada de nós L4) |
| Execução de ajuste fino conforme publicada: utilização implícita da A100 (limite superior: cada linha preenche a janela) | de 0,364 (estilo LoRA, `4N` FLOPs por token) a 0,545 (completo, `6N`) |
| Custo computacional do pré-treinamento (`C ≈ 6ND`) e GPU-horas de H100 para uma utilização presumida | 9,9 × 10²⁰ FLOPs; 695,1 GPU-horas |
| Gradiente BF16 por passo do otimizador; tempo de computação por passo (configuração presumida) | 660 MB; 328 ms |
| Vazão média de identificadores de tokens para as GPUs no lote diário | 0,36 Gb/s |
| Cenário contrafactual do modelo no caminho síncrono de pagamento | ≈5 ms de latência computacional mínima (0,7% do SLA de pagamento); ≈14 A100 à taxa publicada de detecção de fraude de 2.800 transações por segundo chegando ao modelo antes da filtragem por política prévia, ≈0,1 depois (20 por segundo); a 100% do pico denso de BF16 e para uma janela cheia: um valor idealizado, não um limite estrito: é um limite inferior de latência só para a contagem de FLOP de `code/estimates.py` (a convenção de Kaplan et al.), e o pico é inalcançável |

Tempo de comunicação por passo do otimizador, por enlace: all-reduce de gradientes com DDP, e FSDP modelado como 1,5 vez esse tráfego
([`output/tables/enlaces_allreduce.csv`](output/tables/enlaces_allreduce.csv)):

| Enlace | DDP (ms) | FSDP (ms) | DDP / computação |
|---|---|---|---|
| NVLink 3 (A100, intranó) | 4,3 | 6,5 | 0,013 |
| NVLink 4 (H100, intranó) | 2,9 | 4,3 | 0,009 |
| InfiniBand NDR 400 Gb/s | 26,0 | 39,0 | 0,079 |
| Ethernet RoCE 200 Gb/s | 52,0 | 78,0 | 0,158 |
| Ethernet 100 Gb/s | 104,0 | 155,9 | 0,317 |
| Ethernet 25 Gb/s | 415,8 | 623,7 | 1,268 |

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img src="assets/brand/chart-pt-BR-light.svg" alt="Tempo de all-reduce com DDP dividido pelo tempo de computação por passo, por enlace: 0,013 e 0,009 em NVLink, 0,079 em InfiniBand NDR 400 Gb/s, 0,158, 0,317 e 1,268 em Ethernet a 200, 100 e 25 Gb/s" width="820">
</picture>
</p>

Cauda do fan-out: probabilidade de pelo menos um de `n` serviços independentes exceder seu próprio p99, cada um com probabilidade de exatamente 1%
([`output/tables/fanout_cauda.csv`](output/tables/fanout_cauda.csv)):

| Serviços `n` | 1 | 5 | 10 | 20 |
|---|---|---|---|---|
| P(pelo menos um acima do próprio p99) | 0,0100 | 0,0490 | 0,0956 | 0,1821 |

### Figuras do estudo de caso

<p align="center">
  <img src="output/figures/fig1_adoption.png" alt="Figura 1: contagens mensais de setembro de 2024 a abril de 2025; painel (a) adoção por caso de uso, painel (b) fontes de dados sequenciais" width="820">
</p>

**Figura 1** ([`output/figures/fig1_adoption.png`](output/figures/fig1_adoption.png)). Adoção da
plataforma de modelos fundacionais nos primeiros oito meses: (a) casos de uso (problemas integrados,
modelos de referência replicados, modelos concorrentes construídos, modelos em produção); (b) fontes de dados sequenciais
(ingeridas, modeladas, transformadas em produtos). As contagens ([`configs/adoption_counts.csv`](configs/adoption_counts.csv),
verificadas por [`tests/test_case_figures.py`](tests/test_case_figures.py)) foram redesenhadas em inglês a partir
dos dois gráficos de barras de Udagawa (2025), *Building foundation models into Nubank's AI platform*,
https://building.nu.com/foundation-models-ai-nubank-transformation/, consultados na captura da Wayback Machine
de identificador 20250613214328
(https://web.archive.org/web/20250613214328/https://building.nubank.com/foundation-models-ai-nubank-transformation/).
SHA-256 das duas imagens dos gráficos obtidas dessa captura: adoção,
`18c49a7b4054fc39110d77b73cb29d8133cc719e8833452bb95d1460712f3652`; fontes de dados sequenciais,
`3c4c8018fc330f4c48ab74b4b422ede12cf0a5277d492136cd9290416ee00c67` (linhas `case-fig-adocao`
e `case-fig-fontes` do registro). Os gráficos em si não são redistribuídos ([`NOTICE`](NOTICE)).

<p align="center">
  <img src="output/figures/fig2_architecture.png" alt="Figura 2: síntese própria da plataforma como fluxo em três fileiras de caixas (treinamento e dados, disponibilização em lote e monitoramento, caminho síncrono), com os planos de rede nomeados por função (treinamento, lote, síncrono) e uma caixa de ferramentas que lista os dois painéis de ferramentas do diagrama do caso; setas e caixa tracejadas marcam conexões e componentes não descritos nas fontes" width="820">
</p>

**Figura 2** ([`output/figures/fig2_architecture.png`](output/figures/fig2_architecture.png)). Reconstrução
ilustrativa própria da plataforma a partir de fontes públicas distintas, desenhada como fluxo, com os três planos de rede nomeados por função:
treinamento (a malha de treinamento), lote (a vazão de dados em lote) e síncrono (o caminho
síncrono). As grandezas nas caixas são entradas de
[`configs/estimates_inputs.json`](configs/estimates_inputs.json), exceto o posto do LoRA, que consta na
linha `ARX-lora_rank` do registro. As conexões e a caixa tracejadas não são descritas nas fontes: a conexão
das pontuações pré-calculadas é uma inferência própria, a conexão Kafka (CDC) -> Model Server é uma
reconstrução que reúne duas publicações, nenhuma das quais conecta os dois componentes (linha
`INF-caminho-online-recon` do registro), e a entrada aplicativo do cliente -> API é uma reconstrução própria.
O monitoramento (deriva de campos e de comportamento, registros comparados com instantâneos históricos) e o
treinamento em clusters de GPUs H100 ou H200 seguem o preprint do nuFormer. "Raw Data Store", "Open
Finance", "Bureau Data", "Model Catalog" e "Reporting Tool" aparecem apenas em diagramas do caso,
cada qual com uma linha no registro e o hash da captura do respectivo diagrama; a caixa de ferramentas lista os painéis "Internal Tools"
e "OSS Tools" do diagrama do caso sem atribuir função a nenhuma ferramenta, como faz o diagrama.
Cada texto da figura tem uma entrada de fonte em [`tests/test_case_figures.py`](tests/test_case_figures.py).
Mapa das afirmações de cada figura: [`scripts/make_figures.py`](scripts/make_figures.py).

### Verificações por simulação pré-registradas (fluxo de trabalho B)

Quatro famílias adicionais de simulações literais do orçamento de tokens abordam os limites em aberto do KAT de tokens
e os dois corolários até então apenas analíticos. Cada família foi congelada, segundo seu registro datado, antes do código da simulação, com sua
própria grade e tabela analítica e uma sequência aleatória declarada; quatro células de cotas reutilizam de propósito a sequência do KAT de tokens ([`data/prereg/`](data/prereg/), emendas em
[`data/PREREGISTRATION.md`](data/PREREGISTRATION.md)), e cada uma passou segundo seu critério de decisão pré-registrado.
Com o gerador fixado e o leitor oráculo, as formas fechadas do modelo são identidades algébricas (a ordenação por cotas do Corolário 5 só o é para o relaxamento contínuo), portanto passar significa "verificado por simulação literal", nunca "medido": as famílias testam a
aproximação fluida e a implementação literal.

| Família | Resultado |
|---|---|
| EXP — expoente de d na separabilidade por token | 6 de 6 células concordam em sinal (30 de 30 sinais em nível de semente, 0 empates, 0 discordâncias); nível da diferença dentro da tolerância congelada em 6 de 6 |
| OCC — ponderação por ocupação versus por taxa | 10 de 10 células de decisão concordam (50 de 50 sinais em nível de semente, 0 empates, 0 discordâncias); nível dentro da tolerância em 20 de 20 combinações; 2 de 2 células de limiar concordam, fora da decisão |
| CMP — fusão de eventos | 28 de 28 contrastes com sinal concordam (140 de 140 sinais em nível de semente, 0 empates, 0 discordâncias); contraste nulo (exato no modelo fluido) dentro de sua tolerância; nível dentro da tolerância em 24 de 24 combinações |
| C5 — cotas versus corte por recência | âncoras 10 de 10; sinal em 13 de 13 comparações estritas, 0 empates; magnitude em 19 de 19 dentro da tolerância congelada, 0 sem poder estatístico; nível em 30 de 30; o subteste da Consequência e a fronteira de decaimento passam |

EXP verifica o cálculo por token frente às regras práticas linear e cúbica (Corolário 1 com
`ρ_s = d_s²/k_s`); OCC, a ponderação da média `ρ̄` pela ocupação nos dois sentidos; CMP, a fusão de
eventos (Corolário 4(b)); C5, as cotas adaptativas por fonte ordenadas por `ρ_s` frente ao corte por recência
(Corolário 5). As afirmações justificadas, cada uma com sua condição de regime, tabelas de resumo e o que
cada família não pode estabelecer estão em
[`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks); os resultados por célula estão nas saídas:
[`output/exponent/resumo.json`](output/exponent/resumo.json),
[`output/occupancy/resumo.json`](output/occupancy/resumo.json),
[`output/fusion/resumo.json`](output/fusion/resumo.json) e
[`output/quotas/resumo.json`](output/quotas/resumo.json), agregados em
[`output/results.json`](output/results.json).

## O que se afirma e o que não se afirma

**O que se afirma.** Sob o modelo e as hipóteses (i)–(v), as formas fechadas de
[`docs/THEORY.md`](docs/THEORY.md): Proposição 1, Corolário 1, Observação sobre o regime misto e
Corolário 3, cada qual com a demonstração apresentada ali; Corolário 2, Corolário 4 e a Consequência como leituras
diretas dessas formas fechadas, justificadas onde são enunciadas, sem demonstração separada; e
Corolário 5 como aplicação da regra da razão de Dantzig para a mochila contínua (Dantzig, 1957),
que o documento cita sem demonstrar. Nas grades pré-registradas, as simulações
literais seguem as previsões de sinal dessas formas fechadas, com as contagens acima. As estimativas
decorrem das entradas rotuladas (fato de uma fonte, valor de ficha técnica de fornecedor ou hipótese) e das condições fixadas em `code/estimates.py`. No ambiente selado, cada saída de dados (células, resumos, tabelas, resultados) é regenerada byte a byte; as três figuras PNG também são comparadas, mas uma diferença nelas gera apenas um aviso.

**O que não se afirma.** Nada sobre a variação da AUC de qualquer modelo treinado específico, inclusive o nuFormer: a
teoria delimita o **teto** de qualquer leitor da mesma janela observável, e um modelo treinado
pode ficar abaixo dele. Não há replicação do nuFormer: as simulações são sintéticas e ilustrativas, em
ordens de grandeza. Os valores reais de `ρ_s` por fonte não são identificáveis a partir de dados públicos
(hipótese (vi)). As simulações não podem refutar a álgebra das formas fechadas; testam a
aproximação fluida e a implementação e não medem nenhum expoente, peso, fator ou ordenação
de políticas. Limites do KAT de tokens, descritos em [`docs/THEORY.md`](docs/THEORY.md#testing-status):
ele não discrimina o expoente de `d` quando o Corolário 1 é aplicado sem verificar o regime
(sob a fórmula fluida geral, a célula mista `MIX2` o discrimina, uma análise post hoc de uma única célula,
sem pré-registro dessa análise); a família EXP pré-registrada do fluxo de trabalho B verifica então esse expoente em células concebidas
para confrontar as regras linear e cúbica, uma verificação do pipeline, não do expoente em si. A
comparação entre ocupação e taxa, que se apoiava em uma única célula (`S3`), é verificada por simulação
literal em uma família pré-registrada de células nos dois sentidos (OCC). O Corolário 4(b) (CMP, fusão
de eventos) e o Corolário 5 (C5, cotas adaptativas por fonte) são verificados por simulação literal, cada um
com sua condição de regime ([`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks)).

As formas fechadas são afirmações sobre o modelo fluido, no qual o conteúdo da janela é determinístico; com contagens aleatórias de eventos, a AUC de uma janela literal é uma esperança sobre as histórias das duas classes e pode diferir do valor fluido, portanto as simulações mostram que os critérios pré-registrados de sinal e nível foram satisfeitos, não que uma forma fechada valha para toda janela literal.

O Corolário 5 trata da mochila contínua: com eventos inteiros de tamanhos desiguais, uma cota ordenada por densidade pode ficar abaixo do corte por recência em casos específicos (uma fonte com menos eventos, porém mais densos, pode deixar parte do orçamento sem uso), e uma das grades pré-registradas mostra isso: na célula de equivalência NUL1 (`ρ` igual; suas comparações contam no veredito), cerca de uma história em cinco tem menos separabilidade com as cotas do que com a recência, embora a AUC média fique dentro da tolerância registrada da previsão; nas quatro células com `ρ` desiguais e sem decaimento (KNP1 a KNP3 e FIX1) isso não ocorre em nenhuma história sorteada, e na DEC1, em que a separabilidade decai com a idade, as cotas ordenadas pela densidade nominal perdem para a recência em todas as 500.000 (`tests/test_quota_dominance.py` calcula essas contagens). As comparações abaixo do efeito mínimo ficam fora do teste de sinais por construção; nada aqui afirma que seus sinais concordem. A taxa
em que o sinal se inverte no regime misto está localizada por simulação apenas dentro de uma faixa (`λ_S` entre 0,6 e 6,0).

As estimativas não são medições da infraestrutura de nenhuma
empresa: dependem das entradas rotuladas como `ASSUMPTION` em [`configs/estimates_inputs.json`](configs/estimates_inputs.json) e de condições fixadas em `code/estimates.py` (GPUs por nó, comprimento médio da janela, número de passagens pelos dados e convenção de FLOP; veja [ADR 0004](docs/adr/0004-readme-and-brand-assets-outside-the-seal.md)), idealizam o hardware (pico denso, janela cheia, sem cache), e os números de utilização e latência são idealizações sob essas entradas (a linha que é um limite diz isso), não afirmações sobre um sistema real. Na tabela de all-reduce, o tempo de cada enlace é dividido pelo mesmo tempo de computação por passo, portanto trata-se de uma análise de sensibilidade à largura de banda, não de um modelo de um cluster específico. Os trabalhos de acompanhamento estão listados em [`ROADMAP.md`](ROADMAP.md).

**O que foi congelado.** Os pré-registros são documentos congelados arquivados com os resultados: o selo os vincula às saídas, mas não é um carimbo de tempo, e este repositório não pode demonstrar quando cada um foi escrito em relação ao código que descreve; essas datas se apoiam na declaração de quem assina o estudo. As entradas transcritas das fontes, as contagens de adoção lidas em gráficos públicos
e os pré-registros são evidências congeladas: a cadeia mostra que seus bytes conferem com os hashes gravados no selo,
não que correspondam às fontes; para isso servem os localizadores e os hashes de captura do registro.
O próprio registro de afirmações fica **fora** da cadeia: é regenerado a partir do registro
de trabalho de quem elaborou o estudo sempre que uma afirmação é adicionada ou corrigida, e seu dicionário contabiliza cada
transformação ([`data/claims-ledger.md`](data/claims-ledger.md)). As próprias fontes não são
redistribuídas ([`NOTICE`](NOTICE)).

## Integridade

```bash
python3 make_provenance.py --verify         # exit code = number of problems, at most 255 (0 = verified)
sha256sum -c runs/v0.1.0/sha256sums.txt     # no Python needed; macOS: shasum -a 256 -c
python3 code/provenance_chain.py selftest   # the chain tool's own known-answer tests
```

`--verify` exibe a raiz e a ponta da cadeia, também registradas em
[`runs/CHAIN.jsonl`](runs/CHAIN.jsonl); o manifesto não contém caminhos absolutos. Editar qualquer arquivo selado
rompe a cadeia; documentação e metadados ficam deliberadamente fora dela. O que a cadeia prova e
o que não prova (não é um carimbo de tempo) está em [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Estrutura

```text
code/                    model, simulations, estimates, figures, vendored provenance tool
scripts/make_figures.py  every figure, with the claim map in its docstring
tests/                   published numbers, locks, workflow-B family suites, theory tripwire,
                         hygiene, stage disjointness
configs/                 estimate inputs (FACT/SPEC/ASSUMPTION + locator), adoption counts, stages.json
data/prereg/             frozen pre-registrations (sanitized copies with an English note), analytic
                         tables
data/                    token-KAT and workflow-B grids, claims ledger and its English dictionary, and
                         PREREGISTRATION.md (index of the pre-registrations and their amendments)
docs/THEORY.md           closed-form model, proofs, exact scope, testing status, workflow-B checks
output/                  sealed outputs, results.json, tables, figures with JSON sidecar
output/replicated/       replication side (full run and, under output/smoke/, CI); never sealed, git-ignored
runs/                    manifest.json + sha256sums.txt per sealed run; CHAIN.jsonl
env.json                 genesis of the chain (the sealed environment)
run_all.py               single entry point: full run | --smoke | --publish
make_provenance.py       build the seal, or --verify it
```

## Autoria

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" alt="Codex Hash Research Laboratory" height="44">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[Página deste repositório](https://ulissesflores.com/repositorios/context-window-occupancy)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](http://lattes.cnpq.br/6905246706890561)

## Citação

A versão 0.1.0 foi lançada em 2026-09-28 e está arquivada no Zenodo. Cite o DOI do conceito (todas as versões)
[10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566), que sempre remete à versão mais recente; o DOI da
própria versão 0.1.0 é [10.5281/zenodo.23022567](https://doi.org/10.5281/zenodo.23022567).

```bibtex
@software{flores2026contextwindow,
  author  = {Flores, Carlos Ulisses},
  title   = {Context-Window Occupancy vs. Per-Token Separability: companion code,
             simulations and estimates},
  year    = {2026},
  version = {0.1.0},
  doi     = {10.5281/zenodo.23022566},
  url     = {https://github.com/ulissesflores/context-window-occupancy},
  note    = {Codex Hash Research Laboratory. Release v0.1.0, archived on Zenodo},
}
```

Metadados legíveis por máquina: [`CITATION.cff`](CITATION.cff) · [`codemeta.json`](codemeta.json) ·
[`.zenodo.json`](.zenodo.json).

## Licença

- **Código** (`code/`, `scripts/`, `tests/`, `assets/brand/*.py`, `run_all.py`, `make_provenance.py`) e `configs/stages.json`:
  [Apache-2.0](LICENSE).
- **Demais textos, figuras e dados** produzidos aqui: [CC BY 4.0](LICENSES/CC-BY-4.0.txt).
- As marcas do laboratório não são licenciadas.
- Fontes de terceiros não são redistribuídas; consulte [`NOTICE`](NOTICE).

## Figuras do artigo ↔ arquivos neste repositório

Todas as figuras são geradas em inglês por [`scripts/make_figures.py`](scripts/make_figures.py)
(`fig1`, `fig2`) e [`code/figure3.py`](code/figure3.py) (`fig3`); cada uma é novamente derivada por
`run_all.py` e comparada à cópia selada em `output/figures/` (para os arquivos PNG uma diferença gera apenas um aviso; os valores por trás da Figura 3 são comparados byte a byte).

| Figura | Arquivo | Gerado por | Números de origem | Verificado por |
|---|---|---|---|---|
| 1 — Adoção | `output/figures/fig1_adoption.png` | `scripts/make_figures.py` (chama `code/case_figures.py`) | `configs/adoption_counts.csv` | `tests/test_case_figures.py` |
| 2 — Arquitetura | `output/figures/fig2_architecture.png` | `scripts/make_figures.py` (chama `code/case_figures.py`) | `configs/estimates_inputs.json`, registro de afirmações | `tests/test_case_figures.py` |
| 3 — Replicação | `output/figures/fig3_replication.png`, `fig3_values.json` | `code/figure3.py` | `output/figures/fig3_values.json` | `tests/test_figure3.py` |

O mapa de afirmações no início de `scripts/make_figures.py` indica, por figura, o que cada elemento desenhado
sustenta e qual linha do registro ou entrada lhe dá respaldo. Este repositório distribui apenas os arquivos
PNG em inglês; não faz afirmações sobre nenhuma outra representação dos mesmos dados.

## Referências fundamentais

- Braithwaite, D. T., et al. (2025). *Your spending needs attention: Modeling financial habits with
  transformers* (arXiv:2507.23267). https://doi.org/10.48550/arXiv.2507.23267 — lido na versão 2,
  enviada em 2026-08-10 (arXiv:2507.23267v2); os números de página, seção e tabela referem-se a ela.
- Neyman, J., & Pearson, E. S. (1933). IX. On the problem of the most efficient tests of statistical
  hypotheses. *Philosophical Transactions of the Royal Society of London. Series A, Containing Papers
  of a Mathematical or Physical Character, 231*(694–706), 289–337.
  https://doi.org/10.1098/rsta.1933.0009
- Dantzig, G. B. (1957). Discrete-variable extremum problems. *Operations Research, 5*(2), 266–288.
  https://doi.org/10.1287/opre.5.2.266
- Vaswani, A., et al. (2017). Attention is all you need. *Advances in Neural Information Processing
  Systems, 30*.
  https://proceedings.neurips.cc/paper_files/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html
- Kaul, S., Yates, R., & Gruteser, M. (2012). Real-time status: How often should one update?
  *2012 Proceedings IEEE INFOCOM*, 2731–2735. https://doi.org/10.1109/INFCOM.2012.6195689

## Correções

As correções de afirmações congeladas ou seladas estão em [`ERRATA.md`](ERRATA.md).
