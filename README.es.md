<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img src="assets/brand/banner-es-light.svg" alt="Ocupación de la ventana de contexto: en 720 celdas sintéticas prerregistradas, el signo del cambio del AUC coincidió con la forma cerrada en 2.011 de las 2.011 comparaciones evaluadas (0 discordancias)">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

**En un modelo fluido gaussiano con un lector óptimo (supuestos (i)–(v)), cuando una ventana fija de
tokens ya está saturada antes de que llegue una nueva fuente de eventos, añadir una fuente con tasa de llegada positiva cuya
separabilidad por token `ρ_S = d_S²/k_S` sea inferior a la media ponderada por ocupación `ρ̄` reduce el límite
superior del AUC de cualquier lector de esa ventana.**

[![Code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.12-blue.svg)](.github/workflows/ci.yml)
[![Tests](https://img.shields.io/badge/tests-published_numbers_asserted-brightgreen.svg)](tests/test_paper_numbers.py)
[![Provenance](https://img.shields.io/badge/reproducible-SHA--256_chain-success.svg)](REPRODUCIBILITY.md)
[![Pre-registered](https://img.shields.io/badge/simulations-pre--registered-informational.svg)](data/prereg/)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18562/badge)](https://www.bestpractices.dev/projects/18562)

Última versión archivada `0.1.0`, 2026-09-28 (este árbol es la 0.1.1, no publicada) · [Versión en GitHub](https://github.com/ulissesflores/context-window-occupancy/releases/tag/v0.1.0) · DOI [10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566)

</div>

> [!IMPORTANT]
> **Hallazgo.** En una replicación sintética prerregistrada (720 celdas, `N = 200.000` usuarios por combinación
> y semilla, 5 semillas), el signo del cambio medio del AUC en las cinco semillas al añadir una fuente coincidió con la forma cerrada en todas
> las comparaciones evaluadas: **0 discordancias de 2.011** (otras 149 quedaron por debajo del efecto
> mínimo prerregistrado y fuera de la prueba de los signos; no se excluyó ninguna otra). Una prueba literal del presupuesto
> de tokens con coste heterogéneo por evento cumplió el criterio de signo en **8 de 8 celdas (40 de 40 signos a nivel de semilla, 0 empates)** y
> el criterio de nivel en **16 de 16 combinaciones** (desviación máxima de 0,0019 de AUC), incluido un
> par de régimen mixto en el que cambiar solo la tasa de la nueva fuente invierte el signo.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img src="assets/brand/cards-es-light.svg" alt="Cuatro hallazgos: 0 de las 2.011 comparaciones de signos evaluadas discrepan de la forma cerrada, 8 de 8 celdas de presupuesto de tokens coinciden en el signo, la desviación máxima del AUC es de 0,0019 y se estima que la codificación compacta permite multiplicar por 3,9 el número de transacciones por ventana de contexto">
</picture>
</p>

Este repositorio contiene el material complementario de un estudio de caso técnico sobre **nuFormer**, el modelo
fundacional de transacciones de Nubank descrito por Braithwaite et al. (2025,
[arXiv:2507.23267](https://arxiv.org/abs/2507.23267), consultado en la versión 2, presentada el 2026-08-10,
[arXiv:2507.23267v2](https://arxiv.org/abs/2507.23267v2)), y sobre la plataforma que lo rodea. Incluye el modelo en
forma cerrada, las seis simulaciones prerregistradas (una replicación del desplazamiento, una prueba literal
del presupuesto de tokens y cuatro familias de seguimiento), las estimaciones de orden de magnitud y el registro
de afirmaciones en que se basa el estudio de caso. El texto del estudio de caso no forma parte de este paquete.

## Aportaciones

1. **Una forma cerrada para una ventana fija de tokens.** Cuando la ventana está saturada, su separabilidad es
   `Δ² = K·Σ_s φ_s ρ_s`: la ventana asigna capacidad según la ocupación `φ_s = λ_s k_s / Σ_r λ_r k_r`,
   mientras que el valor procede de la separabilidad por token `ρ_s = d_s²/k_s`. De esta expresión y de la fórmula
   fluida general `h = min(T, K/Σλk)` se deducen un umbral de admisión en el régimen saturado
   (Corolario 1), un umbral inferior `θ·ρ̄` en el régimen mixto, con
   `θ = W_R·(T·W′ − K) / (K·λ_S k_S) ∈ [0, 1)`, donde `W_R = Σ_R λ_r k_r` es la tasa de llegada de tokens de
   la mezcla actual `R` y `W′` la misma tasa una vez añadida la nueva fuente `S` (Observación sobre el régimen
   mixto), la monotonía cuando no hay saturación ni siquiera con la nueva fuente (Corolario 3),
   la tokenización como medio de control del canal (Corolario 4) y la
   asignación óptima como problema de la mochila continua (Corolario 5). No hay novedades matemáticas: los resultados son
   la desigualdad de la fracción mediante, el lema de Neyman–Pearson y la regla de los cocientes de Dantzig aplicados a la
   composición de la entrada de un modelo fundacional transaccional. Enunciados, demostraciones y alcance exacto:
   [`docs/THEORY.md`](docs/THEORY.md).
2. **Seis simulaciones prerregistradas de las predicciones de signo**, cada una fijada, según su registro fechado, antes del código de la simulación
   ([`data/prereg/`](data/prereg/)): una replicación del desplazamiento con coste uniforme por evento, una prueba literal
   del presupuesto de tokens con coste heterogéneo por evento en la que cada celda refuta una regla ingenua identificada y
   cuatro familias de seguimiento (flujo de trabajo B) para los límites que esa prueba dejó abiertos y los dos
   corolarios que solo se habían estudiado analíticamente: el exponente de `d`, la ponderación por ocupación frente a la ponderación por tasa,
   la fusión de eventos y las cuotas ([`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks)).
3. **Estimaciones de orden de magnitud** de la capacidad de contexto, la inferencia por lotes, el ajuste fino, el preentrenamiento,
   el all-reduce de gradientes, el rendimiento por lotes y un escenario contrafactual de la vía síncrona, calculadas a partir de las
   cifras publicadas. Cada entrada del archivo de entradas lleva la etiqueta `FACT`, `SPEC` o `ASSUMPTION` y su localizador
   ([`configs/estimates_inputs.json`](configs/estimates_inputs.json)), y un registro de afirmaciones recoge
   las cifras y afirmaciones fácticas del estudio de caso con su fuente, su localizador, cómo se
   obtuvieron y, cuando existe, el código o la nota de comprobación ([`data/claims-ledger.md`](data/claims-ledger.md)).
   El registro no enumera todas las cifras de este repositorio: los ejemplos resueltos de
   [`docs/THEORY.md`](docs/THEORY.md) se recalculan en su prueba de detección de cambios, y las pruebas
   cotejan las cifras publicadas con las salidas selladas.
4. **Una cadena de procedencia SHA-256** que se recalcula a partir del disco y vincula el entorno, el código,
   los prerregistros y las entradas con las salidas.

## De un vistazo

| Elemento | Valor |
|---|---|
| Modelo | Atributo gaussiano por evento, lector óptimo basado en la razón de verosimilitudes, horizonte fluido `h = min(T, K/Σλk)`, supuestos (i)–(vi) en [`docs/THEORY.md`](docs/THEORY.md#notation) |
| Replicación del desplazamiento | 720 celdas, todas las combinaciones de las fuentes `A`, `B`, `C`, 5 semillas, `N = 200.000` usuarios por combinación y semilla, coste uniforme |
| KAT de tokens | 8 celdas (5 saturadas, 2 mixtas, 1 no saturada), `R` y `R ∪ S`, 5 semillas, `N = 100.000` usuarios por combinación y semilla, dos costes por evento |
| Estimaciones | capacidad de contexto, inferencia por lotes, ajuste fino, preentrenamiento, all-reduce, rendimiento por lotes, escenario contrafactual de la vía síncrona (`output/estimativas.json`, `output/tables/`) |
| Cifras publicadas | resultados de las simulaciones y estimaciones recopilados en [`output/results.json`](output/results.json) y comprobados en [`tests/test_paper_numbers.py`](tests/test_paper_numbers.py) |
| Sello | `environment -> code -> prereg -> data -> scores -> figures`, árboles de Merkle según RFC 6962 enlazados en una sola raíz |
| Entorno | sellado en CPython 3.14.7 ([`env.json`](env.json), [`requirements.lock`](requirements.lock), con un pillow más nuevo que el de la ejecución sellada, véase abajo), integración continua en Python 3.12 y 3.14 |

## Inicio rápido

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -r requirements.lock
python make_provenance.py --verify   # the committed seal recomputes from the files on disk
python run_all.py --smoke            # small N into output/smoke/ -> tests -> seal (what CI runs, ~4 min)
python run_all.py                    # full pre-registered run into output/replicated/, byte-compared (~15 min)
```

Final esperado de una ejecución en el entorno sellado (fuera de él, la ejecución completa puede terminar con código de error cuando solo cambian campos de versión o últimos dígitos):

```text
[OK] tests (…)
[OK] chain verified: root <sha256> · chain_head <sha256>
[OK] provenance verify (…)
run_all: GREEN
```

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="Grabación del terminal: make_provenance.py --verify muestra la raíz y la cabecera verificadas de la cadena y luego se supera la autoprueba de la herramienta de la cadena" width="820">
</picture>
</p>

Solo se ha medido `run_all: GREEN` de principio a fin, con cada `resumo.json` idéntico byte a byte a la copia sellada,
en CPython 3.14.7 con las versiones exactas de la ejecución sellada, que son las de [`requirements.lock`](requirements.lock) salvo pillow (12.3.0 entonces, 13.0.0 en el lock desde la 0.1.1; las tres figuras PNG salen idénticas byte a byte en CPython 3.14.10, [ADR 0006](docs/adr/0006-pillow-is-updated-the-sealed-numbers-do-not-depend-on-it.md)) (`env.json`
registra el entorno sellado). Fuera de esa combinación, cada `resumo.json` registra sus propias versiones de Python, numpy
y scipy, por lo que una discrepancia en ellas produce `DIFF` para ese resumen y para
[`results.json`](output/results.json) (que calcula el hash del resumen de la replicación) en lugar de `[SAME]`. Las
pruebas comprueban los resultados sellados, no los regenerados; esas diferencias deben leerse directamente. El contrato de los dos sellos, el tiempo medido de la ejecución completa y un diccionario en inglés de las claves portuguesas
fijadas en las salidas se encuentran en [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Resultados

### Replicación del desplazamiento (criterios de falsación prerregistrados)

| Criterio | Resultado |
|---|---|
| Q1 — con la ventana saturada y `d_C = 0`, el AUC disminuye estrictamente a medida que aumenta la tasa de `C` | 248 pares evaluados, 0 infracciones |
| Q2 — signo del cambio del AUC al añadir `C` (`A -> AC`, `B -> BC`, `AB -> ABC`) | 0 discordancias de 2.011 comparaciones evaluadas, 149 de las 2.160 comparaciones por debajo del efecto mínimo, ninguna otra excluida |
| Q3 — patrón registrado de seis condiciones, tomado de la Tabla 4 de Braithwaite et al. (2025); cuenta dos de las tres adiciones de `B` de la tabla | 410 de 720 celdas (forma cerrada: 407; 393 celdas cumplen también la tercera adición), concordancia celda por celda con la forma cerrada en 717 de 720 |
| Orden completo de esa tabla | 55 de 720 celdas (forma cerrada: 50) |

No falla ninguno de los tres criterios. Q3 es una afirmación de existencia en el espacio de parámetros del modelo,
no un ajuste a la tabla. Fuentes: [`output/replication/resumo.json`](output/replication/resumo.json)
y el prerregistro
[`data/prereg/01-displacement-replication.md`](data/prereg/01-displacement-replication.md).

<p align="center">
  <img src="output/figures/fig3_replication.png" alt="Figura 3: cambio del AUC al añadir la fuente C. Panel (a), régimen mixto, el signo se invierte en el punto de equilibrio analítico de cada contexto. Panel (b), régimen saturado, el signo no depende de la tasa de C" width="820">
</p>

**Figura 3.** Panel (a), régimen mixto (sin saturación en ausencia de `C` y con saturación en su presencia): el signo del efecto de
añadir `C` se invierte en el punto de equilibrio de cada contexto calculado en forma cerrada, inferior al umbral del Corolario 1.
Panel (b), con saturación tanto en presencia como en ausencia de `C`: la tasa de `C` determina la magnitud, nunca el
signo. Las curvas son la predicción en forma cerrada con los recuentos esperados y los puntos son las medias de 5 semillas.
Los puntos, los puntos de equilibrio y los parámetros representados están en [`output/figures/fig3_values.json`](output/figures/fig3_values.json) (las curvas continuas las dibuja `code/figure3.py` a partir de la forma cerrada).
Los valores de equilibrio se deducen en [`docs/THEORY.md`](docs/THEORY.md#mixed-regime).

### KAT de tokens (coste heterogéneo por evento, presupuesto literal de tokens)

| Criterio | Resultado |
|---|---|
| KT-S — signo del cambio del AUC por celda | coinciden 8 de 8 celdas, 40 de 40 signos a nivel de semilla, 0 empates, 0 discordancias |
| KT-N — nivel del AUC dentro de la tolerancia respecto de la forma fluida | 16 de 16 combinaciones, 0 excesos, desviación absoluta máxima de 0,0019 de AUC |

Celdas: `S1a`, `S1b`, `S2a`, `S2b`, `S3` saturadas, `MIX1`, `MIX2` mixtas, `N1` no saturada. El
resultado que respalda el resumen sellado, con la redacción fijada en la desviación fechada
[`data/prereg/04-token-kat-deviations-b.md`](data/prereg/04-token-kat-deviations-b.md), es el siguiente: con la
ventana ya saturada antes de incorporar la nueva fuente y con coste heterogéneo `k_s`, la
separabilidad pertinente es `ρ_s = d_s²/k_s`, comparada con la media ponderada por ocupación. En el régimen mixto el
umbral baja a `θ·ρ̄`. Si no hay saturación ni siquiera con la nueva fuente, cualquier fuente que llegue con `d_S > 0`
ayuda. `MIX1` mejora con todas las semillas y `MIX2`, con las mismas fuentes y cambiando solo la tasa de `S`,
empeora con todas las semillas. Fuente: [`output/kat_token/resumo.json`](output/kat_token/resumo.json).

### Estimaciones de orden de magnitud

| Magnitud | Valor |
|---|---|
| Transacciones por ventana de contexto, codificación compacta frente a texto plano | ≈146 frente a ≈37 (razón 3,9) |
| Inferencia diaria por lotes según lo publicado: usuarios por segundo de A100, utilización implícita de la A100 | 92,6 y 0,462 (0,24–0,48 en el intervalo publicado de nodos L4) |
| Ejecución de ajuste fino según lo publicado: utilización implícita de la A100 (cota superior: cada fila llena la ventana) | de 0,364 (estilo LoRA, `4N` FLOPs por token) a 0,545 (completo, `6N`) |
| Cómputo de preentrenamiento (`C ≈ 6ND`) y horas de GPU H100 con una utilización supuesta | 9,9 × 10²⁰ FLOPs, 695,1 horas de GPU |
| Gradiente BF16 por paso del optimizador y tiempo de cómputo por paso (configuración supuesta) | 660 MB y 328 ms |
| Caudal medio de identificadores de tokens hacia las GPU en el lote diario | 0,36 Gb/s |
| Escenario contrafactual del modelo en la vía síncrona de pagos | ≈5 ms de latencia mínima de cómputo (0,7% del SLA de pagos), ≈14 A100 a la tasa publicada de detección de fraude de 2.800 transacciones por segundo que llegan al modelo antes del filtrado previo a la política, ≈0,1 después (20 por segundo), al 100% del pico de BF16 denso y para una ventana completa: una cifra idealizada, no una cota estricta: es una cota inferior de latencia solo para el recuento de FLOP de `code/estimates.py` (la convención de Kaplan et al.), y el pico es inalcanzable |

Tiempo de comunicación por paso del optimizador, por enlace: all-reduce de gradientes con DDP, y FSDP modelado como 1,5 veces ese tráfico
([`output/tables/enlaces_allreduce.csv`](output/tables/enlaces_allreduce.csv)):

| Enlace | DDP (ms) | FSDP (ms) | DDP / cómputo |
|---|---|---|---|
| NVLink 3 (A100, dentro del nodo) | 4,3 | 6,5 | 0,013 |
| NVLink 4 (H100, dentro del nodo) | 2,9 | 4,3 | 0,009 |
| InfiniBand NDR 400 Gb/s | 26,0 | 39,0 | 0,079 |
| Ethernet RoCE 200 Gb/s | 52,0 | 78,0 | 0,158 |
| Ethernet 100 Gb/s | 104,0 | 155,9 | 0,317 |
| Ethernet 25 Gb/s | 415,8 | 623,7 | 1,268 |

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img src="assets/brand/chart-es-light.svg" alt="Tiempo de all-reduce de DDP dividido por el tiempo de cómputo por paso según el enlace: 0,013 y 0,009 en NVLink, 0,079 en InfiniBand NDR 400 Gb/s, 0,158, 0,317 y 1,268 en Ethernet a 200, 100 y 25 Gb/s" width="820">
</picture>
</p>

Cola de la distribución en fan-out: probabilidad de que al menos uno de `n` servicios independientes supere su propio p99, cada uno con probabilidad de exactamente el 1 %
([`output/tables/fanout_cauda.csv`](output/tables/fanout_cauda.csv)):

| Servicios `n` | 1 | 5 | 10 | 20 |
|---|---|---|---|---|
| P(al menos uno por encima de su p99) | 0,0100 | 0,0490 | 0,0956 | 0,1821 |

### Figuras del estudio de caso

<p align="center">
  <img src="output/figures/fig1_adoption.png" alt="Figura 1: recuentos mensuales de septiembre de 2024 a abril de 2025. Panel (a), adopción por caso de uso, panel (b), fuentes de datos secuenciales" width="820">
</p>

**Figura 1** ([`output/figures/fig1_adoption.png`](output/figures/fig1_adoption.png)). Adopción de
la plataforma de modelos fundacionales durante sus primeros ocho meses: (a) casos de uso (problemas integrados,
modelos de referencia replicados, modelos alternativos construidos, modelos en producción), (b) fuentes de datos secuenciales
(incorporadas, modeladas, convertidas en productos). Los recuentos ([`configs/adoption_counts.csv`](configs/adoption_counts.csv),
verificados por [`tests/test_case_figures.py`](tests/test_case_figures.py)) se representan de nuevo en inglés a partir de
los dos gráficos de barras de Udagawa (2025), *Building foundation models into Nubank's AI platform*,
https://building.nu.com/foundation-models-ai-nubank-transformation/, consultados en la captura de Wayback Machine
número 20250613214328
(https://web.archive.org/web/20250613214328/https://building.nubank.com/foundation-models-ai-nubank-transformation/).
SHA-256 de las imágenes de los dos gráficos tal como se obtuvieron de esa captura: adopción,
`18c49a7b4054fc39110d77b73cb29d8133cc719e8833452bb95d1460712f3652`, fuentes de datos secuenciales,
`3c4c8018fc330f4c48ab74b4b422ede12cf0a5277d492136cd9290416ee00c67` (filas del registro `case-fig-adocao`
y `case-fig-fontes`). Los gráficos originales no se redistribuyen ([`NOTICE`](NOTICE)).

<p align="center">
  <img src="output/figures/fig2_architecture.png" alt="Figura 2: síntesis de la plataforma de elaboración propia como un flujo en tres filas de recuadros (entrenamiento y datos, servicio por lotes y monitorización, vía síncrona), con los planos de red denominados según su función (entrenamiento, por lotes, síncrono) y un recuadro de herramientas que enumera los dos paneles de herramientas del diagrama del caso. Las flechas y el recuadro de trazo discontinuo indican enlaces y componentes que no se describen en las fuentes" width="820">
</p>

**Figura 2** ([`output/figures/fig2_architecture.png`](output/figures/fig2_architecture.png)). Reconstrucción
ilustrativa de la plataforma de elaboración propia a partir de fuentes públicas distintas, representada como un flujo con tres planos de red denominados según su función:
entrenamiento (la red de interconexión de entrenamiento), por lotes (el caudal de datos por lotes) y síncrono (la vía
síncrona). Las cantidades de los recuadros son entradas de
[`configs/estimates_inputs.json`](configs/estimates_inputs.json), salvo el rango de LoRA, que corresponde a la
fila del registro `ARX-lora_rank`. Las fuentes no describen los enlaces ni el recuadro de trazo discontinuo: el
enlace de puntuaciones precalculadas es una inferencia propia, el enlace Kafka (CDC) -> Model Server es una
reconstrucción que combina dos publicaciones, ninguna de las cuales conecta ambos componentes (fila del registro
`INF-caminho-online-recon`), y la entrada aplicación del cliente -> API es una reconstrucción propia.
La monitorización (deriva de los campos y del comportamiento, registros comparados con capturas históricas) y el
entrenamiento en clústeres de GPU H100 o H200 siguen la prepublicación de nuFormer. "Raw Data Store", "Open
Finance", "Bureau Data", "Model Catalog" y "Reporting Tool" solo aparecen en diagramas del caso,
cada uno con una fila en el registro con el hash de la captura de su diagrama. El recuadro de herramientas enumera los paneles "Internal Tools"
y "OSS Tools" del diagrama del caso sin asignar funciones a las herramientas, al igual que el diagrama.
Cada texto representado tiene una entrada con su fuente en [`tests/test_case_figures.py`](tests/test_case_figures.py).
Mapa de afirmaciones de cada figura: [`scripts/make_figures.py`](scripts/make_figures.py).

### Comprobaciones mediante simulaciones prerregistradas (flujo de trabajo B)

Cuatro familias adicionales de simulaciones literales del presupuesto de tokens abordan los límites abiertos del KAT de tokens
y los dos corolarios que solo se habían estudiado analíticamente. Cada familia se fijó, según su registro fechado, antes del código de la simulación, con su
propia cuadrícula y tabla analítica y una secuencia aleatoria declarada; cuatro celdas de cuotas reutilizan a propósito la secuencia del KAT de tokens ([`data/prereg/`](data/prereg/), enmiendas en
[`data/PREREGISTRATION.md`](data/PREREGISTRATION.md)), y cada una superó la evaluación prerregistrada.
Con el generador fijado y el lector oráculo, las formas cerradas del modelo son identidades algebraicas (el orden por cuotas del Corolario 5 lo es solo para la relajación continua), por lo que superar la prueba significa «comprobado mediante simulación literal», nunca «medido»: las familias ponen a prueba la
aproximación fluida y la implementación literal.

| Familia | Resultado |
|---|---|
| EXP — exponente de d en la separabilidad por token | 6 de 6 celdas coinciden en el signo (30 de 30 signos a nivel de semilla, 0 empates, 0 discordancias), nivel de la diferencia dentro de la tolerancia prefijada en 6 de 6 |
| OCC — ponderación por ocupación frente a ponderación por tasa | coinciden 10 de 10 celdas de evaluación (50 de 50 signos a nivel de semilla, 0 empates, 0 discordancias), nivel dentro de la tolerancia en 20 de 20 combinaciones, coinciden 2 de 2 celdas de umbral, excluidas de la evaluación |
| CMP — fusión de eventos | coinciden 28 de 28 contrastes con signo (140 de 140 signos a nivel de semilla, 0 empates, 0 discordancias), contraste nulo (exacto en el modelo fluido) dentro de su tolerancia, nivel dentro de la tolerancia en 24 de 24 combinaciones |
| C5 — cuotas frente al corte por recencia | anclajes 10 de 10, signo 13 de 13 comparaciones estrictas, 0 empates, magnitud 19 de 19 dentro de la tolerancia prefijada, 0 sin potencia, nivel 30 de 30, se superan la subprueba de la Consecuencia y la prueba del límite de decaimiento |

EXP comprueba el cálculo por token frente a las reglas heurísticas lineal y cúbica (Corolario 1 con
`ρ_s = d_s²/k_s`), OCC, la ponderación por ocupación de la media `ρ̄` en ambas direcciones, CMP, la
fusión de eventos (Corolario 4(b)), y C5, las cuotas adaptativas por fuente ordenadas por `ρ_s` frente al corte por recencia
(Corolario 5). Las afirmaciones justificadas, cada una con la condición sobre su régimen, tablas de resumen y lo que
cada familia no puede establecer figuran en
[`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks); los resultados por celda están en las salidas:
[`output/exponent/resumo.json`](output/exponent/resumo.json),
[`output/occupancy/resumo.json`](output/occupancy/resumo.json),
[`output/fusion/resumo.json`](output/fusion/resumo.json) y
[`output/quotas/resumo.json`](output/quotas/resumo.json), recopiladas en
[`output/results.json`](output/results.json).

## Qué se afirma y qué no

**Se afirma.** Bajo el modelo y los supuestos (i)–(v), se sostienen las formas cerradas de
[`docs/THEORY.md`](docs/THEORY.md): la Proposición 1, el Corolario 1, la Observación sobre el régimen mixto y el
Corolario 3, cada uno con la demostración que allí se ofrece, el Corolario 2, el Corolario 4 y la Consecuencia como interpretaciones
directas de esas formas cerradas, justificadas donde se enuncian, sin una demostración aparte, y el
Corolario 5 como aplicación de la regla de los cocientes de Dantzig para la mochila continua (Dantzig, 1957),
que el documento cita sin demostrarla. En las cuadrículas prerregistradas, las simulaciones
literales siguen las predicciones de signo de esas formas cerradas, con los recuentos anteriores. Las estimaciones
se deducen de las entradas etiquetadas (hecho de una fuente, valor de una ficha técnica del proveedor o supuesto) y de las condiciones fijadas en `code/estimates.py`. En el entorno sellado, todas las salidas de datos (celdas, resúmenes, tablas, resultados) se regeneran byte a byte. También se comparan las tres figuras PNG, pero una diferencia en ellas solo genera una advertencia.

**No se afirma.** No se afirma nada sobre el cambio del AUC de ningún modelo entrenado concreto, incluido nuFormer: la
teoría acota el **límite superior** de cualquier lector de la misma ventana observable, y un modelo aprendido
puede quedar por debajo de él. No se replica nuFormer: las simulaciones son sintéticas e ilustrativas, en
órdenes de magnitud. Los valores reales de `ρ_s` por fuente no son identificables a partir de datos públicos
(supuesto (vi)). Las simulaciones no pueden refutar el álgebra de las formas cerradas. Ponen a prueba la
aproximación fluida y la implementación y no miden ningún exponente, peso, factor ni orden
de políticas. Límites del KAT de tokens, expuestos en [`docs/THEORY.md`](docs/THEORY.md#testing-status):
no distingue el exponente de `d` cuando se aplica el Corolario 1 sin comprobar el régimen
(con la fórmula fluida general, la celda mixta `MIX2` sí lo distingue, una interpretación a posteriori de una sola celda que
no se prerregistró). La familia EXP prerregistrada del flujo de trabajo B lo comprueba después en celdas diseñadas
para contrastarlo con las reglas lineal y cúbica, una comprobación del proceso de ejecución y no del exponente en sí. La
comparación de la ocupación con la tasa, que se basaba en una única celda (`S3`), se comprueba mediante simulación
literal en una familia prerregistrada de celdas en ambas direcciones (OCC). El Corolario 4(b) (CMP, fusión de
eventos) y el Corolario 5 (C5, cuotas adaptativas por fuente) se comprueban mediante simulación literal, cada uno
con su condición de régimen ([`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks)).

Las formas cerradas son afirmaciones sobre el modelo fluido, en el que el contenido de la ventana es determinista. Con recuentos aleatorios de eventos, el AUC de una ventana literal es una esperanza sobre las historias de ambas clases y puede diferir del valor fluido, de modo que las simulaciones muestran que el signo y el nivel coinciden en las cuadrículas prerregistradas, no que una forma cerrada sea válida para toda ventana literal.

El Corolario 5 es un enunciado sobre la mochila continua: con eventos enteros de tamaño desigual, una cuota ordenada por densidad puede dar un resultado inferior al del corte por recencia en casos concretos (una fuente con menos eventos, pero más densos, puede dejar parte del presupuesto sin usar), y una de las cuadrículas prerregistradas lo muestra: en la celda de equivalencia NUL1 (`ρ` igual; sus comparaciones cuentan en el veredicto) aproximadamente una historia de cada cinco tiene menos separabilidad con las cuotas que con la recencia, aunque la AUC media queda dentro de la tolerancia registrada de la predicción; en las cuatro celdas con `ρ` desigual y sin decaimiento (KNP1 a KNP3 y FIX1) no ocurre en ninguna historia muestreada, y en DEC1, donde la separabilidad decae con la edad, las cuotas ordenadas por densidad nominal pierden frente a la recencia en las 500.000 (`tests/test_quota_dominance.py` calcula estos recuentos). Las comparaciones por debajo del efecto mínimo quedan fuera de la prueba de los signos por diseño. Aquí no se afirma que sus signos coincidan. La tasa
a la que se invierte el signo en el régimen mixto está localizada por simulación solo dentro de un intervalo (`λ_S` entre 0,6 y 6,0).

Las estimaciones no son mediciones de la infraestructura de empresa
alguna: dependen de las entradas etiquetadas como `ASSUMPTION` en [`configs/estimates_inputs.json`](configs/estimates_inputs.json) y de condiciones fijadas en `code/estimates.py` (GPU por nodo, longitud media de la ventana, número de pasadas sobre los datos y convención de FLOP; véase [ADR 0004](docs/adr/0004-readme-and-brand-assets-outside-the-seal.md)), idealizan el hardware (pico denso, ventana completa, sin caché) y las cifras de utilización y latencia son idealizaciones bajo esas condiciones (la fila que es una cota lo dice), no afirmaciones sobre un sistema real. En la tabla de all-reduce el tiempo de cada enlace se divide por el mismo tiempo de cómputo por paso, por lo que se trata de un análisis de sensibilidad al ancho de banda y no de un modelo de un clúster concreto. Los trabajos de seguimiento se enumeran en [`ROADMAP.md`](ROADMAP.md).

**Material fijado.** Los prerregistros son documentos fijados archivados con los resultados: el sello los vincula a las salidas, pero no es una marca de tiempo, y este repositorio no puede mostrar cuándo se escribió cada uno en relación con el código que describe. Esas fechas se basan en la declaración del autor. Las entradas transcritas de las fuentes, los recuentos de adopción leídos en gráficos públicos
y los prerregistros son evidencias fijadas: la cadena muestra que sus bytes coinciden con los hashes registrados en el sello,
no que coincidan con sus fuentes. Para eso sirven los localizadores y los hashes de las capturas
del registro. El propio registro de afirmaciones queda **fuera** de la cadena: se regenera a partir del
registro de trabajo del estudio cada vez que se añade o corrige una afirmación y su diccionario contabiliza cada
transformación ([`data/claims-ledger.md`](data/claims-ledger.md)). Las fuentes originales no se
redistribuyen ([`NOTICE`](NOTICE)).

## Integridad

```bash
python3 make_provenance.py --verify         # exit code = number of problems, at most 255 (0 = verified)
sha256sum -c runs/v0.1.0/sha256sums.txt     # no Python needed; macOS: shasum -a 256 -c
python3 code/provenance_chain.py selftest   # the chain tool's own known-answer tests
```

`--verify` muestra la raíz y la cabecera de la cadena, que también se registran en
[`runs/CHAIN.jsonl`](runs/CHAIN.jsonl). El manifiesto no contiene ninguna ruta absoluta. Editar cualquier archivo sellado
rompe la cadena. La documentación y los metadatos quedan deliberadamente fuera de ella. Lo que la cadena demuestra y
lo que no demuestra (no es una marca de tiempo) se explica en [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Estructura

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

## Autoría

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" alt="Codex Hash Research Laboratory" height="44">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[Página de este repositorio](https://ulissesflores.com/es/repositorios/context-window-occupancy)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](http://lattes.cnpq.br/6905246706890561)

## Cita

La versión 0.1.0 se publicó el 2026-09-28 y está archivada en Zenodo. Cite el DOI del concepto (todas las versiones)
[10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566), que siempre remite a la última versión. El DOI de la
versión 0.1.0 en sí es [10.5281/zenodo.23022567](https://doi.org/10.5281/zenodo.23022567).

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

Metadatos legibles por máquina: [`CITATION.cff`](CITATION.cff) · [`codemeta.json`](codemeta.json) ·
[`.zenodo.json`](.zenodo.json).

## Licencia

- **Código** (`code/`, `scripts/`, `tests/`, `assets/brand/*.py`, `run_all.py`, `make_provenance.py`) y `configs/stages.json`:
  [Apache-2.0](LICENSE).
- **Los demás textos, figuras y datos** creados aquí: [CC BY 4.0](LICENSES/CC-BY-4.0.txt).
- Las marcas del laboratorio no se licencian.
- No se redistribuyen fuentes de terceros. Véase [`NOTICE`](NOTICE).

## Figuras del artículo ↔ archivos de este repositorio

Todas las figuras se generan en inglés mediante [`scripts/make_figures.py`](scripts/make_figures.py)
(`fig1`, `fig2`) y [`code/figure3.py`](code/figure3.py) (`fig3`). Cada una se vuelve a generar mediante
`run_all.py` y se compara con la copia sellada en `output/figures/` (para los archivos PNG una diferencia solo genera una advertencia, mientras que los valores de la Figura 3 se comparan byte a byte).

| Figura | Archivo | Generación | Cifras de origen | Verificación |
|---|---|---|---|---|
| 1 — Adopción | `output/figures/fig1_adoption.png` | `scripts/make_figures.py` (llama a `code/case_figures.py`) | `configs/adoption_counts.csv` | `tests/test_case_figures.py` |
| 2 — Arquitectura | `output/figures/fig2_architecture.png` | `scripts/make_figures.py` (llama a `code/case_figures.py`) | `configs/estimates_inputs.json`, registro de afirmaciones | `tests/test_case_figures.py` |
| 3 — Replicación | `output/figures/fig3_replication.png`, `fig3_values.json` | `code/figure3.py` | `output/figures/fig3_values.json` | `tests/test_figure3.py` |

El mapa de afirmaciones al principio de `scripts/make_figures.py` indica, para cada figura, qué respalda cada elemento
representado y qué fila del registro o entrada lo fundamenta. Este repositorio solo incluye los archivos
PNG en inglés y no hace ninguna afirmación sobre otras representaciones de los mismos datos.

## Referencias principales

- Braithwaite, D. T., et al. (2025). *Your spending needs attention: Modeling financial habits with
  transformers* (arXiv:2507.23267). https://doi.org/10.48550/arXiv.2507.23267 — leído en la versión 2,
  enviada el 2026-08-10 (arXiv:2507.23267v2); los números de página, sección y tabla se refieren a ella.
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

## Correcciones

Las correcciones de afirmaciones fijadas o selladas están en [`ERRATA.md`](ERRATA.md).
