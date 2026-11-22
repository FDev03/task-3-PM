# Task 3 PM – WBS e pianificazione

Progetto d'esame di Software Project Management (Prof. Luigi Lavazza, Università dell'Insubria).
Piattaforma gestionale per associazioni polisportive. Gruppo: Buglione Marco, Orsini Francesco Pio, Rossi Giorgio.

Cosa chiede il prof per il Task 3: *"Creation of the WBS and planning (plans have to include resource allocation and leveling). The plan has to be provided as a Gantt chart, plus all the relevant task descriptions."*

Si consegnano un deck di circa 16 slide in inglese e un report Word con 1–2 paragrafi per slide. **Consegna: giovedì 3 dicembre 2026** (10 giorni dalla fine della lezione su Planning: verificate la data esatta).

## Divisione del lavoro

Le tre parti seguono le tre aree della pianificazione nelle slide del prof (lezione 08, slide 16–19): Scope, Time e Cost.

| Parte | Chi | Area | Slide | Cartella |
|---|---|---|---|---|
| **A** | Francesco | Scope: quadro del piano, WBS, descrizioni dei work package (WP) | 1–5 + descrizioni dei task | [`Francesco_A_Scope/`](Francesco_A_Scope/README.md) |
| **B** | Marco | Time: dipendenze, effort e durata dei WP, percorso critico, Gantt iniziale, passaggio al Task 4. Più la raccolta dei costi non di personale per il budget | 6–10 + 16 | [`Marco_B_Time/`](Marco_B_Time/README.md) |
| **C** | Giorgio | Risorse e costi: risorse, carico, livellamento, Gantt di baseline, budget | 11–15 | [`Giorgio_C_Risorse_e_costi/`](Giorgio_C_Risorse_e_costi/README.md) |

Francesco unisce anche le slide e i paragrafi di tutti nel deck e nel report finali. Ognuno consegna la propria parte già finita: chi assembla fa solo ritocchi minori, e ogni modifica di contenuto la fa l'autore della slide (`comune/REGOLE.md`, sezione 7).

**Controlli**, uguali per tutti (dettagli in `comune/REGOLE.md`, sezione 7):

| Controllo | Quando | Chi controlla chi |
|---|---|---|
| Walkthrough di gruppo: l'autore presenta le decisioni chiave della sua parte prima di consegnare il file da cui dipendono gli altri | mer 25/11 (A), ven 27/11 (B), sab 28/11 (C) | Tutti, sulla parte di ciascuno |
| Controllo automatico con `controlli.py` | Prima di ogni push di dati | Ognuno sui propri file |
| Revisione incrociata delle slide e del report: ognuno rivede la parte che usa i suoi dati o da cui dipende | mar 1/12 | Marco rivede A, Giorgio rivede B, Francesco rivede C |
| Controllo finale del deck montato: lo fanno i due che non hanno assemblato | mer 2/12 | Marco e Giorgio |

## Come iniziare (tutti)

1. Accetta l'invito alla repo e clonala: `git clone https://github.com/FDev03/task-3-PM`.
2. Leggi questo README e poi i file nell'ordine sotto (circa 20 minuti).
3. Apri il README della tua cartella: la sezione **"Da dove partire"** dice cosa fare prima del kickoff e cosa consegnare, con data e numero di issue.
4. Se usi Claude, fagli leggere prima `CLAUDE.md`.
5. Prima di ogni push di dati: `git pull`, poi `python comune/controlli.py`.

## Ordine di lettura

1. [`comune/DATI_DI_PARTENZA.md`](comune/DATI_DI_PARTENZA.md): i numeri del Task 1 e del Task 2. Sono gli unici da usare.
2. [`comune/KICKOFF.md`](comune/KICKOFF.md): le decisioni da prendere insieme prima di dividersi.
3. [`comune/REGOLE.md`](comune/REGOLE.md): cosa consegna ognuno, regole di deck, report e decisioni, regole della repo.
4. [`comune/INTERFACCE.md`](comune/INTERFACCE.md): i file che ci passiamo, con le colonne e le date, e chi aspetta chi.
5. [`comune/GLOSSARIO.md`](comune/GLOSSARIO.md): i termini inglesi del deck, uno per concetto.
6. Il README della propria cartella.

## Strumenti comuni

| File | A cosa serve |
|---|---|
| [`comune/template_task3.pptx`](comune/template_task3.pptx) | **Tutti partono da qui.** Template del Task 2 adattato: copertina, panoramica con lo stepper a 6 passi, slide di inizio passo con il badge, slide di contenuto. Stessi font, colori e stili di tabelle e riquadri |
| [`comune/controlli.py`](comune/controlli.py) | Controlla che i file di scambio tornino tra loro: totali, codici, cicli nelle dipendenze, slack, ore, budget. Va lanciato prima di ogni push di dati: `python comune/controlli.py`. Con `--genera-descrizioni` crea la tabella delle descrizioni dei task |
| [`materiale_corso/`](materiale_corso/README.md) | Lezioni del prof e manuale COCOMO II, con l'elenco di cosa leggere per il Task 3 |
| [`CLAUDE.md`](CLAUDE.md) | Istruzioni per Claude: chi lo usa lo fa partire da qui |
| [Issues](https://github.com/FDev03/task-3-PM/issues) | Una issue per ogni consegna del calendario. Chi consegna la chiude, e gli altri ricevono la notifica |

## Struttura del deck

| Slide | Parte | Passo (stepper) | Messaggio |
|---|---|---|---|
| 1 | A | – | Titolo e risultati principali del piano |
| 2 | A | 1 WBS | Quadro della pianificazione: obiettivi, ciclo di vita, politiche, standard, ambiente |
| 3 | A | 1 WBS | Criterio di scomposizione: fasi, poi moduli |
| 4 | A | 1 WBS | WBS grafica, livelli 1–3 |
| 5 | A | 1 WBS | Dimensione dei WP e livello di dettaglio |
| 6 | B | 2 Dependencies | Dipendenze e milestone |
| 7 | B | 3 Estimates | Effort per WP: top-down da COCOMO II e controllo bottom-up |
| 8 | B | 3 Estimates | Dall'effort alla durata: iterazioni e calendario |
| 9 | B | 4 Schedule | Percorso critico |
| 10 | B | 4 Schedule | Gantt iniziale, prima del livellamento |
| 11 | C | 5 Resources | Risorse: ruoli, tipi, disponibilità, costi |
| 12 | C | 5 Resources | Carico prima del livellamento: i picchi |
| 13 | C | 5 Resources | Livellamento: metodi scelti, prima e dopo |
| 14 | C | 5 Resources | Gantt di baseline |
| 15 | C | 6 Budget | Budget e curva dei costi (BAC) |
| 16 | B | – | Cosa passiamo al Task 4 |
| ? | A | – | **Descrizioni dei task: posizione da decidere**, vedi sotto |

I passi dello stepper seguono l'ordine della lezione 08 (slide 24): WBS, relazioni, stima, schedulazione iniziale, risorse e livellamento, budget.

### Dove mettere le descrizioni dei task (decisione aperta, entro lunedì 30/11)

Il prof le chiede esplicitamente. La tabella si genera unendo i file di scambio (`controlli.py --genera-descrizioni`), quindi la scelta cambia solo l'impaginazione, non il lavoro di nessuno. Si decide vedendo le slide di tutti.

| Opzione | Come | Va bene se |
|---|---|---|
| **1. Nel deck principale** | 2–3 slide di tabella dentro le 16. Per fare spazio: la slide 12 si unisce alla 13 (il livellamento mostra già il carico prima e dopo) e la slide 2 diventa una striscia in testa alla 3 | I WP sono al massimo 30–40 e le slide unite restano leggibili |
| **2. In appendice al deck** | Le stesse slide dopo la 16, con il titolo "Appendix – Task descriptions". Il deck resta autonomo | I WP sono di più, o unire le slide le rende troppo dense |

Suggerimenti per decidere:
- Contate le righe: una tabella leggibile (corpo 10–11 pt) tiene circa 12–15 WP per slide.
- Se servono più di 3 slide, il problema è il livello di dettaglio della WBS (decisione A5), non l'impaginazione.
- In entrambi i casi ogni slide di tabella ha il suo paragrafo nel report.

## Calendario

| Giorno | Data | Chi | Cosa |
|---|---|---|---|
| G0 | **lun 23/11** | Tutti | Kickoff: decisioni K1–K7 |
| G1–2 | mar 24 – mer 25/11 | In parallelo | Francesco: scheletro della WBS. Marco: calendario, iterazioni, matrice top-down, costi non di personale. Giorgio: risorse |
| G2 | **mer 25/11** | Giorgio → tutti | `risorse.csv` |
| G2 | **mer 25/11 sera** | Francesco presenta | **Walkthrough della parte A**: bozza della WBS |
| G3 | **gio 26/11** | Francesco → Marco, Giorgio | **WBS congelata** (`wbs.csv`) |
| G4 | **ven 27/11** | Marco presenta | **Walkthrough della parte B**: metodo di stima, iterazioni, calendario, milestone |
| G5 | **sab 28/11** | Marco → Giorgio, Francesco | **Piano iniziale**: effort, durate, dipendenze, percorso critico. Costi non di personale a Giorgio |
| G5 | **sab 28/11** | Giorgio presenta | **Walkthrough della parte C**: metodi di livellamento, picco della Construction |
| G7 | **lun 30/11** | Giorgio → Marco, Francesco | **Piano livellato e budget**. Decisione sulle descrizioni dei task |
| G8 | **mar 1/12** | Tutti → Francesco | Slide e paragrafi del report, revisione incrociata. Francesco inizia ad assemblare |
| G9 | **mer 2/12** | Tutti | Mattina: deck e report montati a Marco e Giorgio. Pomeriggio: loro controllo finale. Sera: ogni autore corregge le proprie slide, Francesco riunisce |
| G10 | **gio 3/12** | Francesco | Consegna |

Il margine è nullo: una consegna in ritardo sposta tutte quelle dopo. Chi è in ritardo lo scrive nel gruppo subito, non il giorno della scadenza.

## Chi aspetta chi

```
K1–K7 (tutti, lun 23/11)
   │
   ▼
A: wbs.csv (gio 26/11) ────────┬──────────────────────────┐
   │                           │                          │
   ▼                           ▼                          │
B: stime, dipendenze,     C: assegnazioni, carico,        │
   percorso critico       livellamento, budget            │
   (sab 28/11) ─────────►  (lun 30/11)                    │
   │                           │                          │
   │◄── piano livellato ───────┘                          │
   ▼                                                      ▼
B: slide 16 aggiornata     A: slide 1 e descrizioni con i numeri finali (mar 1/12)
```

La parte con più attese è la **C**: per assegnare e livellare le risorse servono la WBS di A e il piano iniziale di B. Ogni README dice cosa fare nell'attesa, così nessuno resta fermo.


