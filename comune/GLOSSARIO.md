# Glossario dei termini del deck

Il deck usa i termini in inglese come li usa il prof nelle lezioni 08 (Planning) e 10 (Management and control). Ogni concetto ha **un solo nome** in tutto il deck: se una parte scrive "float" e un'altra "slack", sembrano due cose diverse.

## Convenzioni di scrittura nel deck

- Decimali con il punto: **70.3 PM**, non 70,3. Migliaia con la virgola: **12,601 hours**.
- Unità: **PM** (person-month, 152 hours), **person-hours**, **working days**, **months from the start**.
- Euro: **€415k** nel testo, cifre intere nelle tabelle di budget.
- Moduli con lettera e nome del Task 1: **A Configuration and access**, **B Members and certificates**, **C Teams and sports activity**, **D Facilities**, **E Fees and payments**, **F Public portal**.
- Fasi: **Inception**, **Elaboration**, **Construction**, **Transition** (iniziale maiuscola).
- Milestone: **LCO**, **LCA**, **IOC**, **PRR**, spiegate per esteso alla prima occorrenza.
- Decisioni: **DEC-25**, **DEC-26**… (rinumerate da Francesco all'assemblaggio).

## Termini

| Termine nel deck | Significato | Da non usare |
|---|---|---|
| Work Breakdown Structure (WBS) | Scomposizione del progetto nei suoi componenti | task tree |
| work package (WP) | Foglia della WBS: lavoro reale, non scomposto oltre | activity, leaf task |
| summary task | Nodo della WBS che raggruppa WP, serve solo per comunicare | parent task, phase task |
| task list | La WBS in forma testuale | – |
| decomposition by phases / by parts / by functions / by releases | Criteri di scomposizione | – |
| milestone | Evento rilevante a durata nulla | checkpoint, gate |
| precedence constraint | Vincolo tra due WP | link, relation |
| finish-to-start (FS), start-to-start (SS), finish-to-finish (FF), start-to-finish (SF) | Tipi di vincolo | – |
| lag | Ritardo tra due task legati da un vincolo | delay, gap |
| effort | Lavoro necessario, in PM o person-hours | work, cost |
| duration | Tempo per completare il task, in working days | effort (sono diversi) |
| early start (ES), early finish (EF), late start (LS), late finish (LF) | Date della schedulazione | – |
| forward pass / backward pass | Le due passate sulla rete | – |
| total slack | Ritardo massimo senza spostare la fine del progetto | float, buffer |
| free slack | Ritardo massimo senza spostare nessun altro task | – |
| critical path / critical task | Sequenza dei task con slack nullo | – |
| ASAP, ALAP | As Soon / As Late As Possible: posizionamento di un task | – |
| initial schedule | Piano prima dell'allocazione delle risorse | draft plan |
| Gantt chart | Grafico a barre dei task nel tempo | timeline |
| resource allocation | Assegnazione delle risorse ai WP | staffing (solo se si parla di COCOMO) |
| limited / unlimited / economic resources | Tipi di risorse | – |
| over-allocation / under-allocation | Più o meno risorse del disponibile | – |
| resource leveling | Risoluzione dei conflitti di allocazione | levelling, smoothing |
| task delay, task splitting, non-uniform allocation, adding resources | Metodi di livellamento | – |
| baseline | Piano di riferimento dopo il livellamento | final plan |
| cost baseline | Curva cumulata dei costi pianificati | – |
| budget at completion (BAC) | Costo totale pianificato a fine progetto | total budget |
| budgeted cost of work scheduled (BCWS), earned value | Grandezze dell'earned value (lezione 10) | – |
| status meeting, reporting period | Riunione di avanzamento e intervallo tra due riunioni | – |
| 8/80 rule | Un WP sta tra 8 e 80 person-hours | – |
| risk reserve | Riserva per i rischi, calcolata nel Task 4 | contingency (a meno che non lo usi il Task 4) |
