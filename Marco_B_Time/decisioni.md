# Decisioni della parte B

Formato in `comune/REGOLE.md`, sezione 4. Codici provvisori B1, B2… Francesco li rinumera da DEC-25 all'assemblaggio.

Stato all'1/12: la WBS è quella congelata da Francesco (uguale alla bozza su cui sono state fatte le stime), la baseline è quella livellata da Giorgio (Delivery 6, 340 giorni lavorativi, PRR 23/6/2028). Le date delle milestone e i costi qui sotto sono quelli della baseline.

---

### B1 (DEC-35) – Method for estimating the work packages
- **Contesto:** servono effort e durata di ogni WP. Il Task 2 ha validato una sola stima, quella di COCOMO II (82,9 PM con le fasi esterne), non una per WP.
- **Alternative:**
  1. solo bottom-up, WP per WP;
  2. solo top-down;
  3. top-down con un controllo bottom-up a campione.
- **Scelta:** 3.
  - Top-down: l'effort COCOMO II si divide per fase e attività (manuale COCOMO II.2000, Tabella 57) e per modulo (quota di UFP del Task 1).
  - Management, Environment/CM e Deployment restano trasversali.
  - Ogni cella si divide tra i WP che la coprono secondo `mappa_tabella57.csv` di Francesco (fa parte della WBS): prima le ore fisse (revisione PVOL 16 h, richiesta delle credenziali 8 h), poi il resto in proporzione ai pesi.
  - Controllo bottom-up su un campione di 9 WP dell'iterazione E1, quelli dettagliati e più vicini (rolling wave, A5): le sei baseline dei requisiti, i due spike e la valutazione del framework. È una stima per giudizio del team, con ipotesi esplicite (`script/stime.py`, `dati/controllo_bottomup.csv`):
    - baseline del modulo = processi del Task 1 × 4 h (2 h di flussi dell'ARC, 1 h di criteri di accettazione del TST, 1 h di revisione) + 10 h di workshop e approvazione;
    - spike = 5 giorni di uno sviluppatore;
    - valutazione = 3 framework × 2 persone × 2 giorni di prototipo, più un giorno di confronto per 2 persone.
  - Le ipotesi orarie sono del team e vanno confermate da Marco prima del walkthrough.
- **Motivazione:**
  - Il top-down rispetta il totale validato e la diseconomia di scala (11,1 PM che sei stime separate perderebbero, Task 2 slide 14).
  - La WBS serve anche alla stima bottom-up (08/31). Il confronto dice se la WBS ha dimenticato lavoro (08/103, peccato 2) o se COCOMO è prudente.
  - Presentata come la matrice componente × fase della lezione 06 (06/12).
- **Effetto sui numeri:** totale 82,90 PM = 12.601,1 h = 414.510 € (12.601,1 h × 5.000/152 €/h), uguale al Task 2. Trasversali 18,76 PM. Bottom-up sul campione **638 h contro 652 h top-down (−2,1%)**. Per singolo WP lo scarto va da −11% (modulo C) a +12% (modulo A). Il top-down divide per UFP, il bottom-up conta i processi: A ha più processi per UFP (17 processi per 74 UFP), C meno (22 per 117). Sul totale i due metodi si compensano, quindi si tiene il top-down, che è la stima validata. La differenza per modulo è un'indicazione per il dettaglio di E2 e per la ristima a LCA.
- **Dove compare:** slide 7, report slide 7.

### B2 (DEC-36) – Calendar and working hours
- **Contesto:**
  - Un PM vale 152 h con ferie e festivi già esclusi (Task 2).
  - Lo strumento vuole un calendario reale. Se usa 8 h × 21 giorni e in più chiude agosto, ferie e festivi contano due volte.
- **Alternative:**
  1. 8 h al giorno, nessun festivo (168 h al mese: il piano si accorcia per niente);
  2. 8 h al giorno con festivi e chiusure (il piano si allunga per niente);
  3. calendario reale con una giornata "effettiva" tarata in modo che l'anno dia 12 × 152 = 1.824 h.
- **Scelta:** 3.
  - Lunedì–venerdì, festività nazionali e chiusure collettive (due settimane ad agosto, 24–31 dicembre): 239 giorni nel 2027, 238 nel 2028.
  - **7,6 ore effettive al giorno**, quindi 20 giorni lavorativi = 1 PM.
- **Motivazione:**
  - Peccato 2 di McConnell (08/103): un piano deve contenere ferie e assenze, ma una volta sola.
  - Le 0,4 h al giorno che mancano alle 8 coprono le assenze individuali, che non sono nel calendario.
- **Effetto sui numeri:**
  - 1.816 h per persona nel 2027 (−0,4% rispetto a 1.824).
  - Durata di un WP = ore ÷ (persone × 7,6).
  - Il piano del Task 2 (17,7 mesi) diventa 353,9 giorni lavorativi.
  - Agosto ha 12 giorni lavorativi e dicembre 16.
- **Dove compare:** slide 8, report slide 8.

### B3 (DEC-37) – Number of iterations per phase (K6)
- **Contesto:** il RUP organizza ogni fase in iterazioni. Il numero decide la struttura della WBS della Construction (Francesco) e i punti di controllo.
- **Alternative:** Construction con 2, 3 o 6 iterazioni. Elaboration con 1 o 2.
- **Scelta:**
  - Inception 1.
  - Elaboration 2 (E1, E2).
  - Construction 3: C1 = A + B (160 UFP), C2 = C + E (176), C3 = D + F (154), che finisce con la beta = IOC.
  - Transition 2: T1 pilota e migrazione, T2 formazione e avvio.
- **Motivazione** (regole 08/56–59):
  - Inception: sistema nuovo, nessun sistema da analizzare.
  - Elaboration: rischi architetturali (framework da scegliere, due integrazioni esterne, dati sanitari, dominio nuovo per l'azienda).
  - Construction: 3 incrementi bilanciati e ordinati per dipendenze. Con 6 si integrerebbe sei volte, con 2 il riscontro arriverebbe tardi.
  - Transition: beta test con l'associazione.
  - Alpha e beta sono le release della WBS MBASE/RUP (Tabella 50).
- **Effetto sui numeri** (giorni lavorativi). Con la WBS le ore delle iterazioni sono note, quindi i riferimenti COCOMO per iterazione si dividono in proporzione alle ore (a squadra costante nella fase):
  - riferimenti: I1 35, E1 51, E2 56, C1 55, C2 60, C3 62, T1 15, T2 20;
  - piano iniziale (CPM senza risorse): I1 34, E1 25, E2 44, C1 59, C2 60, C3 54, T1 18, T2 20;
  - baseline livellata di Giorgio: I1 38, E1 33, E2 50, C1 54, C2 58, C3 67, T1 19, T2 21 (340 giorni, 17,0 mesi).
- **Dove compare:** slide 8, report slide 8 (e la struttura della WBS, slide 3–4).

### B4 (DEC-38) – Complexity increments of 5%
- **Contesto:** la lezione 08 (56–59) permette di aumentare la durata del 5% per ogni fase "complessa".
- **Alternative:**
  1. +5% su Elaboration (e su Inception);
  2. nessun incremento.
- **Scelta:** 2. Le condizioni di complessità servono a scegliere il numero di iterazioni (B3), ma non allungano la durata.
- **Motivazione:**
  - La durata viene da COCOMO II, che misura già la novità del prodotto (PREC), l'esperienza del team (PREX) e la volatilità della piattaforma (PVOL). Aggiungere il 5% conterebbe due volte gli stessi fattori.
  - La Construction non soddisfa nessuna condizione: c'è un ambiente di test separato, il team è in una sola sede e conosce la tecnologia.
  - Con una sola release non si applica nemmeno il +15% della Transition.
  - L'incertezza resta un rischio del Task 4 (riserva), non si nasconde nel piano.
- **Effetto sui numeri:** nessuno, 17,7 mesi. La regola del prof aumenta del 5% la durata *totale* del progetto per ogni fase complessa: con la sola Elaboration sarebbero 0,9 mesi (17,7 × 5%), tre volte il margine di 0,3 mesi sulla stagione.
- **Dove compare:** slide 8, report slide 8.

### B5 (DEC-33) – Dependencies and lags
- **Contesto:** la rete deve contenere solo i vincoli necessari tra WP, senza pensare alle risorse (08/46–51).
- **Alternative:**
  1. solo FS;
  2. FS, SS e FF con lag dove servono.
- **Scelta:** 2.
  - FS di default.
  - SS con lag per il lavoro che si sovrappone (architettura dopo una prima base di requisiti).
  - FF con lag per verifiche che finiscono dopo ciò che verificano.
  - FS con lag per le attese di terzi (credenziali API di prenotazione, circa 10 gg, da verificare).
  - SF non usato.
- **Motivazione:** solo FS allungherebbe il piano in modo artificiale, e il margine è di poche settimane. Il lag modella l'attesa, che è durata senza effort (08/52).
- **Effetto sui numeri:**
  - 110 vincoli: 77 FS, 13 SS, 20 FF, nessun SF. 26 hanno un lag. Ognuno ha il suo motivo in `dati/dipendenze.csv`.
  - I WP di gestione di ogni iterazione iniziano con l'iterazione (FS) e finiscono con il suo ultimo WP (FF): sono lavoro "di livello" (A5), quindi sono critici per costruzione. Nel deck si guarda il **percorso critico tecnico**.
  - Il piano iniziale dura **314 giorni lavorativi (15,7 mesi)**, dal 1/2/2027 al 17/5/2028.
  - L'attesa delle credenziali (lag di 10 giorni) ha solo 2 giorni di slack: un ritardo del fornitore di più di 2 giorni sposta la fine di E1.
- **Dove compare:** slide 6 e 9, report slide 6 e 9.

### B6 (DEC-34) – Milestones
- **Contesto:** le milestone misurano l'avanzamento a grana grossa e fissano i punti di controllo (08/49).
- **Alternative:**
  1. solo le 4 del ciclo di vita;
  2. le 4 più quelle promesse nel Task 2 e le release interne.
- **Scelta:** 2.
  - LCO, LCA, IOC, PRR.
  - Framework scelto (avvia la revisione PVOL).
  - Credenziali API di prenotazione (acquisizione da terzi).
  - Alpha 1 e Alpha 2.
  - La ristima Post-Architecture è un WP che finisce in LCA.
  - L'inizio della stagione è una scadenza, non una milestone del progetto.
- **Motivazione:** mantiene le promesse del Task 2 (slide 18, punti 4 e 5) e dà al Task 4 un punto di controllo ogni 2–3 mesi.
- **Effetto sui numeri.** Date della **baseline livellata** di Giorgio (`piano_livellato.csv`, `milestones.csv`), in giorno lavorativo e mese dall'inizio (mese = 20 giorni lavorativi). Tra parentesi il piano iniziale:

  | Milestone | Giorno | Mese | Data (baseline) | Piano iniziale |
  |---|---|---|---|---|
  | LCO | 38 | 1,9 | 24/3/2027 | 18/3/2027 |
  | Framework scelto | 55 | 2,8 | 19/4/2027 | 30/3/2027 |
  | Credenziali ricevute | 57 | 2,9 | 21/4/2027 | 5/4/2027 |
  | LCA | 121 | 6,1 | 21/7/2027 | 25/6/2027 |
  | Alpha 1 | 175 | 8,8 | 19/10/2027 | 30/9/2027 |
  | Alpha 2 | 233 | 11,7 | 20/1/2028 | 4/1/2028 |
  | IOC | 300 | 15,0 | 26/4/2028 | 21/3/2028 |
  | PRR | 340 | 17,0 | 23/6/2028 | 17/5/2028 |

  Il PRR cade 39 giorni lavorativi prima della stagione (1/9/2028), 14 giorni prima della data nominale del Task 2 (13/7/2028).
- **Dove compare:** slide 6, 10 e 16, report slide 6, 10 e 16.

### B7 (DEC-39) – Positioning of non-critical work packages
- **Contesto:** un WP con slack si può mettere ASAP o ALAP. Si sceglie guardando rischi, flusso di cassa e saturazione delle risorse (08/81–84).
- **Alternative:**
  1. tutto ASAP (default dello strumento);
  2. ASAP per i rischi, ALAP dove conviene.
- **Scelta:** 2. ASAP per tutto, tranne due WP in ALAP:
  - **ASAP per rischio:**
    - richiesta delle credenziali (2.1.12) e spike su prenotazioni e pagamenti (2.1.14, 2.1.15);
    - revisione PVOL (2.1.11): ha 50 giorni di slack ma resta ASAP, perché il Task 2 l'ha promessa alla scelta del framework;
    - modulo E dei pagamenti (3.2.3, 18 giorni di slack).
  - **ALAP per saturazione** di architetti e sviluppatori, che negli stessi giorni lavorano sul percorso critico:
    - piano di deployment (2.2.7, 7 giorni di slack, durante la baseline architetturale);
    - preparazione della Transition (3.3.7, 8 giorni, durante l'integrazione della beta).
- **Motivazione:**
  - Un rischio scoperto presto si assorbe con lo slack, uno scoperto tardi no.
  - Il flusso di cassa non decide niente: quasi tutto il costo è personale, che si paga comunque.
  - Spostare in avanti due WP senza rischio libera persone proprio quando servono ai WP critici, e lascia a Giorgio spazio per livellare.
- **Effetto sui numeri:** nessuno sulla fine (gli ALAP usano solo slack). Sposta 77 h di ARC+DEV (2.2.7) e 244 h (3.3.7) verso la fine delle loro iterazioni.
- **Dove compare:** slide 10, report slide 10.

### B8 (DEC-40) – Nominal people per work package
- **Contesto:** la durata di un WP dipende da quante persone ci lavorano (durata ≠ effort, 08/52). Prima del livellamento si usa un numero "nominale".
- **Alternative:**
  1. tutti i WP con le persone medie della fase;
  2. persone per tipo di WP, con le disponibilità dei ruoli di K3.
- **Scelta:** 2 (`script/stime.py`, dizionario `PERSONE`). Le persone sono la somma delle disponibilità dei ruoli: PM vale 0,7, ARC, DEV e TST valgono 1. Per tipo di WP:
  - **WP dettagliati (I1, E1):** il minimo che tiene il WP entro 10 giorni lavorativi (K7), una persona per ruolo indicato in `wbs.csv`. Per esempio la baseline del modulo C (110 h, ARC+TST) ha 2 persone e dura 7 giorni.
  - **Construction:** una coppia ARC+DEV per modulo e una coppia TST+DEV per l'integrazione. Così in C1 il piano usa 2 ARC, 3 DEV e 1 TST, esattamente il team di K3. Il modulo C (1.124 h) ha un DEV in più.
  - **Transition:** i 3 DEV su installazione e correzioni, coppie sul resto. Il collaudo del rilascio (4.2.3) ha l'unico tester e dura 20 giorni.
  - **Gestione:** durano quanto la loro iterazione. Le persone sono effort ÷ (durata × 7,6), tra 0,31 e 0,66 del PM (sotto il suo 70%).
- **Motivazione:**
  - WP piccoli con poche persone tengono la responsabilità (08/41) e rispettano il reporting period.
  - In Construction il piano iniziale è già vicino al team reale, così il livellamento lavora sulle eccezioni.
- **Effetto sui numeri** (persone medie e massime nel piano iniziale, contro il profilo del Task 2):

  | Fase | Media | Massimo | Task 2 |
  |---|---|---|---|
  | Inception | 2,4 | 6,7 | 2,4 |
  | Elaboration | 4,9 | **17,5** | 3,2 |
  | Construction | 6,2 | 9,6 | 6,0 |
  | Transition | 4,4 | 6,6 | 4,8 |

  - Il picco dell'Elaboration viene dalle sei baseline dei requisiti in parallelo: nessun vincolo logico le mette in fila, e i vincoli non guardano le risorse. Per questo E1 dura 25 giorni invece di 51, e il piano iniziale finisce in 15,7 mesi invece di 17,7.
  - **Anche il PM è sovraccarico in C3:** la gestione (0,57) e il piano della Transition (3.3.8, 0,7) si sovrappongono per 22 giorni, quindi 1,27 contro 0,7.
  - **Esito del livellamento (Giorgio):** 340 giorni lavorativi, 17,0 mesi, nessuna sovrallocazione con i 6,7 FTE di K3. E1 passa da 25 a 33 giorni, il picco iniziale era 17,3 FTE.
  - **Messaggio per Giorgio (prima del livellamento):** il livellamento deve ridare in E1 circa i 26 giorni che il piano senza risorse "guadagna". Il lavoro di E1 (1.219 h) con i 2 ARC e il TST di K3 non sta in meno di circa 50 giorni.
- **Dove compare:** slide 8 e 10, report slide 8 e 10.

### B9 (DEC-50) – What we hand over to Task 4
- **Contesto:** il controllo del progetto (lezione 10) e il piano dei rischi del Task 4 partono dalla baseline. Bisogna dire cosa controllare, quando e con quale riferimento.
- **Alternative:**
  1. passare solo il Gantt e il BAC;
  2. passare anche i punti di controllo: percorso critico, milestone, reporting period, curva dei costi pianificati e la posizione dei rischi del Task 2 nel piano.
- **Scelta:** 2. Sulla baseline livellata (`logical_cpm.csv` di Giorgio):
  - **percorso critico:** Inception intera, poi in E1 ambiente di sviluppo, baseline dei moduli C e D, spike dei pagamenti, modello dei dati, architettura candidata e ispezione; in E2 baseline architetturale, componenti critici, valutazione, ristima e pacchetto LCA; in C1 modulo A e integrazione; in C2 modulo C e integrazione; in Transition installazione, pilota e collaudo del rilascio;
  - **quasi critici (slack 1–5 giorni):** in C3 modulo D, integrazione della beta e pacchetto IOC (1), le baseline dei moduli A e B (1–2), la catena delle credenziali di prenotazione (3), il piano di deployment (2), il modulo B in C1 (2), preparazione della Transition (3), correzioni e formazione in T2 (5);
  - **milestone di controllo:** le 8 di B6, una ogni 2–3 mesi;
  - **reporting period:** status meeting ogni due settimane (K7), circa 34 nella durata della baseline;
  - **cost baseline:** curva mensile cumulata di Giorgio, BAC 418.770 €;
  - **rischi del Task 2 sul piano:** privacy dei certificati in E2 (componenti critici) e C1 (modulo B); ritardo sulla stagione in T1–T2, con 39 giorni lavorativi di margine; cambi dei requisiti nelle iterazioni C, dove ogni alpha è un punto per accorgersene; incertezza della stima alla ristima Post-Architecture, prima di LCA.
- **Motivazione:** un piano serve a controllare il progetto. Il percorso critico dice dove un ritardo sposta il PRR, il reporting period dice ogni quanto lo si vede, la curva cumulata è il BCWS dell'earned value (lezione 10). Collocare i rischi nel piano dice al Task 4 quando ognuno può accadere.
- **Effetto sui numeri:** nessuno sul piano. È l'ingresso del Task 4.
- **Dove compare:** slide 16, report slide 16.

### B10 (DEC-51) – Non-personnel costs
- **Contesto:** il Task 2 (slide 16) ha promesso che hosting, licenze e commissioni dei provider vanno nel budget del Task 3. Il costo di 5.000 €/PM copre solo il personale.
- **Alternative:**
  1. includere nel BAC anche i costi di esercizio dopo il rilascio (hosting e commissioni dell'associazione);
  2. nel BAC solo i costi del progetto fino al PRR, e i costi di esercizio a parte, come informazione per il cliente.
- **Scelta:** 2. Totale progetto **4.260 €** (1,03% del costo del personale), in `dati/costi_non_personale.csv`, con i mesi allineati alla baseline di Giorgio. La prima versione sui mesi medi del Task 2 dava 4.345 €: con le date della baseline (PRR a giugno 2028) l'ambiente di test e staging si paga 16 mesi invece di 17.
  - hosting OVHcloud (test e staging da marzo 2027, produzione da aprile 2028): 1.891 €;
  - formazione del team sul framework: 1.930 €;
  - trasferte (ACI 0,48 €/km): 403 €;
  - storage: 17 €;
  - dominio: 12 €;
  - pagamenti di prova Stripe: 8 €;
  - licenze già possedute: 0 €, perché sono costi generali già nel fattore 1,7 (DEC-13).
- **Motivazione:**
  - Il BAC è il costo pianificato del lavoro del progetto (lezione 10). Le commissioni dei pagamenti dei soci sono un costo dell'associazione in esercizio, non del progetto.
  - Tipi di risorsa della lezione 08 (88–89): il cloud è illimitato (si compra quanto serve), le trasferte e la formazione sono risorse economiche.
  - I costi di esercizio si danno al cliente, così il Task 2 mantiene la promessa:
    - produzione circa 2.044 €/anno;
    - Stripe 1,5% + 0,25 € a pagamento: con l'ipotesi di 600 pagamenti da 150 € circa 1.500 €/anno.
- **Effetto sui numeri:** personale **414.510 €** (12.601,1 h × 5.000/152 €/h), non personale **4.260 €**, **BAC 418.770 €**, uguale al `budget_mensile.csv` di Giorgio. Ogni prezzo ha fonte e data (23/11/2026), IVA esclusa.
- **Dove compare:** slide 15 (Giorgio) e report, slide 16.
