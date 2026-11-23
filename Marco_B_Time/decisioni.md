# Decisioni della parte B

Formato in `comune/REGOLE.md`, sezione 4. Codici provvisori B1, B2… Francesco li rinumera da DEC-25 all'assemblaggio.

Stato al 23/11: **bozze**. Le proposte K1, K2 e K6 si decidono al kickoff. I segnaposto `[[…]]` si riempiono dopo la WBS (gio 26/11) o dopo il livellamento (lun 30/11).

---

### B1 – Method for estimating the work packages
- **Contesto:** servono effort e durata di ogni WP. Il Task 2 ha validato una sola stima, quella di COCOMO II (82,9 PM con le fasi esterne), non una per WP.
- **Alternative:**
  1. solo bottom-up, WP per WP;
  2. solo top-down;
  3. top-down con un controllo bottom-up a campione.
- **Scelta:** 3.
  - Top-down: l'effort COCOMO II si divide per fase e attività (manuale COCOMO II.2000, Tabella 57) e per modulo (quota di UFP del Task 1).
  - Management, Environment/CM e Deployment restano trasversali.
  - Controllo bottom-up sui WP dell'Elaboration `[[dopo la WBS: celle scelte e scarto]]`.
- **Motivazione:**
  - Il top-down rispetta il totale validato e la diseconomia di scala (11,1 PM che sei stime separate perderebbero, Task 2 slide 14).
  - La WBS serve anche alla stima bottom-up (08/31). Il confronto dice se la WBS ha dimenticato lavoro (08/103, peccato 2) o se COCOMO è prudente.
  - Presentata come la matrice componente × fase della lezione 06 (06/12).
- **Effetto sui numeri:** totale 82,90 PM = 12.601,1 h = 414.511 €, uguale al Task 2. Trasversali 18,76 PM. Scarto bottom-up `[[x%]]`: se supera il 10% si spiega nella slide 7 e si tiene il top-down, perché è la stima validata. La differenza diventa un'indicazione per la ristima a LCA.
- **Dove compare:** slide 7, report slide 7.

### B2 – Calendar and working hours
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

### B3 – Number of iterations per phase (K6)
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
- **Effetto sui numeri** (giorni lavorativi): E1 ≈ E2 ≈ 53. C1 58, C2 64, C3 56. T1 ≈ T2 ≈ 18.
- **Dove compare:** slide 8, report slide 8 (e la struttura della WBS, slide 3–4).

### B4 – Complexity increments of 5%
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

### B5 – Dependencies and lags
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
- **Effetto sui numeri:** `[[dopo la WBS: numero di vincoli per tipo, lunghezza del percorso critico]]`. Nel frammento di esempio il percorso critico passa per l'attesa del fornitore.
- **Dove compare:** slide 6 e 9, report slide 6 e 9.

### B6 – Milestones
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
- **Effetto sui numeri:** `[[date in mesi dall'inizio dopo il CPM]]`.
- **Dove compare:** slide 6, 10 e 16, report slide 6, 10 e 16.

### B7 – Positioning of non-critical work packages
- **Contesto:** un WP con slack si può mettere ASAP, ALAP o in una data fissa. Si sceglie guardando rischi, flusso di cassa e saturazione delle risorse (08/81–84).
- **Alternative:**
  1. tutto ASAP (default dello strumento);
  2. ASAP per i rischi, ALAP dove conviene.
- **Scelta:** 2.
  - ASAP per le integrazioni rischiose: richiesta delle credenziali, spike su pagamenti e prenotazioni, modulo E in C2.
  - ALAP per WP senza rischio con molto slack, per esempio la revisione PVOL dopo la scelta del framework e i manuali utente in Construction. `[[lista finale dopo il CPM]]`
- **Motivazione:** un rischio scoperto presto si gestisce con lo slack. Gli ALAP spostano costi in avanti (cassa) e lasciano spazio al livellamento di Giorgio.
- **Effetto sui numeri:** `[[nessuno sulla fine, effetto sul profilo delle risorse prima del livellamento]]`.
- **Dove compare:** slide 10, report slide 10.

### B8 – Nominal people per work package
- **Contesto:** la durata di un WP dipende da quante persone ci lavorano. Prima del livellamento si usa un numero "nominale".
- **Alternative:**
  1. tutti i WP con le persone medie della fase;
  2. 1–2 persone per WP, secondo il tipo.
- **Scelta:** 2.
  - Da 1 a 2 persone sui WP di modulo.
  - 1 persona a tempo parziale sui WP trasversali (management, CM).
  - Il controllo è il profilo del Task 2: 2,4 / 3,2 / 6,0 / 4,8.
- **Motivazione:** WP piccoli (regola 8/80 e periodo di reporting) con troppe persone perdono responsabilità (regola "if it's useful", 08/41).
- **Effetto sui numeri:** `[[picco del piano iniziale contro 6,0]]`.
- **Dove compare:** slide 8 e 10, report slide 8 e 10.

### B9 – What we hand over to Task 4
- **Contesto:** il controllo del progetto (lezione 10) e il piano dei rischi partono dalla baseline.
- **Scelta:** `[[dopo il livellamento]]`
  - task critici e quasi critici (slack ≤ 5 gg);
  - milestone di controllo;
  - periodo di reporting (K7);
  - BAC e curva BCWS di Giorgio;
  - i 4 rischi del Task 2 collocati sul piano: privacy dei certificati in E2 e C1, ritardo sulla stagione in T2, cambi dei requisiti nelle iterazioni C, incertezza della stima a LCA.
- **Dove compare:** slide 16, report slide 16.

### B10 – Non-personnel costs
- **Contesto:** il Task 2 (slide 16) ha promesso che hosting, licenze e commissioni dei provider vanno nel budget del Task 3. Il costo di 5.000 €/PM copre solo il personale.
- **Alternative:**
  1. includere nel BAC anche i costi di esercizio dopo il rilascio (hosting e commissioni dell'associazione);
  2. nel BAC solo i costi del progetto fino al PRR, e i costi di esercizio a parte, come informazione per il cliente.
- **Scelta:** 2. Totale progetto **4.345 €** (1,05% del costo del personale), in `dati/costi_non_personale.csv`:
  - hosting OVHcloud (test e staging dall'Elaboration, produzione dall'IOC): 1.977 €;
  - formazione del team sul framework: 1.930 €;
  - trasferte (ACI 0,48 €/km): 403 €;
  - storage: 15 €;
  - dominio: 12 €;
  - pagamenti di prova Stripe: 8 €;
  - licenze già possedute: 0 €, perché sono costi generali già nel fattore 1,7 (DEC-13).
- **Motivazione:**
  - Il BAC è il costo pianificato del lavoro del progetto (lezione 10). Le commissioni dei pagamenti dei soci sono un costo dell'associazione in esercizio, non del progetto.
  - Tipi di risorsa della lezione 08 (88–89): il cloud è illimitato (si compra quanto serve), le trasferte e la formazione sono risorse economiche.
  - I costi di esercizio si danno al cliente, così il Task 2 mantiene la promessa:
    - produzione circa 2.044 €/anno;
    - Stripe 1,5% + 0,25 € a pagamento: con l'ipotesi di 600 pagamenti da 150 € circa 1.500 €/anno.
- **Effetto sui numeri:** BAC = 414.511 + 4.345 = **418.856 €** `[[da confermare con budget_mensile.csv di Giorgio]]`. Ogni prezzo ha fonte e data (23/11/2026), IVA esclusa.
- **Dove compare:** slide 15 (Giorgio) e report, slide 16.
