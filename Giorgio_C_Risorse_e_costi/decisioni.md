# Decisioni della parte C

Formato in `comune/REGOLE.md`, sezione 4. Codici provvisori C1, C2… come nell'elenco del `README.md` di questa cartella. Francesco li rinumera da DEC-25 all'assemblaggio.

Stato all'1/12: **bozza scritta da Francesco sui documenti di Giorgio** (metodo, riepilogo per il gruppo e paragrafi del report della consegna del 30/11). **Giorgio la legge e conferma**: le decisioni sono sue e deve saperle spiegare a voce. I numeri vengono dai file in `dati/`. I riferimenti come "08/92" sono solo per noi e nel deck non compaiono.

Numeri di riferimento:
- **Piano iniziale (B):** 314 giorni lavorativi, PRR il 17/5/2028.
- **Baseline dopo il livellamento:** 340 giorni lavorativi, PRR il 23/6/2028.
- **Stagione:** 379 giorni lavorativi disponibili prima dell'1/9/2028.
- **Effort:** 12.601,1 h = 82,9 PM, invariato.

---

### C1 (DEC-41) – Roles, people and cost
- **Contesto:** il team è fissato dalla K3. Per ogni risorsa limitata servono costo e disponibilità massima (08/87). Il costo deve tornare con il Task 2, che usa un solo costo per PM (DEC-13).
- **Alternative:**
  1. tariffe diverse per ruolo, con la media che torna a 5.000 €/PM;
  2. una tariffa unica per tutti, quella del Task 2.
- **Scelta:** 2.
  - **Team:**
    - 1 PM al 70%, cioè 5,32 h al giorno;
    - 2 ARC, 3 DEV e 1 TST al 100%, cioè 7,6 h al giorno.
    - In tutto 6,7 persone equivalenti, 50,92 h al giorno.
  - **Tariffa:** 5.000 €/152 h = 32,89 €/h per tutti, costi aziendali compresi.
- **Motivazione:** per avere tariffe per ruolo servirebbe una fonte per ciascuna, e il Task 2 non ce l'ha. La media tornerebbe comunque a 5.000 €/PM solo con un mix di ruoli fissato a priori, mentre il mix esce dall'allocazione. La tariffa unica conserva il costo del personale del Task 2 ed è la stessa di DEC-13.
- **Effetto sui numeri:** personale = 12.601,1 h × 32,89 €/h = 414.510 €. Nel Task 2 era 414.500 €: la differenza viene dagli 0,3 h di arrotondamento della WBS.
- **Dove compare:** slide 11, report slide 11.

### C2 (DEC-42) – Resource types
- **Contesto:** la lezione distingue risorse a disponibilità limitata, a disponibilità illimitata ed economiche (08/86–89). Solo le prime entrano nel livellamento.
- **Alternative:**
  1. trattare tutto il non personale come un unico costo forfettario;
  2. classificare ogni voce con il suo tipo e il suo periodo.
- **Scelta:** 2.
  - **Limitate:** le 7 persone di C1.
  - **Illimitate:** server e database di test, staging e produzione, storage dei documenti, servizio email. Si comprano nella quantità che serve.
  - **Economiche:** trasferte all'associazione, formazione sul framework, commissioni del provider di pagamento, dominio. Sono caratterizzate solo dal costo.
- **Motivazione:** un server in più si compra in un giorno, una persona in più no. Le risorse illimitate ed economiche non creano conflitti di allocazione, ma vanno messe nei mesi giusti del budget (C7).
- **Effetto sui numeri:** 13 voci non di personale, 4.260 € in tutto (C7).
- **Dove compare:** slide 11, report slide 11.

### C3 (DEC-43) – Allocation criterion
- **Contesto:** una risorsa limitata si può allocare a un task in tre modi: in percentuale del suo tempo, in ore, oppure in ore con una percentuale giornaliera (08/91). Prima ancora serve sapere quante ore di ogni WP sono di ciascun ruolo, perché `stime.csv` dà l'effort del WP e `wbs.csv` solo quali ruoli ci lavorano.
- **Alternative:**
  1. percentuale fissa per tutta la durata del WP;
  2. solo ore, senza dire come si distribuiscono;
  3. ore per ruolo e per persona, con la percentuale giornaliera che può cambiare nel tempo.
- **Scelta:** 3.
  - **Ore per ruolo:** l'effort di ogni WP è diviso in flussi di lavoro per ruolo, 88 in tutto. Nei 7 WP di costruzione dei moduli il 20% è progettazione (ARC) e l'80% sviluppo (DEV), negli altri la quota segue il tipo di lavoro.
  - **Ore per persona e per giorno:** in `daily_assignments.csv`.
  - **Riassunto per WP e ruolo:** in `assegnazioni.csv`, con la percentuale media e le ore, che sono i dati delle descrizioni dei task.
- **Motivazione:** l'effort si stima per ruolo e competenza (08/53). Una percentuale fissa non permetterebbe l'allocazione non uniforme, che è uno dei metodi di livellamento (C5, 08/98). Le ore per persona e per giorno sono anche quello che serve per l'istogramma del carico (08/93–94).
- **Effetto sui numeri:**
  - Lavoro per ruolo: PM 1.425 h, ARC 2.274 h, DEV 7.018 h, TST 1.883 h.
  - L'effort di ogni WP resta quello di `stime.csv`, e i ruoli di ogni WP restano quelli di `wbs.csv`.
- **Dove compare:** slide 11, report slide 11.

### C4 (DEC-44) – Team continuity
- **Contesto:** le persone vanno usate in modo continuo, senza ingressi e uscite a metà progetto, perché ogni ingresso ha un costo e una curva di apprendimento (08/86). Il profilo del Task 2 però sale da 2,4 persone nell'Inception a 6,0 nella Construction, quindi con un team fisso nelle fasi leggere qualcuno ha meno lavoro.
- **Alternative:**
  1. far entrare le persone quando servono, seguendo il profilo del Task 2;
  2. tenere le 7 persone dall'inizio alla fine.
- **Scelta:** 2.
  - Il PM e le 5 persone tra architetti e sviluppatori lavorano dalle prime due settimane fino alla fine del progetto. Il TST entra all'inizio dell'Elaboration, quando parte la baseline dei requisiti che deve verificare.
  - Nelle fasi leggere le persone prendono il lavoro che in un team diviso per ruoli farebbe qualcun altro (C6): per esempio, nell'Inception gli sviluppatori aiutano sull'analisi e preparano il prototipo delle schermate.
- **Motivazione:** chi scrive i requisiti nell'Inception è chi li sviluppa nella Construction, quindi la conoscenza del dominio non si perde. Far entrare persone nuove nella Construction, cioè nel periodo più carico, vorrebbe dire pagare la curva di apprendimento proprio quando c'è meno margine.
- **Effetto sui numeri:**
  - Uso del team per fase: 33% Inception, 61% Elaboration, 89% Construction, 63% Transition. Sono 4.712 h di capacità non usata in tutto, quasi l'80% fuori dalla Construction.
  - Il budget conta solo le ore assegnate (12.601 h): nelle ore libere le persone lavorano su altre attività dell'azienda.
  - Questa sotto-allocazione ha un rischio: chi viene usato su altro potrebbe non essere disponibile subito quando serve di nuovo (08/90). Passa al Task 4.
- **Dove compare:** slide 11 e 12, report slide 11 e 12.

### C5 (DEC-45) – Leveling method
- **Contesto:**
  - Il piano iniziale con i 7 della K3 non si può eseguire. Il carico è calcolato per persona e per giorno, con le ore di ogni WP distribuite in modo uniforme sulla sua durata: picco di 17,3 persone equivalenti contro 6,7, e 2.419 h di sovraccarico in 757 giornate-persona, su tutte e 7 le persone.
  - Le medie per fase non bastano: un mese può avere persone ferme e altre al 200%, e vanno evitate sia la sovra-allocazione sia la sotto-allocazione (08/90).
  - La stagione lascia 65 giorni lavorativi oltre i 314 del piano iniziale.
- **Alternative**, nell'ordine della lezione (08/92, 08/95–98):
  1. **aggiungere persone:** è la soluzione banale e spesso inapplicabile (08/95). Nel modello precedente, con ruoli specialistici, con 8 persone il piano durava 423 giorni e costava 472 k€, con 9 persone 410 giorni e 481 k€ (modello precedente di Giorgio, con ruoli specialistici);
  2. **straordinari:** esclusi, un piano che parte già in straordinario non ha margine;
  3. **solo ritardare i task nello slack:** con 2.419 h di sovraccarico allunga troppo, e la lezione chiede se il ritardo della fine è accettabile (08/96). Per noi non lo è oltre la stagione. Con i soli ruoli specialistici il piano durava 471 giorni (18/1/2029) e mancava la stagione;
  4. **combinare** riassegnazione, ritardo, divisione e allocazione non uniforme;
  5. **ultima risorsa:** rinviare un blocco opzionale, con l'approvazione del cliente (la nota agile di 08/96).
- **Scelta:** 4. La 5 non serve.
  - **Riassegnazione** alle competenze secondarie (C6): "modify allocations" (08/92).
  - **Ritardo** dei task entro lo slack, dove basta (08/96).
  - **Divisione del lavoro** di un WP tra più persone, senza nuovi codici WBS e senza sospendere i WP (08/97). Il limite vale per ogni flusso di lavoro: 1 persona equivalente per la gestione e per i WP di un solo specialista, 2 per la maggior parte dei WP, 3 per architecture baseline, componenti critici, preparazione della Transition, installazione e correzioni, 4 per la costruzione dei moduli e le integrazioni. Un WP con troppe persone perde responsabilità (08/41).
  - **Allocazione non uniforme:** le ore al giorno di una persona su un WP cambiano nel tempo (08/98).
  - Le 110 dipendenze di Marco restano tutte, con tipi e lag. Per i legami SS, quando parte il successore del predecessore deve essere fatto almeno il 10% del lavoro (il 20% se il lag è di 10 giorni o più), così il lag conserva il suo significato anche se il predecessore rallenta.
  - Il calcolo è fatto con uno script di ottimizzazione invece che a mano, perché con 55 WP e 7 persone i casi sono troppi. Il risultato è ricontrollato giorno per giorno dai CSV.
  - **Baseline scelta:** 340 giorni. La variante prudente, con quote più alte per le competenze principali (ARC 80%, DEV 85%, TST 75%), dura 364 giorni con PRR il 27/7/2028. Resta come riserva se le quote di C6 sembrano troppo ottimiste.
- **Motivazione:** ogni metodo della lezione toglie una parte del sovraccarico. Da solo, solo il ritardo fa saltare la stagione e solo aggiungere persone costa troppo. La combinazione tiene il team di C4 e la data. Le persone restano usate in modo continuo (08/86).
- **Effetto sui numeri:**

  | | Piano iniziale | Baseline |
  |---|---|---|
  | Durata | 314 giorni, PRR 17/5/2028 | 340 giorni, PRR 23/6/2028 |
  | Sovraccarico | 2.419 h | 0 h |
  | Picco | 17,3 persone equivalenti | 6,7, cioè tutto il team |

  - Nessuno supera le 7,6 h al giorno, il PM resta entro 5,32 h e non ci sono straordinari. Il massimo sullo stesso WP è 4,0 persone equivalenti.
  - Su 55 WP, 16 sono ritardati rispetto al loro inizio più presto, e la durata cambia in 50. Per esempio Module E passa da 37 a 22 giorni con più persone, Transition preparation da 16 a 34. La colonna `livellato` di `assegnazioni.csv` dice per ogni WP e ruolo quali metodi sono stati applicati.
  - Restano 39 giorni lavorativi prima della stagione (15 con la variante prudente). La K2 e la data di partenza del Task 2 non cambiano, e la baseline è 14 giorni più corta dei 354 nominali del Task 2.
  - Milestone: LCO 24/3/2027, LCA 21/7/2027, IOC 26/4/2028, PRR 23/6/2028 (tabella completa in `dati/milestones.csv`).
  - **Compressione dei tempi (SCED):** Elaboration e Construction durano 262 giorni, cioè 13,1 mesi, contro i 14,2 nominali di COCOMO II: il 92% della durata nominale. È tra Nominal (100%) e Low (85%), e il manuale dice di arrotondare verso Nominal, quindi lo SCED resta Nominal (1,00) come nel Task 2 e l'effort non cambia.
  - **Costo di coordinamento:** l'effort di COCOMO II è quello di un team di queste dimensioni e comprende già la comunicazione nel team (diseconomia di scala del Task 2). Il rischio residuo è solo quello di più persone sullo stesso WP.
  - Limiti inferiori: 248 giorni per la capacità totale, 268 per il lavoro del PM, 283 per le dipendenze con le durate minime. 340 è un piano fattibile, non dimostrato ottimo.
  - Dopo il livellamento il percorso critico dipende anche dalle persone, non solo dalle dipendenze. Con le sole dipendenze sono critici modulo A e integrazione di C1, modulo C e integrazione di C2, gestione di C3 (slide 16 di Marco). In ProjectLibre, che tiene anche i vincoli del livellamento, è rosso quasi ogni WP della Construction: con il team quasi tutto occupato nessun WP può slittare senza spingerne un altro. La slide 14 lo dice, con il Gantt di ProjectLibre (`figure/gantt_baseline_projectlibre.png`).
  - Nell'XML i 16 WP ritardati hanno un vincolo "start no earlier than", così ProjectLibre non li riporta indietro.
  - **Ipotesi da dichiarare nel deck:** il costo di coordinamento di più persone sullo stesso WP non è stimato, e la quota sui legami SS è un'ipotesi di pianificazione, non una regola del corso. Il primo passa al Task 4 come rischio.
- **Dove compare:** slide 12, 13 e 14, report slide 12, 13 e 14.

### C6 (DEC-46) – Construction peak
- **Contesto:** la Construction chiede 6,0 persone medie con 5–6 sviluppatori (Task 2), ma i DEV sono 3. Il lavoro di sviluppo è 7.018 h, e i 3 DEV ne hanno circa 7.750 in 340 giorni, quasi tutte concentrate nella Construction. Il PM rientra negli 82,9 PM e non può sviluppare.
- **Alternative:**
  1. ogni persona fa solo il lavoro del suo ruolo: è il caso da 471 giorni di C5;
  2. più sviluppatori: escluso in C5;
  3. competenze secondarie con limiti.
- **Scelta:** 3, con questa matrice.

  | Persona | Ruolo principale | Ruoli secondari |
  |---|---|---|
  | PM | PM | nessuno |
  | ARC | ARC | DEV |
  | DEV | DEV | ARC, TST |
  | TST | TST | nessuno |

  Limiti:
  - **Quote minime di lavoro fatto da chi ha il ruolo come principale:** almeno il 60% del lavoro ARC (75% sui WP di progettazione chiave), il 65% del lavoro DEV e il 40% del lavoro TST (70% sulle verifiche scelte). Il PM fa il 100% del management.
  - **WP esclusivi:** il 2.1.12 (richiesta credenziali) è solo ARC, il 4.2.3 (valutazione per il rilascio) è solo TST.
  - **Presenza dello specialista:** nei WP chiave lo specialista principale c'è almeno 0,5 h al giorno.
- **Motivazione:** in un team di 7 persone è realistico che un architetto sviluppi e che uno sviluppatore scriva test, a patto che l'accettazione resti al tester. È anche quello che permette C4: chi ha poco lavoro nel suo ruolo prende quello di un ruolo vicino.
- **Effetto sui numeri:**
  - Nella Construction lavorano in media 6,0 persone, come nel Task 2, e il picco è 6,7, tutto il team.
  - 3.148 h (25% dell'effort) le fa chi ha il ruolo come secondario:
    - 2.247 h di sviluppo fatte dagli ARC, il 58% delle loro ore di lavoro, per tre quarti nella Construction;
    - 624 h di analisi fatte dai DEV;
    - 277 h di test fatte dai DEV.
  - Tutte le quote minime sono rispettate.
  - **Ipotesi da dichiarare nel deck:** chi lavora sul ruolo secondario ha la stessa produttività sui compiti che gli vengono delegati. Ordine di grandezza del rischio: se il lavoro delegato fosse più lento del 20%, servirebbero circa 787 h in più (5,2 PM, 25,9 k€). Va al Task 4.
  - **Coerenza con il Task 2:** il Task 2 parla di una software house con "5–6 developers" e stima 5,0 persone medie in Elaboration e Construction. Con i 2 ARC che sviluppano, le persone che sanno sviluppare sono 5 (3 DEV + 2 ARC), quindi il Task 2 lo dava già per scontato. Il team medio della baseline è 4,9 persone (12.601 h su 340 giorni), contro le 4,7 del Task 2.
  - **Indipendenza del test:** 77 h di test sono fatte da DEV nei WP di integrazione a cui lavorano anche come sviluppatori. L'accettazione e la valutazione finale (4.2.3) restano al TST. È un rischio da passare al Task 4.
- **Dove compare:** slide 13, report slide 13.

### C7 (DEC-47) – Non-personnel costs in the budget
- **Contesto:** Marco ha raccolto 13 voci con fonte e data (B10, 4.345 €), calcolate sui 17 mesi del piano iniziale. Il budget dice quanto si spende e anche quando (08/100), e la baseline ha date diverse.
- **Alternative:**
  1. tenere il totale di Marco così com'è;
  2. ricalcolare le voci che dipendono dalla durata sulle date della baseline.
- **Scelta:** 2.
  - Ogni voce ha fonte e data, controllate.
  - Le voci mensili si pagano a mese intero, dal mese in cui servono fino al PRR.
  - Gli acquisti e le trasferte si contano nel mese dell'evento.
  - Le voci senza un prezzo certo, come l'eventuale costo dell'API del servizio di prenotazione, restano fuori e si dichiarano come escluse, non come gratis.
- **Motivazione:** conta sapere come si spende il denaro, non solo quanto (08/100). Il BAC è il costo totale alla data di fine pianificata (10/57–59), quindi deve usare le date della baseline.
- **Effetto sui numeri:**
  - Non personale da 4.345 € a 4.260 €. L'ambiente di test e staging si paga 16 mesi invece di 17 (−86 €), lo storage un mese in più (+1 €).
  - **BAC = 414.510 + 4.260 = 418.770 €.**
  - Il mese più caro è settembre 2027, con 36,0 k€. Curva cumulata in `dati/budget_mensile.csv`.
  - Marco aggiorna B10 e la slide 16 con questi numeri.
- **Dove compare:** slide 15, report slide 15 (e slide 16 di Marco per il BAC).

### C8 (DEC-48) – Overhead
- **Contesto:** il costo delle risorse interne deve comprendere l'overhead, di solito standardizzato a livello aziendale (08/99). Il costo per PM del Task 2 è già il costo aziendale × 1,7 (Task 2, DEC-13).
- **Alternative:**
  1. aggiungere al budget le spese generali e gli strumenti di sviluppo che l'azienda ha già;
  2. considerarli già compresi nel fattore 1,7.
- **Scelta:** 2. Licenze di IDE, integrazione continua e repository valgono 0 € nel budget.
- **Motivazione:** contarli di nuovo sarebbe un doppio conteggio. Sono anche le ragioni del TOOL High del Task 2.
- **Effetto sui numeri:** nessuno sul BAC. Evita di gonfiarlo.
- **Dove compare:** slide 15, report slide 15.

### C9 (DEC-49) – Risk reserve
- **Contesto:** il budget del Task 3 è la baseline dei costi, cioè il riferimento con cui si misura l'avanzamento con l'earned value (lezione 10). La riserva per i rischi dipende dall'analisi dei rischi, che è il Task 4.
- **Alternative:**
  1. aggiungere ora una percentuale fissa di riserva;
  2. lasciare la riserva fuori dalla baseline e farla calcolare al Task 4.
- **Scelta:** 2.
  - Il BAC di 418.770 € non ha riserva.
  - Anche i 39 giorni lavorativi prima della stagione non sono "tempo libero": sono il cuscinetto che il Task 4 userà per i rischi. Non pianifichiamo di recuperare dopo (peccato 8, 08/109).
- **Motivazione:** una percentuale messa ora non verrebbe da nessuna analisi. Il Task 4 deve integrare il piano dei rischi con quello di sviluppo, quindi è lì che si decide quanto vale la riserva e dove sta.
- **Effetto sui numeri:** nessuno sul BAC del Task 3. Il Task 4 riceve un margine di 39 giorni e un elenco di rischi già individuati (C4, C5, C6).
- **Dove compare:** slide 15, report slide 15.
