# Dati di partenza (Task 1 e Task 2 consegnati)

Sono i numeri consegnati al prof, e il valore della valutazione è definitivo. Nel Task 3 si usano questi e nessun altro. Se un numero del piano non torna con questi, va spiegato nel deck: non si cambiano in silenzio.

Fonti: `00_consegnati/Task2/Task2_Effort_estimation.pptx` (slide 2, 9, 14, 16, 17, 18) e foglio `Fasi_Moduli` dell'Excel interno.

## Il prodotto (Task 1)

- **490 UFP** (IFPUG, non pesati). Intervallo 449–580.
- Moduli e UFP:

| Modulo | Nome | UFP |
|---|---|---|
| A | Configuration and access | 74 |
| B | Members and certificates | 86 |
| C | Teams and sports activity | 117 |
| D | Facilities | 89 |
| E | Fees and payments | 59 |
| F | Public portal | 65 |

- **Blocchi opzionali**, già contati nei 490 UFP:
  - Piattaforma di base: 436 UFP.
  - Integrazione con il servizio di prenotazione: +13 UFP, +10 k€.
  - News e sponsor: +41 UFP, +32 k€.
  - Togliere un blocco cambia il perimetro del Task 1, quindi serve l'approvazione del cliente.
- Sistemi esterni: servizio email, provider di pagamento, servizio di prenotazione (con un'API, per ipotesi).

## L'organizzazione (Task 2)

- Software house lombarda, **5–6 sviluppatori nella stessa sede**, processo CMM livello 2.
- 3 anni di gestionali web (Java, TypeScript, PostgreSQL), nessun progetto nello sport.
- Capacità nella media, turnover del 12% annuo.
- Stack: back end Java (LTS), front end TypeScript (framework non ancora scelto), database PostgreSQL. Applicazione web cloud su Linux.
- **1 PM (person-month) = 152 ore, management compreso.**
- **Costo: 5.000 € per PM.** Viene da 35.000 € lordi × 1,7 di costo aziendale ÷ 12, quindi copre già contributi, TFR e costi generali.

## Effort e durata (Task 2)

COCOMO II Early Design stima **70,3 PM in 14,2 mesi** per Elaboration e Construction, cioè 5,0 persone e 351 k€. Inception e Transition si aggiungono con le percentuali del manuale (Tabella 57).

| Fase | Effort | Durata | Persone medie | Costo | Milestone finale |
|---|---|---|---|---|---|
| Inception | 4,2 PM | 1,8 mesi | 2,4 | 21 k€ | LCO, obiettivi concordati (firma) |
| Elaboration | 16,9 PM | 5,3 mesi | 3,2 | 84,5 k€ | LCA, architettura approvata |
| Construction | 53,4 PM | 8,8 mesi | 6,0 | 267 k€ | IOC, prima versione funzionante |
| Transition | 8,4 PM | 1,8 mesi | 4,8 | 42 k€ | PRR, prodotto rilasciato |
| **Totale** | **82,9 PM** | **17,7 mesi** | **4,7** | **414,5 k€** | |

*Legenda:* persone medie = effort ÷ durata. Il costo di ogni fase = effort × 5.000 €. I costi di Elaboration e Construction sono calcolati qui con la stessa regola: il deck del Task 2 dà solo il totale di 351 k€.

- Il deck consegnato arrotonda i costi a 21, 351, 42 e **415 k€**. I calcoli usano la precisione piena (414,5 k€).
- Intervallo della stima: 47,1–105,4 PM.
- Release unica sulla durata nominale (nessuna compressione).
- Si parte **circa 18 mesi prima dell'inizio della stagione**: con 17,7 mesi di piano il margine è di circa **0,3 mesi**.
- Il Task 1 e il Task 2 fanno già parte dell'Inception, e il piano la include tutta.

## Effort per modulo (Task 2, slide 14)

Proporzionale agli UFP. I moduli non si stimano uno per uno: sei stime separate darebbero 59,2 PM invece di 70,3. Gli 11,1 PM di differenza sono la diseconomia di scala (comunicazione e integrazione).

| Modulo | UFP | Elaboration + Construction (PM) | Tutte le fasi (PM) |
|---|---|---|---|
| A | 74 | 10,6 | 12,5 |
| B | 86 | 12,3 | 14,6 |
| C | 117 | 16,8 | 19,8 |
| D | 89 | 12,8 | 15,1 |
| E | 59 | 8,5 | 10,0 |
| F | 65 | 9,3 | 11,0 |
| **Totale** | **490** | **70,3** | **82,9** |

## Distribuzione per attività dentro ogni fase (manuale COCOMO II.2000, Tabella 57)

Percentuale dell'effort di ogni fase:

| Attività | Inception | Elaboration | Construction | Transition |
|---|---|---|---|---|
| Management | 14 | 12 | 10 | 14 |
| Environment / CM | 10 | 8 | 5 | 5 |
| Requirements | 38 | 18 | 8 | 4 |
| Design | 19 | 36 | 16 | 4 |
| Implementation | 8 | 13 | 34 | 19 |
| Assessment | 8 | 10 | 24 | 24 |
| Deployment | 3 | 3 | 3 | 30 |

Il manuale (§6.5.2) usa questa tabella per ricavare lo staffing di ogni fase. Le Tabelle 49–50 dello stesso manuale danno un template di WBS MBASE/RUP.

## Cosa il Task 2 ha promesso al Task 3 (slide 18)

1. Effort e durata per fase e per modulo (sopra).
2. Release unica sulla durata nominale, partenza 18 mesi prima della stagione.
3. 4,7 persone in media e circa 6 nella Construction.
4. **Nuova stima con Post-Architecture a fine Elaboration (LCA).**
5. **Revisione della volatilità della piattaforma (PVOL) quando si sceglie il framework front-end.**
6. Dalla slide 16: **hosting, licenze e commissioni dei provider vanno nel budget del Task 3.**

## Cosa il Task 2 ha promesso al Task 4

COCOMO II stima come se tutto andasse bene, quindi i rischi si stimano a parte:
- privacy dei dati sanitari (certificati medici);
- ritardo rispetto all'inizio della stagione, perché il piano ha poco margine;
- cambi dei requisiti oltre il 5% previsto;
- incertezza della stima, che diventa una riserva nel prezzo.

## Due problemi che il Task 3 deve risolvere

1. **Margine di 0,3 mesi.** Livellare spostando i task sul percorso critico fa saltare la stagione.
2. **Picco della Construction.** Servono 6,0 persone medie con 5–6 sviluppatori, e il PM rientra negli 82,9 PM. Il sovraccarico c'è già prima di qualsiasi livellamento.

Sono le decisioni principali del Task 3 e vanno motivate (parte C, con B).
