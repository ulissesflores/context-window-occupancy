<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img src="assets/brand/banner-it-light.svg" alt="Occupazione della finestra di contesto: in 720 celle sintetiche preregistrate, il segno della variazione dell’AUC ha seguito la forma chiusa in 2.011 dei 2.011 confronti esaminati (0 discordanti)">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

**In un modello gaussiano fluido con lettore ottimale (ipotesi (i)–(v)), quando una finestra
di token di dimensione fissa è già satura prima dell’arrivo di una nuova fonte di eventi, aggiungere
una fonte con tasso di arrivo positivo e separabilità per token `ρ_S = d_S²/k_S` inferiore alla media ponderata per l’occupazione `ρ̄`
abbassa il limite superiore dell’AUC di qualsiasi lettore di quella finestra.**

[![Code: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![Python](https://img.shields.io/badge/python-%E2%89%A53.12-blue.svg)](.github/workflows/ci.yml)
[![Tests](https://img.shields.io/badge/tests-published_numbers_asserted-brightgreen.svg)](tests/test_paper_numbers.py)
[![Provenance](https://img.shields.io/badge/reproducible-SHA--256_chain-success.svg)](REPRODUCIBILITY.md)
[![Pre-registered](https://img.shields.io/badge/simulations-pre--registered-informational.svg)](data/prereg/)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18562/badge)](https://www.bestpractices.dev/projects/18562)

Ultima versione archiviata `0.1.0`, 2026-09-28 (questo albero è la 0.1.1, non pubblicata) · [Versione su GitHub](https://github.com/ulissesflores/context-window-occupancy/releases/tag/v0.1.0) · DOI [10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566)

</div>

> [!IMPORTANT]
> **Risultato.** In una replica sintetica preregistrata (720 celle, `N = 200.000` utenti per combinazione
> e seme, 5 semi), il segno della variazione media dell’AUC sui cinque semi all’aggiunta di una fonte ha seguito la forma chiusa
> in ogni confronto esaminato: **0 discordanti su 2.011** (altri 149 erano sotto la soglia minima
> di effetto preregistrata e sono rimasti esclusi dal test del segno; nessun altro è stato escluso). Un test con budget
> di token applicato alla lettera e costo eterogeneo degli eventi ha soddisfatto il criterio del segno
> in **8 celle su 8 (40 segni su 40 a livello di seme, 0 parità)** e quello del livello in **16 combinazioni su 16**
> (scarto massimo di 0,0019 di AUC), inclusa una coppia in regime misto in cui basta variare il tasso della nuova fonte per invertire il segno.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img src="assets/brand/cards-it-light.svg" alt="Quattro risultati: 0 confronti di segno su 2.011 esaminati discordanti dalla forma chiusa, 8 celle su 8 con budget di token concordano nel segno, scarto massimo dell’AUC di 0,0019, stima di 3,9 volte il numero di transazioni per finestra di contesto con codifica compatta">
</picture>
</p>

Questo repository accompagna uno studio di caso tecnico su **nuFormer**, il modello fondazionale
per le transazioni di Nubank descritto da Braithwaite et al. (2025,
[arXiv:2507.23267](https://arxiv.org/abs/2507.23267), consultato nella versione 2, presentata il 2026-08-10,
[arXiv:2507.23267v2](https://arxiv.org/abs/2507.23267v2)), e sulla piattaforma che lo circonda. Include il modello
in forma chiusa, le sei simulazioni preregistrate (una replica dello spostamento, un test con
budget di token applicato alla lettera e quattro famiglie di approfondimento), le stime degli ordini di grandezza
e il registro delle affermazioni su cui si basa lo studio. Il testo dello studio non fa parte del pacchetto.

## Contributi

1. **Una forma chiusa per una finestra di token di dimensione fissa.** Quando la finestra è satura, la sua separabilità è
   `Δ² = K·Σ_s φ_s ρ_s`: la finestra distribuisce la capacità in base all’occupazione `φ_s = λ_s k_s / Σ_r λ_r k_r`,
   mentre il valore deriva dalla separabilità per token `ρ_s = d_s²/k_s`. Da questa espressione e dalla formula
   fluida generale `h = min(T, K/Σλk)` discendono una soglia di ammissione in regime saturo
   (Corollario 1), una soglia più bassa `θ·ρ̄` in regime misto, con
   `θ = W_R·(T·W′ − K) / (K·λ_S k_S) ∈ [0, 1)`, dove `W_R = Σ_R λ_r k_r` è il tasso di arrivo dei token della miscela
   corrente `R` e `W′` lo stesso tasso dopo l’aggiunta della nuova fonte `S` (Osservazione
   sul regime misto), la monotonicità in assenza di saturazione anche con la nuova fonte (Corollario 3),
   la tokenizzazione come leva sul canale (Corollario 4) e l’allocazione ottimale
   come problema dello zaino continuo (Corollario 5). Non c’è matematica nuova: i risultati derivano
   dalla disuguaglianza della frazione mediante, dal lemma di Neyman–Pearson e dalla regola del rapporto di Dantzig
   applicati alla composizione dell’input di un modello fondazionale per le transazioni. Enunciati, dimostrazioni e ambito preciso:
   [`docs/THEORY.md`](docs/THEORY.md).
2. **Sei simulazioni preregistrate delle previsioni del segno**, ciascuna fissata, secondo la sua registrazione datata, prima del codice della simulazione
   ([`data/prereg/`](data/prereg/)): una replica dello spostamento con costo uniforme degli eventi, un test con budget
   di token applicato alla lettera e costo eterogeneo degli eventi in cui ogni cella confuta una specifica regola ingenua e
   quattro famiglie di approfondimento (flusso di lavoro B) per i limiti lasciati aperti dal test e per i due
   corollari che erano solo analitici: l’esponente di `d`, la ponderazione per occupazione rispetto a quella per tasso,
   la fusione degli eventi e le quote ([`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks)).
3. **Stime degli ordini di grandezza** di capacità di contesto, inferenza in batch, fine-tuning, preaddestramento,
   all-reduce dei gradienti, throughput in batch e uno scenario controfattuale sul percorso sincrono, calcolate
   dai dati pubblicati. Ogni input del file degli input è contrassegnato come `FACT`, `SPEC` o `ASSUMPTION` con il relativo riferimento puntuale
   ([`configs/estimates_inputs.json`](configs/estimates_inputs.json)) e un registro delle affermazioni riporta
   i numeri e le affermazioni fattuali dello studio con la fonte, il riferimento puntuale, il metodo
   con cui sono stati ottenuti e, se disponibile, il codice o la nota di verifica ([`data/claims-ledger.md`](data/claims-ledger.md)).
   Il registro non elenca tutti i numeri del repository: gli esempi svolti di
   [`docs/THEORY.md`](docs/THEORY.md) sono ricalcolati dal relativo test di controllo e i test
   confrontano i numeri pubblicati con gli output sigillati.
4. **Una catena di provenienza SHA-256** ricalcolabile dai file su disco che lega ambiente, codice,
   preregistrazioni e input agli output.

## In breve

| Voce | Valore |
|---|---|
| Modello | Attributo gaussiano per evento, lettore ottimale basato sul rapporto di verosimiglianza, orizzonte fluido `h = min(T, K/Σλk)`, ipotesi (i)–(vi) in [`docs/THEORY.md`](docs/THEORY.md#notation) |
| Replica dello spostamento | 720 celle, ogni combinazione delle fonti `A`, `B`, `C`, 5 semi, `N = 200.000` utenti per combinazione e seme, costo uniforme |
| KAT dei token | 8 celle (5 sature, 2 miste, 1 non satura), `R` e `R ∪ S`, 5 semi, `N = 100.000` utenti per combinazione e seme, due costi degli eventi |
| Stime | capacità di contesto, inferenza in batch, fine-tuning, preaddestramento, all-reduce, throughput in batch, scenario controfattuale sul percorso sincrono (`output/estimativas.json`, `output/tables/`) |
| Numeri pubblicati | risultati delle simulazioni e stime aggregati in [`output/results.json`](output/results.json) e verificati in [`tests/test_paper_numbers.py`](tests/test_paper_numbers.py) |
| Sigillo | `environment -> code -> prereg -> data -> scores -> figures`, alberi di Merkle RFC 6962 collegati in un’unica radice |
| Ambiente | sigillato su CPython 3.14.7 ([`env.json`](env.json), [`requirements.lock`](requirements.lock), con un pillow più nuovo di quello dell'esecuzione sigillata, vedi sotto), integrazione continua su Python 3.12 e 3.14 |

## Avvio rapido

```bash
python3 -m venv .venv && source .venv/bin/activate
python -m pip install -r requirements.lock
python make_provenance.py --verify   # the committed seal recomputes from the files on disk
python run_all.py --smoke            # small N into output/smoke/ -> tests -> seal (what CI runs, ~4 min)
python run_all.py                    # full pre-registered run into output/replicated/, byte-compared (~15 min)
```

Parte finale prevista per un’esecuzione nell’ambiente sigillato (altrove l’esecuzione completa può terminare con un codice di errore quando cambiano solo campi di versione o ultime cifre):

```text
[OK] tests (…)
[OK] chain verified: root <sha256> · chain_head <sha256>
[OK] provenance verify (…)
run_all: GREEN
```

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="Registrazione del terminale: make_provenance.py --verify stampa la radice e la testa verificate della catena, poi l’autotest dello strumento della catena ha esito positivo" width="820">
</picture>
</p>

Il risultato `run_all: GREEN` da un estremo all’altro, con ogni `resumo.json` identico byte per byte alla copia sigillata,
è stato misurato solo su CPython 3.14.7 con le versioni esatte dell'esecuzione sigillata, che sono quelle di [`requirements.lock`](requirements.lock) tranne pillow (12.3.0 allora, 13.0.0 nel lock dalla 0.1.1; le tre figure PNG escono identiche byte per byte su CPython 3.14.10, [ADR 0006](docs/adr/0006-pillow-is-updated-the-sealed-numbers-do-not-depend-on-it.md)) (`env.json`
registra l’ambiente sigillato). Al di fuori di questa combinazione, ogni `resumo.json` registra le proprie versioni di Python, numpy
e scipy, quindi una discrepanza tra queste produce `DIFF` per quel riepilogo e per
[`results.json`](output/results.json) (che calcola l’hash del riepilogo della replica) anziché `[SAME]`. I test
verificano i risultati sigillati, non quelli rigenerati; quelle differenze vanno lette direttamente. Il contratto dei due sigilli, il tempo misurato dell’esecuzione completa e un dizionario inglese delle chiavi portoghesi
fissate negli output si trovano in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Risultati

### Replica dello spostamento (criteri di falsificazione preregistrati)

| Criterio | Risultato |
|---|---|
| Q1 — con finestra satura e `d_C = 0`, l’AUC decresce strettamente all’aumentare del tasso di `C` | 248 coppie esaminate, 0 violazioni |
| Q2 — segno della variazione dell’AUC all’aggiunta di `C` (`A -> AC`, `B -> BC`, `AB -> ABC`) | 0 discordanti su 2.011 esaminati, 149 dei 2.160 confronti sotto la soglia minima di effetto, nessun altro escluso |
| Q3 — schema registrato di sei condizioni, tratto dalla Tabella 4 di Braithwaite et al. (2025); conta due delle tre aggiunte di `B` della tabella | 410 celle su 720 (forma chiusa: 407; 393 celle soddisfano anche la terza aggiunta), concordanza cella per cella con la forma chiusa in 717 su 720 |
| Ordinamento completo di quella tabella | 55 celle su 720 (forma chiusa: 50) |

Nessuno dei tre criteri fallisce. Q3 è un enunciato di esistenza nello spazio dei parametri del modello,
non un adattamento alla tabella. Fonti: [`output/replication/resumo.json`](output/replication/resumo.json)
e la preregistrazione
[`data/prereg/01-displacement-replication.md`](data/prereg/01-displacement-replication.md).

<p align="center">
  <img src="output/figures/fig3_replication.png" alt="Figura 3: variazione dell’AUC con l’aggiunta della fonte C, pannello (a) regime misto, il segno cambia al punto di pareggio analitico di ogni contesto, pannello (b) regime saturo, il segno non dipende dal tasso di C" width="820">
</p>

**Figura 3.** Pannello (a), regime misto (non saturo senza `C`, saturo con essa): il segno dell’effetto
dell’aggiunta di `C` cambia al punto di pareggio in forma chiusa di ogni contesto, inferiore alla soglia
del Corollario 1. Pannello (b), regime saturo con e senza `C`: il tasso di `C` determina l’entità, mai il
segno. Le curve rappresentano la previsione in forma chiusa con i conteggi attesi, i punti le medie di 5 semi.
I punti, i punti di pareggio e i parametri rappresentati si trovano in [`output/figures/fig3_values.json`](output/figures/fig3_values.json) (le curve continue sono disegnate da `code/figure3.py` dalla forma chiusa).
I valori di pareggio sono derivati in [`docs/THEORY.md`](docs/THEORY.md#mixed-regime).

### KAT dei token (costo eterogeneo degli eventi, budget di token applicato alla lettera)

| Criterio | Risultato |
|---|---|
| KT-S — segno della variazione dell’AUC per cella | 8 celle su 8 concordano, 40 segni su 40 a livello di seme, 0 parità, 0 discordanti |
| KT-N — livello dell’AUC entro la tolleranza rispetto alla forma fluida | 16 combinazioni su 16, 0 superamenti, scarto assoluto massimo di 0,0019 di AUC |

Celle: `S1a`, `S1b`, `S2a`, `S2b`, `S3` sature, `MIX1`, `MIX2` miste, `N1` non satura. Il
risultato sostenuto dal riepilogo sigillato, nella formulazione fissata dalla deviazione datata
[`data/prereg/04-token-kat-deviations-b.md`](data/prereg/04-token-kat-deviations-b.md), è il seguente: con la
finestra già satura prima della nuova fonte e costo eterogeneo `k_s`, la separabilità
rilevante è `ρ_s = d_s²/k_s`, da confrontare con la media ponderata per l’occupazione. In regime misto la
soglia scende a `θ·ρ̄`. In assenza di saturazione anche con la nuova fonte, ogni fonte che arriva con `d_S > 0`
è utile. `MIX1` migliora con ogni seme e `MIX2`, con le stesse fonti e variando solo il tasso di `S`,
peggiora con ogni seme. Fonte: [`output/kat_token/resumo.json`](output/kat_token/resumo.json).

### Stime degli ordini di grandezza

| Grandezza | Valore |
|---|---|
| Transazioni per finestra di contesto, codifica compatta rispetto al testo semplice | ≈146 contro ≈37 (rapporto 3,9) |
| Inferenza giornaliera in batch come pubblicata: utenti per secondo di A100, utilizzo implicito di A100 | 92,6 e 0,462 (0,24–0,48 nell’intervallo pubblicato del numero di nodi L4) |
| Esecuzione di fine-tuning come pubblicata: utilizzo implicito di A100 (limite superiore: ogni riga riempie la finestra) | da 0,364 (stile LoRA, `4N` FLOP per token) a 0,545 (completo, `6N`) |
| Calcolo per il preaddestramento (`C ≈ 6ND`) e ore di GPU H100 con un utilizzo ipotizzato | 9,9 × 10²⁰ FLOP, 695,1 ore di GPU |
| Gradiente BF16 per passo dell’ottimizzatore, tempo di calcolo per passo (configurazione ipotizzata) | 660 MB, 328 ms |
| Throughput medio degli identificatori dei token in ingresso alle GPU nel batch giornaliero | 0,36 Gb/s |
| Scenario controfattuale del modello sul percorso sincrono dei pagamenti | ≈5 ms di latenza minima di calcolo (0,7% dello SLA dei pagamenti), ≈14 A100 al tasso pubblicato per il rilevamento delle frodi di 2.800 transazioni al secondo che raggiungono il modello prima del filtraggio preliminare delle regole, ≈0,1 dopo (20 al secondo), al 100% del picco BF16 denso e per una finestra piena: un valore idealizzato, non un limite stretto: è un limite inferiore di latenza solo per il conteggio FLOP di `code/estimates.py` (la convenzione di Kaplan et al.), e il picco è irraggiungibile |

Tempo di comunicazione per passo dell’ottimizzatore, per collegamento: all-reduce dei gradienti con DDP, e FSDP modellato come 1,5 volte quel traffico
([`output/tables/enlaces_allreduce.csv`](output/tables/enlaces_allreduce.csv)):

| Collegamento | DDP (ms) | FSDP (ms) | DDP / calcolo |
|---|---|---|---|
| NVLink 3 (A100, intra-nodo) | 4,3 | 6,5 | 0,013 |
| NVLink 4 (H100, intra-nodo) | 2,9 | 4,3 | 0,009 |
| InfiniBand NDR 400 Gb/s | 26,0 | 39,0 | 0,079 |
| Ethernet RoCE 200 Gb/s | 52,0 | 78,0 | 0,158 |
| Ethernet 100 Gb/s | 104,0 | 155,9 | 0,317 |
| Ethernet 25 Gb/s | 415,8 | 623,7 | 1,268 |

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img src="assets/brand/chart-it-light.svg" alt="Rapporto tra tempo di all-reduce DDP e tempo di calcolo per passo, per collegamento: 0,013 e 0,009 su NVLink, 0,079 su InfiniBand NDR 400 Gb/s, 0,158, 0,317 e 1,268 su Ethernet a 200, 100 e 25 Gb/s" width="820">
</picture>
</p>

Coda del fan-out: probabilità che almeno uno di `n` servizi indipendenti superi il proprio p99, ciascuno con probabilità esattamente dell’1%
([`output/tables/fanout_cauda.csv`](output/tables/fanout_cauda.csv)):

| Servizi `n` | 1 | 5 | 10 | 20 |
|---|---|---|---|---|
| P(almeno uno sopra il proprio p99) | 0,0100 | 0,0490 | 0,0956 | 0,1821 |

### Figure dello studio di caso

<p align="center">
  <img src="output/figures/fig1_adoption.png" alt="Figura 1: conteggi mensili da settembre 2024 ad aprile 2025, pannello (a) adozione per caso d’uso, pannello (b) fonti di dati sequenziali" width="820">
</p>

**Figura 1** ([`output/figures/fig1_adoption.png`](output/figures/fig1_adoption.png)). Adozione della
piattaforma di modelli fondazionali nei primi otto mesi: (a) casi d’uso (problemi integrati,
baseline replicate, modelli sfidanti costruiti, modelli in produzione), (b) fonti di dati sequenziali
(acquisite, modellate, trasformate in prodotti). I conteggi ([`configs/adoption_counts.csv`](configs/adoption_counts.csv),
verificati da [`tests/test_case_figures.py`](tests/test_case_figures.py)) sono ridisegnati in inglese a partire dai
due grafici a barre di Udagawa (2025), *Building foundation models into Nubank's AI platform*,
https://building.nu.com/foundation-models-ai-nubank-transformation/, consultato tramite la copia di Wayback Machine
identificata da 20250613214328
(https://web.archive.org/web/20250613214328/https://building.nubank.com/foundation-models-ai-nubank-transformation/).
SHA-256 delle immagini dei due grafici acquisite da quella copia: adozione,
`18c49a7b4054fc39110d77b73cb29d8133cc719e8833452bb95d1460712f3652`, fonti di dati sequenziali,
`3c4c8018fc330f4c48ab74b4b422ede12cf0a5277d492136cd9290416ee00c67` (righe del registro `case-fig-adocao`
e `case-fig-fontes`). I grafici originali non sono ridistribuiti ([`NOTICE`](NOTICE)).

<p align="center">
  <img src="output/figures/fig2_architecture.png" alt="Figura 2: sintesi della piattaforma di elaborazione propria come flusso su tre file di riquadri (addestramento e dati, servizio in batch e monitoraggio, percorso sincrono), con i piani di rete denominati per funzione (addestramento, batch, sincrono) e un riquadro degli strumenti che elenca i due pannelli degli strumenti del diagramma del caso. Le frecce e il riquadro tratteggiati indicano collegamenti e componenti non descritti nelle fonti" width="820">
</p>

**Figura 2** ([`output/figures/fig2_architecture.png`](output/figures/fig2_architecture.png)). Ricostruzione
illustrativa della piattaforma di elaborazione propria a partire da fonti pubbliche distinte e rappresentata come flusso, con i tre piani di rete denominati per funzione:
addestramento (la rete di interconnessione per l’addestramento), batch (il throughput dei dati in batch) e sincrono (il percorso
sincrono). Le quantità nei riquadri sono input di
[`configs/estimates_inputs.json`](configs/estimates_inputs.json), tranne il rango LoRA, che corrisponde alla
riga del registro `ARX-lora_rank`. I collegamenti e il riquadro tratteggiati non sono descritti nelle fonti:
il collegamento dei punteggi precalcolati è un’inferenza propria, il collegamento Kafka (CDC) -> Model Server è una
ricostruzione che combina due articoli, nessuno dei quali collega i due componenti (riga del registro
`INF-caminho-online-recon`), e l’ingresso app del cliente -> API è una ricostruzione propria.
Il monitoraggio (deriva dei campi e del comportamento, record confrontati con istantanee storiche) e
l’addestramento su cluster di GPU H100 o H200 seguono il preprint di nuFormer. "Raw Data Store", "Open
Finance", "Bureau Data", "Model Catalog" e "Reporting Tool" compaiono solo nei diagrammi del caso,
ciascuno con una riga nel registro che riporta l’hash dell’acquisizione del relativo diagramma. Il riquadro degli strumenti elenca i pannelli "Internal Tools"
e "OSS Tools" del diagramma del caso senza attribuire un ruolo ad alcuno strumento, come nel diagramma.
Ogni testo rappresentato ha una voce per la fonte in [`tests/test_case_figures.py`](tests/test_case_figures.py).
Mappa delle affermazioni per ogni figura: [`scripts/make_figures.py`](scripts/make_figures.py).

### Verifiche tramite simulazioni preregistrate (flusso di lavoro B)

Altre quattro famiglie di simulazioni con budget di token applicato alla lettera affrontano i limiti aperti del KAT dei token
e i due corollari che erano solo analitici. Ogni famiglia è stata fissata, secondo la sua registrazione datata, prima del codice della simulazione, con la propria
griglia e tabella analitica e una sequenza casuale dichiarata; quattro celle delle quote riutilizzano di proposito la sequenza del KAT dei token ([`data/prereg/`](data/prereg/), modifiche in
[`data/PREREGISTRATION.md`](data/PREREGISTRATION.md)), e ciascuna ha superato la verifica preregistrata.
Con il generatore fissato e il lettore oracolo le forme chiuse del modello sono identità algebriche (l’ordinamento per quote del Corollario 5 lo è solo per il rilassamento continuo), quindi un esito positivo significa «verificato mediante simulazione letterale», mai «misurato»: le famiglie mettono alla prova
l’approssimazione fluida e l’implementazione letterale.

| Famiglia | Risultato |
|---|---|
| EXP — esponente di d nella separabilità per token | 6 celle su 6 concordano nel segno (30 segni su 30 a livello di seme, 0 parità, 0 discordanti), livello della differenza entro la tolleranza prefissata in 6 su 6 |
| OCC — ponderazione per occupazione rispetto a quella per tasso | 10 celle decisionali su 10 concordano (50 segni su 50 a livello di seme, 0 parità, 0 discordanti), livello entro la tolleranza in 20 combinazioni su 20, concordanza in 2 celle di soglia su 2, escluse dal verdetto |
| CMP — fusione degli eventi | 28 contrasti con segno su 28 concordano (140 segni su 140 a livello di seme, 0 parità, 0 discordanti), contrasto nullo (esatto nel modello fluido) entro la relativa tolleranza, livello entro la tolleranza in 24 combinazioni su 24 |
| C5 — quote rispetto al taglio per recenza | riferimenti 10 su 10, segno 13 confronti stretti su 13, 0 parità, entità 19 su 19 entro la tolleranza prefissata, 0 privi di potenza, livello 30 su 30, superati il sottotest della Conseguenza e la verifica del limite di decadimento |

EXP verifica il calcolo per token rispetto alle regole empiriche lineare e cubica (Corollario 1 con
`ρ_s = d_s²/k_s`), OCC la ponderazione per occupazione della media `ρ̄` in entrambe le direzioni, CMP la fusione
degli eventi (Corollario 4(b)), C5 le quote adattive per fonte ordinate per `ρ_s` rispetto al taglio per recenza
(Corollario 5). Le affermazioni giustificate, ciascuna con la propria condizione di regime, tabelle riassuntive e ciò che
ogni famiglia non può stabilire si trovano in
[`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks); i risultati per cella sono negli output:
[`output/exponent/resumo.json`](output/exponent/resumo.json),
[`output/occupancy/resumo.json`](output/occupancy/resumo.json),
[`output/fusion/resumo.json`](output/fusion/resumo.json) e
[`output/quotas/resumo.json`](output/quotas/resumo.json), aggregate in
[`output/results.json`](output/results.json).

## Cosa si afferma e cosa no

**Cosa si afferma.** Nel quadro del modello e delle ipotesi (i)–(v), le forme chiuse di
[`docs/THEORY.md`](docs/THEORY.md): Proposizione 1, Corollario 1, Osservazione sul regime misto e
Corollario 3, ciascuno con la dimostrazione lì fornita. Il Corollario 2, il Corollario 4 e la Conseguenza sono letture dirette
di quelle forme chiuse, motivate dove vengono enunciate, senza una dimostrazione separata. Il
Corollario 5 è un’applicazione della regola del rapporto di Dantzig per lo zaino continuo (Dantzig, 1957),
che il documento cita senza dimostrarla. Nelle griglie preregistrate le simulazioni letterali
seguono le previsioni del segno di quelle forme chiuse, con i conteggi riportati sopra. Le stime
derivano dagli input etichettati (fatto di una fonte, valore della scheda tecnica di un fornitore o ipotesi) e dalle condizioni fissate in `code/estimates.py`. Nell’ambiente sigillato ogni output di dati (celle, riepiloghi, tabelle, risultati) si rigenera byte per byte. Anche le tre figure PNG vengono confrontate, ma una differenza genera solo un avviso.

**Cosa non si afferma.** Nulla sulla variazione dell’AUC di uno specifico modello addestrato, nuFormer incluso:
la teoria pone un limite al **massimo** raggiungibile da qualsiasi lettore della stessa finestra osservabile e un modello
addestrato può restarne al di sotto. Nessuna replica di nuFormer: le simulazioni sono sintetiche e illustrative, in termini
di ordini di grandezza. I valori reali di `ρ_s` per fonte non sono identificabili dai dati pubblici
(ipotesi (vi)). Le simulazioni non possono falsificare l’algebra delle forme chiuse. Mettono alla prova
l’approssimazione fluida e l’implementazione e non misurano alcun esponente, peso, fattore o ordinamento
delle politiche. Limiti del KAT dei token, esposti in [`docs/THEORY.md`](docs/THEORY.md#testing-status):
non distingue l’esponente di `d` quando si applica il Corollario 1 senza verificare il regime
(con la formula fluida generale la cella mista `MIX2` lo distingue, una lettura post hoc di una sola cella
non preregistrata). La famiglia EXP preregistrata del flusso di lavoro B lo verifica poi in celle progettate
per il confronto con le regole lineare e cubica, verificando la pipeline e non l’esponente stesso. Il
confronto tra occupazione e tasso, che si basava su un’unica cella (`S3`), viene verificato mediante simulazione
letterale su una famiglia di celle preregistrata in entrambe le direzioni (OCC). Il Corollario 4(b) (CMP, fusione
degli eventi) e il Corollario 5 (C5, quote adattive per fonte) sono verificati mediante simulazione letterale, ciascuno
con la relativa condizione di regime ([`docs/THEORY.md`](docs/THEORY.md#literal-simulation-checks)).

Le forme chiuse sono enunciati sul modello fluido, in cui il contenuto della finestra è deterministico. Con conteggi casuali degli eventi l’AUC di una finestra letterale è un valore atteso sulle storie delle due classi e può differire dal valore fluido, quindi le simulazioni mostrano che i criteri preregistrati di segno e livello sono stati soddisfatti, non che una forma chiusa valga per ogni finestra letterale.

Il Corollario 5 riguarda lo zaino continuo: con eventi interi di dimensioni diverse una quota ordinata per densità può dare risultati inferiori al taglio per recenza in casi particolari (una fonte con meno eventi ma più densi può lasciare inutilizzata parte del budget), e una delle griglie preregistrate lo mostra: nella cella di equivalenza NUL1 (`ρ` uguale; i suoi confronti contano nel verdetto) circa una storia su cinque ha meno separabilità con le quote che con la recenza, anche se l'AUC media resta entro la tolleranza registrata della previsione; nelle quattro celle con `ρ` disuguale e senza decadimento (da KNP1 a KNP3 e FIX1) non accade in nessuna storia campionata, e in DEC1, dove la separabilità decade con l’età, le quote ordinate per densità nominale perdono contro la recenza in tutte le 500.000 (`tests/test_quota_dominance.py` calcola questi conteggi). I confronti sotto la soglia minima di effetto sono esclusi per costruzione dal test del segno. Qui non si afferma che i loro segni concordino. Il tasso
a cui il segno si inverte nel regime misto è localizzato per simulazione solo entro un intervallo (`λ_S` tra 0,6 e 6,0).

Le stime non sono misurazioni dell’infrastruttura di alcuna
azienda: dipendono dagli input contrassegnati come `ASSUMPTION` in [`configs/estimates_inputs.json`](configs/estimates_inputs.json) e da condizioni fissate in `code/estimates.py` (GPU per nodo, lunghezza media della finestra, numero di passaggi sui dati e convenzione FLOP; vedi [ADR 0004](docs/adr/0004-readme-and-brand-assets-outside-the-seal.md)), idealizzano l’hardware (picco denso, finestra piena, nessuna cache) e i dati di utilizzo e latenza sono idealizzati in base a tali input (la riga che è un limite lo dice), non sono affermazioni su un sistema reale. Nella tabella dell’all-reduce il tempo di ogni collegamento è diviso per lo stesso tempo di calcolo per passo, quindi si tratta di un’analisi di sensibilità alla larghezza di banda e non del modello di un singolo cluster. Gli approfondimenti previsti sono elencati in [`ROADMAP.md`](ROADMAP.md).

**Materiali fissati.** Le preregistrazioni sono documenti fissati e archiviati insieme ai risultati: il sigillo le lega agli output, ma non è una marca temporale e questo repository non può mostrare quando sia stata scritta ciascuna rispetto al codice che descrive. Quelle date si basano sulla dichiarazione dell’autore. Gli input trascritti dalle fonti, i conteggi dell’adozione letti da grafici pubblici
e le preregistrazioni sono evidenze fissate: la catena mostra che i loro byte coincidono con gli hash registrati nel sigillo,
non che corrispondano alle fonti. A questo servono i riferimenti puntuali e gli hash delle acquisizioni
nel registro. Il registro delle affermazioni stesso è **esterno** alla catena: viene rigenerato dal registro
di lavoro dello studio ogni volta che si aggiunge o si corregge un’affermazione e il suo dizionario conta ogni
trasformazione ([`data/claims-ledger.md`](data/claims-ledger.md)). Le fonti stesse non sono
ridistribuite ([`NOTICE`](NOTICE)).

## Integrità

```bash
python3 make_provenance.py --verify         # exit code = number of problems, at most 255 (0 = verified)
sha256sum -c runs/v0.1.0/sha256sums.txt     # no Python needed; macOS: shasum -a 256 -c
python3 code/provenance_chain.py selftest   # the chain tool's own known-answer tests
```

`--verify` stampa la radice e la testa della catena, registrate anche in
[`runs/CHAIN.jsonl`](runs/CHAIN.jsonl). Il manifesto non contiene percorsi assoluti. Modificare un qualsiasi file sigillato
interrompe la catena. Documentazione e metadati ne sono volutamente esclusi. Ciò che la catena dimostra e
ciò che non dimostra (non è una marca temporale) è spiegato in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Struttura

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

## Crediti

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" alt="Codex Hash Research Laboratory" height="44">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[Pagina di questo repository](https://ulissesflores.com/it/repositorios/context-window-occupancy)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](http://lattes.cnpq.br/6905246706890561)

## Citazione

La versione 0.1.0 è stata pubblicata il 2026-09-28 ed è archiviata su Zenodo. Citare il DOI del concetto (tutte le versioni)
[10.5281/zenodo.23022566](https://doi.org/10.5281/zenodo.23022566), che rimanda sempre all’ultima versione. Il DOI della
specifica versione 0.1.0 è [10.5281/zenodo.23022567](https://doi.org/10.5281/zenodo.23022567).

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

Metadati leggibili automaticamente: [`CITATION.cff`](CITATION.cff) · [`codemeta.json`](codemeta.json) ·
[`.zenodo.json`](.zenodo.json).

## Licenza

- **Codice** (`code/`, `scripts/`, `tests/`, `assets/brand/*.py`, `run_all.py`, `make_provenance.py`) e `configs/stages.json`:
  [Apache-2.0](LICENSE).
- **Gli altri testi, figure e dati** prodotti qui: [CC BY 4.0](LICENSES/CC-BY-4.0.txt).
- I marchi del laboratorio non sono concessi in licenza.
- Le fonti di terzi non sono ridistribuite. Si veda [`NOTICE`](NOTICE).

## Figure dell’articolo ↔ file in questo repository

Tutte le figure sono generate in inglese da [`scripts/make_figures.py`](scripts/make_figures.py)
(`fig1`, `fig2`) e [`code/figure3.py`](code/figure3.py) (`fig3`). Ciascuna è ricalcolata da
`run_all.py` e confrontata con la copia sigillata in `output/figures/` (per i file PNG una differenza genera solo un avviso, i valori alla base della Figura 3 sono confrontati byte per byte).

| Figura | File | Generazione | Dati numerici di origine | Verifica |
|---|---|---|---|---|
| 1 — Adozione | `output/figures/fig1_adoption.png` | `scripts/make_figures.py` (chiama `code/case_figures.py`) | `configs/adoption_counts.csv` | `tests/test_case_figures.py` |
| 2 — Architettura | `output/figures/fig2_architecture.png` | `scripts/make_figures.py` (chiama `code/case_figures.py`) | `configs/estimates_inputs.json`, registro delle affermazioni | `tests/test_case_figures.py` |
| 3 — Replica | `output/figures/fig3_replication.png`, `fig3_values.json` | `code/figure3.py` | `output/figures/fig3_values.json` | `tests/test_figure3.py` |

La mappa delle affermazioni all’inizio di `scripts/make_figures.py` indica, per ogni figura, cosa sostiene ogni elemento
rappresentato e quale riga del registro o input lo giustifica. Questo repository distribuisce solo i PNG
in inglese e non formula affermazioni su altre rappresentazioni degli stessi dati.

## Riferimenti principali

- Braithwaite, D. T., et al. (2025). *Your spending needs attention: Modeling financial habits with
  transformers* (arXiv:2507.23267). https://doi.org/10.48550/arXiv.2507.23267 — letto nella versione 2,
  inviata il 2026-08-10 (arXiv:2507.23267v2); i numeri di pagina, sezione e tabella si riferiscono ad essa.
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

## Correzioni

Le correzioni di affermazioni fissate o sigillate sono in [`ERRATA.md`](ERRATA.md).
