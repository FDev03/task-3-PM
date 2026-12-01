# Decisioni della parte A

Formato in `comune/REGOLE.md`, sezione 4. Codici provvisori A1, A2… Francesco li rinumera da DEC-25 all'assemblaggio.

Stato al 23/11: **bozze da presentare al walkthrough di mercoledì 25/11**. I numeri si ricalcolano con:
- `python Francesco_A_Scope/script/wbs.py` → `dati/wbs.csv`, `dati/mappa_tabella57.csv`, `dati/dimensione_wp.csv`;
- `python Francesco_A_Scope/script/k7_reporting.py` → numeri di A8 e della slide 5.

Gli effort dei WP citati qui sono **indicativi**: dividono la matrice top-down di Marco tra i WP secondo `mappa_tabella57.csv` e servono solo a verificare le regole sulla dimensione (A5). La stima ufficiale di ogni WP è di Marco (B1), le persone nominali sono sue (B8). I riferimenti come "08/40" sono solo per noi e nel deck non compaiono.

---

### A1 (DEC-25) – Planning frame
- **Contesto:** prima della WBS il piano deve fissare il quadro in cui si decide: obiettivi, strategie e politiche, standard di lavoro, ambiente (08/4–8). Senza obiettivi precisi non si decide bene durante il progetto (08/5).
- **Alternative:**
  1. passare direttamente alla WBS, dando il quadro per scontato dal Task 2;
  2. riprendere dal Task 2 quello che è già deciso e aggiungere solo politiche, standard, ambiente e strumento.
- **Scelta:** 2.
  - **Obiettivi** (dal Task 2, invariati): piattaforma di 490 UFP con due blocchi opzionali, 82,9 PM, 17,7 mesi, 414,5 k€ di personale (415 k€ nel deck), release unica sulla durata nominale.
  - **Ciclo di vita:** MBASE/RUP a spirale, 4 fasi con le milestone LCO, LCA, IOC e PRR (Task 2), iterazioni di K6.
  - **Politiche:** nessun fornitore esterno di sviluppo, solo fornitori di servizi (provider di pagamento, servizio di prenotazione, email, cloud). Dati nell'UE per i certificati medici. Il cliente decide sui blocchi opzionali.
  - **Standard di processo e di prodotto:** convenzioni di codice Java e TypeScript controllate nella pipeline, revisione di ogni modifica prima del merge, ispezione dei documenti prima di ogni milestone (lezione 10), versionamento in Git con una baseline taggata a ogni milestone, documenti tecnici in inglese e manuali utente in italiano.
  - **Ambiente:** repository, integrazione continua, ambienti di test, staging e produzione su cloud UE (WP 1.1.6 e 2.1.2, costi di Marco in B10).
  - **Strumento:** K1.
  - **Calendario e partenza:** K2, inizio 1/2/2027. PRR nominale del Task 2 il 13/7/2028, nella baseline dopo il livellamento il 23/6/2028, prima della stagione del 1/9/2028.
  - **Task 1 e Task 2 fanno parte dell'Inception:** sono i WP 1.1.2 e 1.1.5, già completati.
- **Motivazione:** sono le quattro attività che la lezione 08 mette prima del piano operativo. Il Task 2 ha già fissato gli obiettivi: ripeterli darebbe la sensazione di rifare il lavoro, cambiarli violerebbe `DATI_DI_PARTENZA.md`. Le politiche spiegano scelte della WBS: niente fornitori di sviluppo vuol dire niente WP di acquisizione di componenti, solo l'attesa delle credenziali di un servizio.
- **Effetto sui numeri:** nessuno. Fissa i vincoli che le altre decisioni rispettano.
- **Dove compare:** slide 2, report slide 2.

### A2 (DEC-26) – Technique for building the WBS
- **Contesto:** la WBS si può costruire top-down, bottom-up, per analogia con un progetto simile o da un template standard (08/37). L'organizzazione non ha progetti nello sport (Task 2), quindi manca un progetto analogo.
- **Alternative:**
  1. top-down puro, partendo dal prodotto;
  2. per analogia: non abbiamo un progetto simile;
  3. template di WBS MBASE/RUP del manuale COCOMO II.2000 (Tabella 50, derivata dalla Tabella 49 di Royce) applicato così com'è;
  4. lo stesso template adattato al progetto.
- **Scelta:** 4.
  - **Teniamo:** le 7 attività (Management, Environment/CM, Requirements, Design, Implementation, Assessment, Deployment), i pacchetti di milestone (LCO, LCA, IOC, PRR), le versioni del Life Cycle Plan (LCO, LCA con il piano dettagliato della Construction, IOC con il piano dettagliato della Transition), le release alpha e beta.
  - **Riordiniamo:** il template mette l'attività al primo livello e la fase al secondo. Noi mettiamo la fase al primo (A3). I WP restano gli stessi (08/36).
  - **Togliamo:** gli elementi sui componenti COTS (non compriamo componenti, usiamo servizi), la pianificazione della generazione successiva e del pacchetto di manutenzione (fuori dal contratto, resta il passaggio alla manutenzione nel PRR), l'evolution plan.
  - **Aggiungiamo** quello che il template non sa del nostro progetto:
    - valutazione del framework front-end e revisione PVOL (promessa del Task 2);
    - ristima Post-Architecture a LCA (promessa del Task 2);
    - richiesta delle credenziali del servizio di prenotazione e milestone di ricezione (acquisizione da terzi);
    - spike sulle API di pagamento e prenotazione;
    - modello dei dati dei 16 file logici del Task 1;
    - migrazione dei dati dai fogli dell'associazione, pilota con la segreteria, formazione dei volontari;
    - WP separati per i due blocchi opzionali (A6).
- **Motivazione:**
  - Un template standard rende confrontabili i progetti, fa sì che i task importanti non si dimentichino e migliora la stima, perché molti metodi di stima conoscono il processo (08/38). Il nostro metodo, COCOMO II, è proprio uno di questi: la Tabella 57 divide l'effort per le stesse 7 attività del template.
  - Applicarlo così com'è sarebbe il peccato 5 (08/106). Senza adattarlo si pianificherebbe lavoro inutile e si dimenticherebbe quello specifico (peccato 4, 08/105).
  - Due voci aggiunte sono esattamente gli esempi di attività dimenticate del peccato 2 (08/103): l'allestimento dell'ambiente di lavoro (1.1.6, 2.1.2) e la conversione dei dati dal sistema precedente (4.1.2).
- **Effetto sui numeri:** ogni WP copre celle fase × attività × modulo della Tabella 57 (`dati/mappa_tabella57.csv`). Le celle sono coperte al 100%: 12.601 h assegnate su 12.601 h, nessuna cella scoperta. È il controllo che non manca lavoro.
- **Dove compare:** slide 3, report slide 3.

### A3 (DEC-27) – Decomposition criterion (K4)
- **Contesto:** il criterio di scomposizione decide cosa vedono gli stakeholder ai livelli alti. I summary task servono solo a comunicare e devono essere significativi per chi li legge (08/33, 08/35).
- **Alternative** (criteri della lezione 08, 08/34):
  1. per fasi;
  2. per release;
  3. per funzioni (i moduli A–F del Task 1);
  4. per parti (componenti del prodotto);
  5. per obiettivi;
  6. geografico.
- **Scelta:** tre criteri, uno per livello.
  - **Livello 1, fasi:** Inception, Elaboration, Construction, Transition.
  - **Livello 2, release interne (iterazioni):** I1, E1, E2, C1, C2, C3, T1, T2. In Construction ogni iterazione chiude con una release (alpha 1, alpha 2, beta).
  - **Livello 3, funzioni:** un WP per modulo dove il lavoro è di un modulo (requisiti in E1, sviluppo in C), altrimenti WP trasversali (gestione, ambiente e integrazione, rilascio).
  - Codici `fase.iterazione.WP`: 3.2.2 è il modulo C nella seconda iterazione della Construction.
- **Motivazione:**
  - Le fasi al primo livello coincidono con le milestone e con le cifre consegnate nel Task 2. L'effort dei WP di ogni fase torna esattamente: 4,22 / 16,86 / 53,39 / 8,43 PM contro 4,2 / 16,9 / 53,4 / 8,4. Il cliente e la direzione seguono l'avanzamento sui summary task, il team sui WP (08/33).
  - Le iterazioni al secondo livello sono le decisioni di K6 (Marco). In Construction raggruppano i moduli per dipendenza e rischio.
  - I moduli al terzo livello vengono dalla misura del Task 1: ogni WP di modulo ha il suo numero di processi elementari da completare.
  - **Scartati:**
    - per release al primo livello: c'è una sola release esterna;
    - per funzioni al primo livello: gestione, integrazione e milestone finirebbero sparse in sei rami, e il percorso verso LCA e IOC non si vedrebbe;
    - per parti: i componenti si conoscono solo dopo l'architettura, cioè a LCA;
    - per obiettivi: nessun obiettivo di prestazione guida il progetto;
    - geografico: una sola sede.
  - I WP non cambiano tra una scomposizione e l'altra (08/36): una vista per modulo si ottiene dagli stessi WP con la colonna `modulo`, per esempio per il cliente che vuole il costo di un modulo.
- **Effetto sui numeri:** 12 summary task (4 fasi e 8 iterazioni), 55 WP, 8 milestone, 3 livelli.
- **Dove compare:** slide 3 e 4, report slide 3 e 4.

### A4 (DEC-28) – Explicit management and integration work packages
- **Contesto:** il lavoro di gestione è lavoro del progetto (08/43), e la Tabella 57 gli dà dal 10 al 14% di ogni fase. L'integrazione è una parte importante dei 11,1 PM di diseconomia di scala del Task 2 (slide 14).
- **Alternative:**
  1. gestione e integrazione distribuite dentro i WP tecnici, come costo nascosto;
  2. un unico WP di gestione per tutto il progetto, come nell'esempio della lezione (1.0 Project Management);
  3. WP espliciti in ogni iterazione.
- **Scelta:** 3.
  - **11 WP di gestione:** gestione e controllo di ogni iterazione, più i WP che producono le versioni del Life Cycle Plan e i pacchetti di milestone (1.1.7, 1.1.8, 2.2.8, 3.3.8, 4.2.4). Valgono 1.408 h, l'11,2% dell'effort (1.388 h di Management e le 19 h di Deployment dell'Inception, che il template mette nel piano di sviluppo).
  - **3 WP di integrazione**, uno per release: 3.1.4 alpha 1, 3.2.4 alpha 2, 3.3.6 beta. Contengono Assessment ed Environment/CM della Construction: 2.354 h, cioè 15,5 PM.
- **Motivazione:**
  - Un WP di gestione per iterazione si controlla insieme al lavoro che gestisce. Un solo WP per tutto il progetto durerebbe 17,7 mesi e non direbbe niente a nessuna status meeting.
  - Se l'integrazione non è un WP non si vede, non ha un responsabile e non si controlla. La lezione dice che le risorse e il budget si collegano ai WP (08/39).
  - I 15,5 PM dei WP di integrazione bastano a contenere gli 11,1 PM di diseconomia, che COCOMO spalma su tutte le attività. Non si aggiunge niente: le ore vengono dalle celle della Tabella 57, senza doppio conteggio.
- **Effetto sui numeri:** nessuno sul totale (82,9 PM). Rende visibili 1.408 h di gestione e 2.354 h di integrazione.
- **Dove compare:** slide 3 e 4, report slide 3.

### A5 (DEC-31) – Size of the work packages and level of detail
- **Contesto:** WP troppo grandi non si controllano, WP troppo piccoli portano micromanagement (08/39). Le regole sono la 8/80, il reporting period e "if it's useful" (08/40–41). Applicata a tutto, la 8/80 dà 12.601 h ÷ 80 h = almeno **158 WP**.
- **Alternative:**
  1. tutto il progetto a livello 8/80, cioè almeno 158 WP pianificati 18 mesi prima;
  2. tutto a livello di modulo e fase, con WP da centinaia di ore anche nel lavoro delle prossime settimane;
  3. dettaglio secondo l'orizzonte (rolling wave).
- **Scelta:** 3.
  - **Dettagliati adesso (24 WP):** Inception e prima iterazione dell'Elaboration (E1, circa 10 settimane dopo LCO). Ogni WP dura al massimo 10 giorni lavorativi (reporting period, K7) e vale almeno 8 h. Vanno da 8 a 135 h, 77 h in media, per il 15% delle ore.
  - **Pacchetti di pianificazione (31 WP):** E2, Construction e Transition, uno per modulo o per attività trasversale in ogni iterazione. Vanno da 34 a 1.124 h, 346 h in media.
  - **Chi li dettaglia e quando:**
    - E2 alla fine di E1, nel WP 2.1.1;
    - la Construction a LCA, nel WP 2.2.8, che usa la ristima Post-Architecture;
    - la Transition a IOC, nel WP 3.3.8.

    Sono le versioni LCA e IOC del Life Cycle Plan previste dal template (Tabella 50).
  - **Come si monitora un pacchetto:** un pacchetto non si esegue mai così com'è, perché si dettaglia prima di iniziare. Fino ad allora serve a stima, risorse e budget, alla stessa granularità del budget (08/39). Il suo criterio di completamento diventa quello del summary task che lo sostituisce. Per i moduli la misura di avanzamento è la quota di processi elementari del Task 1 completati, un punto di stato concreto a ogni status meeting (08/41).
- **Motivazione:**
  - Peccato 7 (08/108): il piano macro va fatto da un capo all'altro subito, quello di dettaglio solo poche settimane alla volta, "just in time". 158 WP decisi oggi diventerebbero un piano da scaffale (peccato 6, 08/107).
  - Il dettaglio dei pacchetti ha bisogno di quello che si sa solo dopo: il framework (fine E1), l'architettura e la ristima (LCA), la beta (IOC).
  - Nel dettaglio usiamo la 8/80 nella forma della durata, da 1 a 10 giorni (08/40). Un WP di una persona arriva così a 76 h, dentro il limite di 80. I WP dettagliati oltre 80 h (11 su 24) sono di almeno due persone, nel piano iniziale nessuno supera i 10 giorni, e dividerli non renderebbe più facile né stimarli né assegnarli né controllarli: regola "if it's useful".
  - Ogni WP ha al massimo due ruoli e un solo responsabile, perché i WP grandi assegnati a molte persone perdono la responsabilità (08/41). Dopo il livellamento le persone su un WP possono essere di più (fino a 6, decisioni C5 e C6), ma il responsabile resta uno.
- **Effetto sui numeri:** 55 WP invece di almeno 158. 24 dettagliati, tutti entro i 10 giorni nel piano iniziale con le persone ipotizzate in `dimensione_wp.csv`. I WP di gestione sono l'eccezione: durano per costruzione quanto l'iterazione che gestiscono.
- **Eccezione dopo il livellamento (aggiunta l'1/12):**
  - **Cosa succede:** nella baseline di Giorgio 10 dei 22 WP dettagliati non di gestione durano 11–15 giorni lavorativi. Le ore non cambiano, ma sono distribuite su più giorni con una quota giornaliera più bassa. Sarebbero "iniziati" a due status meeting di fila, cosa che la regola del reporting period vieta. Il WP 1.1.2 (requisiti e misura, il Task 1) dura 13 giorni ma è già completato, quindi non conta.
  - **La 8/80 resta rispettata:** nessuno lavora più di 76 h su uno di questi WP.
  - **Ogni WP che lavora con più persone ha comunque un solo responsabile.** I ruoli per WP restano al massimo due, ma dopo il livellamento le persone possono essere fino a 6, quindi va detto chi risponde del WP.
  - **Alternative:** dividerli ora in due WP ciascuno (10 WP in più, dipendenze e livellamento da rifare), oppure tenerli e dare a ognuno un punto di controllo al primo status meeting.
  - **Scelta:** il punto di controllo. Dividerli adesso, per lavoro che parte tra due mesi, è dettaglio troppo presto (peccato 7, 08/108). La regola serve a non avere un WP "iniziato" senza sapere a che punto è (08/40), e il punto di controllo risponde a questo. Se un WP lo manca, si divide a quella riunione (rolling wave).

  | WP | Durata iniziale → baseline | Persone | Max h a persona | Punto di controllo al primo status meeting |
  |---|---|---|---|---|
  | 1.1.1 Operational concept | 9 → 12 | 4 | 54 | prima bozza di obiettivi e utenti mandata al direttivo |
  | 1.1.6 Environment and CM scoping | 8 → 12 | 1 | 64 | strumenti e regole di branching scelti |
  | 2.1.2 Development environment | 7 → 15 | 5 | 51 | repository e pipeline di build funzionanti |
  | 2.1.3 Requirements baseline A | 5 → 13 | 6 | 30 | metà dei processi elementari del modulo scritti come use case |
  | 2.1.4 Requirements baseline B | 5 → 14 | 4 | 31 | come sopra |
  | 2.1.5 Requirements baseline C | 7 → 15 | 6 | 33 | come sopra |
  | 2.1.6 Requirements baseline D | 6 → 15 | 5 | 34 | come sopra |
  | 2.1.9 Front-end framework evaluation | 7 → 13 | 5 | 43 | candidati e criteri di valutazione scelti |
  | 2.1.15 Payment provider spike | 5 → 11 | 3 | 16 | account sandbox e chiavi funzionanti |
  | 2.1.16 Data model | 9 → 13 | 3 | 76 | metà dei file logici modellati |
- **Dove compare:** slide 5, report slide 5.

### A6 (DEC-29) – Optional blocks in the WBS
- **Contesto:** il Task 1 ha due blocchi opzionali (prenotazioni +13 UFP, news e sponsor +41 UFP) e il Task 2 ne ha dato il costo (+10 k€ e +32 k€, DEC-23). Toglierli spetta al cliente.
- **Alternative:**
  1. blocchi dentro i WP dei moduli D e F;
  2. WP separati e marcati.
- **Scelta:** 2, con `opzionale` = `booking` o `news` in `wbs.csv`.
  - **booking:** 2.1.12 richiesta delle credenziali, 2.1.13 milestone, 2.1.14 spike sull'API, 3.3.3 integrazione con il servizio di prenotazione;
  - **news:** 3.3.5 news e sponsor.
  - Tutti in C3, l'ultima iterazione (K6).
- **Motivazione:**
  - Il cliente può togliere un blocco senza toccare il resto del piano.
  - Giorgio può usare il rinvio di un blocco come ultima leva del livellamento (C5), con l'approvazione del cliente.
  - Marco vede l'effetto sul percorso critico: nel suo esempio passa per l'attesa delle credenziali.
- **Effetto sui numeri:**
  - I WP marcati valgono **175 h** (booking) e **394 h** (news), il 57% e il 40% dei costi di blocco del Task 2 (304 h e 973 h).
  - La differenza non è un errore. Il costo di blocco del Task 2 è marginale: comprende la diseconomia di scala e la quota di gestione, integrazione e test di tutto il progetto.
  - Al cliente si continua a dire 10 k€ e 32 k€. Il piano dice quale lavoro sparisce dal calendario.
  - Anche le baseline dei requisiti D e F (2.1.6, 2.1.8) e l'integrazione della beta (3.3.6) contengono una piccola parte dei blocchi. Se il cliente li toglie, Marco ne riduce la stima.
- **Dove compare:** slide 4 (colore dei blocchi) e descrizioni dei task, report slide 4.

### A7 (DEC-30) – Format and position of the task descriptions (K5)
- **Contesto:** il prof chiede esplicitamente "all the relevant task descriptions". La WBS testuale è la forma facile da usare (08/28, 08/30).
- **Alternative:**
  1. solo ID e nome;
  2. i campi del piano operativo più quelli per il controllo;
  3. tutti i campi, descrizione compresa.
  Per la posizione: nel deck principale (opzione 1 del README) o in appendice (opzione 2).
- **Scelta:**
  - **Campi in slide:** ID, nome, deliverable, criterio di completamento, effort (PM), durata (giorni lavorativi), predecessori con tipo e lag, risorse (ruolo e %). La descrizione di 1–3 frasi va nel report e in `wbs.csv`.
  - **Marcature a colore:** blocco opzionale e pacchetto di pianificazione.
  - **Posizione: appendice del report.** Così ha deciso il gruppo il 30/11. La tabella (63 righe: 55 WP e 8 milestone) si genera con `python comune/controlli.py --genera-descrizioni` e va nel .docx in `report/appendice_descrizioni.md`, divisa negli stessi 6 gruppi di prima, ognuno con il suo paragrafo. Nel deck la slide 4 rimanda all'appendice del report.
  - **Prima scelta, superata:** 6 slide di appendice nel deck, 10–11 righe per slide.
- **Motivazione:**
  - Durata, risorse e relazioni con gli altri task sono le caratteristiche di ogni task che la lezione chiede al piano operativo (08/9).
  - Il deliverable e il criterio servono al monitoraggio, l'effort alla stima bottom-up, le risorse alla definizione del team (08/31).
  - In 8 colonne la descrizione renderebbe la tabella illeggibile, e nel report c'è spazio.
  - L'appendice, perché il README fissa il limite dell'opzione 1 a 30–40 WP e noi ne abbiamo 55. Il numero non dipende da troppo dettaglio. Il minimo dei WP dettagliati lo fissa il reporting period (22 WP non di gestione, A8), e i pacchetti sono già al livello più grosso utile (un modulo per iterazione).
  - Nel report c'è spazio per tutte le righe senza scendere sotto un corpo leggibile, e il deck resta di 16 slide.
  - Durata e risorse vengono dalla baseline dopo il livellamento (`piano_livellato.csv` e `assegnazioni.csv` di Giorgio), non dal piano iniziale.
- **Effetto sui numeri:** nessuna slide di appendice nel deck. Il report ha un'appendice di 6 tabelle.
- **Dove compare:** slide 4 (rimando), report slide 4 e appendice del report.

### A8 (DEC-32) – Reporting period (K7)
- **Contesto:** l'intervallo tra due status meeting fissa la durata massima dei WP (regola del reporting period, 08/40) e i punti di controllo per il Task 4. Lo status meeting serve a valutare l'avanzamento e a trovare problemi (lezione 10).
- **Alternative:** ogni settimana, ogni due settimane, ogni mese. Calcolo con `script/k7_reporting.py`, un'ora a riunione con le 4,7 persone medie.

  | Periodo | Riunioni | Ore di riunione | % di Management | Durata max WP | WP dettagliati necessari |
  |---|---|---|---|---|---|
  | 1 settimana | 70,8 | 332 h | 23,9% | 5 gg (38 h a persona) | 40 |
  | **2 settimane** | **35,4** | **166 h** | **11,9%** | **10 gg (76 h a persona)** | **22** |
  | 4 settimane | 17,7 | 83 h | 6,0% | 20 gg (152 h a persona) | 22 |

- **Scelta:** status meeting **ogni due settimane**, più le review alle milestone (LCO, LCA, IOC, PRR) e la demo di fine iterazione.
- **Motivazione:**
  - Con due settimane la regola del reporting period e la 8/80 coincidono: un WP di una persona dura al massimo 10 giorni e vale al massimo 76 h, dentro le 80.
  - Ogni settimana raddoppia le riunioni e quasi raddoppia i WP dettagliati (da 22 a 40): micromanagement (08/39) che consuma un quarto dell'effort di gestione.
  - Ogni mese costa meno, ma un WP potrebbe restare "iniziato" per quattro settimane prima che il ritardo emerga. Con un margine di 25 giorni lavorativi sulla stagione (K2) un mese di ritardo non visto lo consuma quasi tutto.
  - Due periodi per mese di calendario (20 giorni = 1 PM, K2): la curva dei costi mensile di Giorgio e l'earned value si leggono ogni due status meeting.
- **Effetto sui numeri:** 35 status meeting, 166 h dentro le 1.388 h di Management, nessun effort aggiunto. Durata massima di un WP dettagliato: 10 giorni lavorativi.
- **Dove compare:** slide 5 (e slide 16 di Marco, cosa passa al Task 4), report slide 5.
