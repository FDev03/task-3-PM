# Parte B – Time (Marco)

**Responsabilità:** dire *quando* si fa. Dipendenze e milestone, effort e durata di ogni WP, percorso critico, Gantt iniziale prima del livellamento, e cosa passa al Task 4. In più la raccolta dei costi non di personale, che Giorgio mette nel budget.

Lezione di riferimento: 08 Planning, slide 46–84. Poi 06 (slide 12, stima per componente e fase), la Tabella 57 del manuale COCOMO II.2000 e la lezione 10 (earned value) per la slide 16. Tutto in `materiale_corso/`.

## Da dove partire

1. Leggi `comune/DATI_DI_PARTENZA.md`, `comune/REGOLE.md` e la parte su `stime.csv`, `dipendenze.csv` e `cpm.csv` di `comune/INTERFACCE.md`.
2. **Prima del kickoff (lun 23/11):** prepara le proposte per K1 (strumento), K2 (data di inizio e calendario) e K6 (iterazioni).
3. **Da lunedì a giovedì,** in attesa della WBS: calendario, matrice top-down fase × attività × modulo, milestone, esempio di percorso critico a mano, e i **costi non di personale** con le fonti (non dipendono da nessun file).
4. **Da giovedì 26/11 a sabato 28/11:** stime, dipendenze e percorso critico sui WP di Francesco. **Venerdì 27/11** presenta metodo e prime stime al walkthrough (issue #13, regole in `comune/REGOLE.md`, sezione 7). Pusha entro **sab 28/11**: Giorgio li aspetta per livellare. Poi chiudi la issue #4.
5. Poi slide 6–10, e slide 16 da ricontrollare sul piano livellato di Giorgio (lun 30/11).
6. **Martedì 1/12:** revisione della parte A (issue #8). **Mercoledì 2/12 pomeriggio:** controllo finale del deck montato, con Giorgio (issue #15). **La sera:** correggi le tue slide se qualcuno ha segnalato problemi, e ripassale a Francesco.

## Slide

| # | Messaggio (titolo indicativo) | Contenuto | Concetti del prof da usare |
|---|---|---|---|
| 6 | Dipendenze e milestone | Rete o tabella delle dipendenze tra WP. Solo vincoli necessari, senza pensare alle risorse. Tipi FS/SS/FF con lag e un esempio per ciascuno (per esempio, l'attesa dell'account di prova del provider di pagamento come lag). Milestone LCO, LCA, IOC, PRR, più la ristima Post-Architecture a LCA e la revisione PVOL alla scelta del framework | 08/46–51 (vincoli solo tra WP, niente risorse, milestone a durata nulla, tipi di vincolo, lag) |
| 7 | Effort di ogni WP | Top-down da COCOMO II: fase (Tabella 57) × attività (Tabella 57) × modulo (quota di UFP). Presentata come la matrice componente × fase della slide 06/12. Poi un controllo bottom-up su un campione (per esempio i WP dell'Elaboration) e la differenza spiegata | 08/31 (la WBS serve alla stima bottom-up), 08/52–53 (stima dei WP), 06/12 |
| 8 | Dall'effort alla durata | Durata ≠ effort. Persone nominali per WP. Numero di iterazioni per fase e perché. Calendario (K2). Confronto con le durate di fase del Task 2 | 08/52 (durata ed effort), 08/54–59 (fasi RUP, iterazioni, incrementi per complessità), 08/103 (peccato 2: attività dimenticate, ferie e malattie) |
| 9 | Il percorso critico | Passata in avanti e all'indietro, ES/EF/LS/LF, slack totale e libero, percorso critico. Un frammento della rete calcolato a mano come negli esempi del prof, poi il risultato sull'intero piano | 08/60–80 |
| 10 | Gantt iniziale | Gantt prima del livellamento, con percorso critico, slack e milestone evidenziati. Posizionamento ASAP o ALAP dei WP non critici e perché | 08/77 (Gantt), 08/81–84 (posizionamento: rischi, flusso di cassa, saturazione delle risorse) |
| 16 | Cosa passiamo al Task 4 | Task critici e quasi critici (poco slack), milestone di controllo, periodo di reporting (K7), baseline e curva cumulata per l'earned value (BAC, BCWS). I rischi annunciati dal Task 2 collocati nel piano | Lezione 10 (controllo, earned value), 08/104 (peccato 3: pianificare i rischi) |

## Decisioni da prendere e motivare

Da scrivere in `decisioni.md`. Ognuna va **nella slide e nel report**.

| Codice | Decisione | Cosa deve dire la motivazione |
|---|---|---|
| B1 | **Metodo di stima dei WP** | Top-down dall'effort COCOMO (unica stima validata nel Task 2) distribuito con la Tabella 57 e con gli UFP, più un bottom-up a campione come controllo (08/31). Se i due divergono: cosa vuol dire e quale si tiene |
| B2 | **Calendario e ore** (K2) | Un PM di 152 h esclude già ferie e festivi. Se lo strumento usa mesi da 8 h × 21 giorni = 168 h e in più chiude agosto, ferie e festivi contano due volte e il piano si allunga per niente. Va detto quale equivalenza si usa (per esempio 19 giorni lavorativi da 8 h per PM, oppure giorni da 7,6 h) |
| B3 | **Numero di iterazioni per fase** (K6) | Con le regole di 08/56–59: Inception 1 (sistema nuovo), Elaboration secondo i rischi architetturali, Construction secondo la capacità del team e la quantità di funzioni, Transition almeno 2 se c'è un beta test con un'associazione pilota |
| B4 | **Incrementi del 5% per complessità** (08/56–59) | Si applicano o no? Attenzione al doppio conteggio: la novità del dominio è già in APEX e PREC, e la durata viene già da COCOMO. Va detto in modo esplicito cosa si fa e perché |
| B5 | **Dipendenze e lag** | Quali vincoli sono davvero necessari, quali tipi e lag si usano e perché. Per esempio: framework front-end scelto prima del front-end dei moduli, integrazione provider dopo l'account di prova |
| B6 | **Milestone** | Le quattro del ciclo di vita più quelle promesse nel Task 2 (ristima a LCA, revisione PVOL). Perché sono punti di controllo utili (08/49) |
| B7 | **Posizionamento dei WP non critici** | ASAP per le integrazioni rischiose (pagamenti, prenotazioni), ALAP dove conviene per cassa o saturazione (08/83) |
| B8 | **Persone nominali per WP** | Con quante persone si calcola ogni durata prima del livellamento, coerentemente con il profilo per fase del Task 2 (2,4 / 3,2 / 6,0 / 4,8) |
| B9 | **Cosa passa al Task 4** | Quali task e milestone sono i punti in cui un rischio pesa di più, quanto slack c'è, ogni quanto si controlla |
| B10 | **Costi non di personale** | Hosting cloud, licenze degli strumenti, commissioni del provider di pagamento, trasferte presso l'associazione, formazione di segreteria e volontari. Promessi dal Task 2 (slide 16). **Ogni prezzo con fonte e data**, e ogni ipotesi scritta (per esempio quanti pagamenti online in un anno). Tipo di risorsa secondo la lezione 08 (slide 88–89): illimitata o economica |

## Dipendenze

| Mi serve | Da chi | Quando | Cosa faccio nell'attesa |
|---|---|---|---|
| K1 strumento, K2 data, K3 ruoli, K6 iterazioni | Kickoff | lun 23/11 | Preparo le proposte per K1, K2 e K6 |
| `risorse.csv` | Giorgio | mer 25/11 | Uso i ruoli del kickoff |
| **`wbs.csv`** | Francesco | **gio 26/11** | Calendario, matrice top-down fase × attività × modulo (si fa sui moduli A–F anche senza i WP), proposta delle milestone, esempio di percorso critico a mano |
| `piano_baseline` e `assegnazioni.csv` | Giorgio | lun 30/11 | Preparo la slide 16 sul piano iniziale. Dopo il livellamento controllo se il percorso critico è cambiato e la aggiorno |

**Quello che consegno entro sab 28/11** (lo aspetta Giorgio, che senza non può livellare). Consegna = push, `controlli.py` senza errori, issue #4 chiusa:
- `dati/stime.csv`, `dati/dipendenze.csv`, `dati/cpm.csv`;
- `piano_iniziale.*` nel formato deciso a K1, con WBS, effort, durate, dipendenze e milestone già inseriti;
- `dati/costi_non_personale.csv` (colonne in `comune/INTERFACCE.md`).

Verso Francesco, sempre entro sab 28/11: durate e predecessori per le descrizioni dei task (sono già nei file sopra).

## Controlli

- Somma di `effort_ore` = 12.600,8 ore (82,9 PM), oppure differenza spiegata in slide 7.
- Le durate di fase del piano iniziale si confrontano con quelle del Task 2 (1,8 / 5,3 / 8,8 / 1,8 mesi). Se il piano iniziale supera i 17,7 mesi, lo si dice e si spiega dove si perde tempo.
- Il percorso critico va dall'inizio alla fine senza interruzioni.

## Checklist

- [ ] Proposte K1, K2, K6 pronte per il kickoff
- [ ] Metodo e prime stime presentati al walkthrough (ven 27/11)
- [ ] `costi_non_personale.csv` con fonte e data per ogni voce
- [ ] Matrice top-down pronta prima di gio 26/11
- [ ] `stime.csv`, `dipendenze.csv`, `cpm.csv`, `piano_iniziale.*` pushati, `controlli.py` senza errori, issue #4 chiusa (sab 28/11)
- [ ] Slide 6–10 e 16 in `slide/parte_B.pptx` (partendo da `comune/template_task3.pptx`)
- [ ] `report/slide_06.md` … `slide_10.md`, `slide_16.md`
- [ ] `decisioni.md` con B1–B10
- [ ] Slide 16 controllata sul piano livellato (dopo lun 30/11)
- [ ] Revisione della parte A fatta
- [ ] Controllo finale del deck montato, con Giorgio (mer 2/12)
