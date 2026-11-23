# Proposte di Marco per il kickoff (lun 23/11): K1–K7

K1, K2 e K6 le propone Marco. K3 (Giorgio), K4, K5 e K7 (Francesco) qui sono la posizione di Marco, da confrontare con le loro proposte in riunione: la parte B ne dipende (durate, codici, dimensione dei WP). Ogni proposta ha alternative, scelta consigliata e motivazione. I numeri vengono dagli script in `script/` (calcoli a precisione piena). Dopo la riunione la decisione presa va in `comune/KICKOFF.md`.

---

## K1 – Strumento di pianificazione

| Opzione | Pro | Contro |
|---|---|---|
| **MS Project Professional** | È lo strumento delle slide del prof (Gantt, slack, percorso critico, livellamento automatico). Formato `.mpp` e XML | Solo Windows. Licenza: da verificare se Insubria lo dà gratis con Azure Dev Tools for Teaching (molte università italiane sì, per esempio Polimi e Unibo) |
| **ProjectLibre** | Gratuito, Windows/Mac/Linux, apre e salva `.mpp` e XML di MS Project, Gantt e percorso critico | Non ha il livellamento automatico (confermato dal forum ufficiale): si livella a mano guardando l'istogramma delle risorse |
| Solo fogli di calcolo / Python | Controllo totale, numeri ricalcolabili | Il Gantt va disegnato a mano, niente vista delle risorse |

**Proposta**
- Lo strumento è **MS Project** se almeno Giorgio lo può installare (è lui che livella), altrimenti **ProjectLibre**.
- **Formato di scambio: XML di MS Project** (`piano_iniziale.xml`), che entrambi aprono. Così, se uno di noi ha solo ProjectLibre, il file passa lo stesso.
- In ogni caso **la fonte dei numeri sono i CSV** (`stime.csv`, `dipendenze.csv`, `cpm.csv`): lo script `script/cpm.py` calcola ES/EF/LS/LF e gli slack con la convenzione del prof, e lo strumento serve per Gantt, istogrammi e livellamento. Lo script è già verificato sull'esempio della lezione 08 (stessi ES/EF/LS/LF e slack 9, 0, 7, 7, 0).
- Con ProjectLibre il livellamento manuale non è un problema: il prof chiede di mostrare i metodi (ritardo, divisione, allocazione non uniforme, aggiunta di risorse), e farlo a mano li rende più visibili.

**Da fare subito:** ognuno prova ad accedere ad Azure Dev Tools for Teaching con l'account Insubria e dice se trova Project Professional.

---

## K2 – Data di inizio e calendario

### Il calendario (decisione B2)

Un PM del Task 2 vale **152 ore con ferie e festivi già esclusi**. Il calendario dello strumento deve quindi dare 12 × 152 = **1.824 ore per persona all'anno**, non di più e non di meno. Se lo strumento usa 8 ore × 21 giorni (168 h al mese) *e* in più chiude agosto, ferie e festivi contano due volte e il piano si allunga per niente.

**Proposta:**
- Settimana lunedì–venerdì, **festività nazionali italiane** (compresa Pasquetta) e **due chiusure collettive**: due settimane in agosto (quelle con Ferragosto) e la settimana di Natale (24–31/12).
- Risultato: 239 giorni lavorativi nel 2027 e 238 nel 2028.
- **Giornata lavorativa di 7,6 ore effettive**: 239 × 7,6 = 1.816 h, cioè lo 0,4% in meno delle 1.824 del Task 2 (0,8% nel 2028). L'equivalenza è comoda: **20 giorni lavorativi = 152 h = 1 PM**. Le 0,4 ore che mancano alle 8 del contratto coprono le assenze individuali (malattia, permessi, formazione), che non sono nel calendario.
- Durata di un WP in giorni = effort in ore ÷ (persone × 7,6).

### La data di inizio

Il Task 2 dice "partenza circa 18 mesi prima della stagione", in mesi medi. Proposta: **inizio della stagione martedì 1 settembre 2028**. Con il calendario sopra, le date di fine fase diventano queste (`python script/calendario.py`):

| Inizio | LCO | LCA | IOC | PRR | Giorni lavorativi tra PRR e 1/9/2028 |
|---|---|---|---|---|---|
| A. lun 1/3/2027 (18 mesi prima) | 20/4/2027 | 30/9/2027 | 22/6/2028 | **24/8/2028** | 5 |
| **B. lun 1/2/2027 (19 mesi prima)** | 22/3/2027 | 2/9/2027 | 24/5/2028 | **13/7/2028** | 25 |

**Che cosa mostra il calendario.** Con l'opzione A la Transition (installazione, migrazione dei dati, formazione di segreteria e volontari) cade a luglio-agosto, a cavallo della chiusura di agosto. Il PRR arriva il 24 agosto, una settimana prima della stagione. In più, ad agosto i volontari dell'associazione non ci sono. È il "peccato 2" di McConnell (lezione 08): un piano che dimentica ferie e festività. I 0,3 mesi di margine del Task 2 in pratica spariscono.

**Proposta: opzione B, inizio lunedì 1 febbraio 2027 (mese 0).**
- Il PRR cade a metà luglio, prima delle ferie dei volontari.
- Restano 25 giorni lavorativi prima della stagione, più agosto. È un margine vero per il rischio "ritardo rispetto alla stagione" che il Task 2 passa al Task 4.
- Non cambia nessun numero del Task 2 (effort, durata 17,7 mesi, costo): cambia solo quando si parte. Lo diciamo nel deck come risultato della pianificazione: con il calendario reale, "18 mesi prima" diventa "19 mesi prima" (oppure il cliente accetta un PRR a fine agosto).
- Nel deck il Gantt si mostra in mesi dall'inizio, come nel Task 2, con le date reali solo dove servono (milestone).

Se il gruppo preferisce restare a 18 mesi (opzione A), la decisione va motivata e il rischio passa esplicitamente al Task 4.

---

## K3 – Ruoli del team (propone Giorgio, posizione di Marco)

**Da dove partire:** la matrice top-down dice quante persone servono per attività in ogni fase: ore ÷ (mesi × 152). Associando le attività della Tabella 57 ai ruoli si ottiene il fabbisogno medio per ruolo:
- Management → PM;
- Requirements e metà del Design → architetto/analista;
- Implementation, Environment/CM, metà del Design e Deployment → sviluppatori;
- Assessment → tester.

| Ruolo | Inception | Elaboration | Construction | Transition |
|---|---|---|---|---|
| PM – Project manager | 0,33 | 0,38 | 0,60 | 0,67 |
| ARC – Architetto/analista | 1,13 | 1,14 | 0,97 | 0,29 |
| DEV – Sviluppatori | 0,73 | 1,33 | 3,02 | 2,67 |
| TST – Tester | 0,19 | 0,32 | 1,45 | 1,14 |
| **Totale** (= profilo del Task 2) | **2,38** | **3,18** | **6,03** | **4,76** |

*Persone equivalenti a tempo pieno, medie sulla fase. Il totale coincide con il profilo 2,4 / 3,2 / 6,0 / 4,8 del Task 2. La metà del Design a ARC e metà a DEV è un'ipotesi.*

**Proposta:**

| id_ruolo | Ruolo | Tipo | Quantità | Disponibilità | Costo orario |
|---|---|---|---|---|---|
| PM | Project manager | limitata | 1 | 60% | 32,9 € |
| ARC | Architect / analyst | limitata | 1 | 100% | 32,9 € |
| DEV | Developer | limitata | 3 | 100% | 32,9 € |
| TST | Tester | limitata | 1 | 100% | 32,9 € |

- **Il team:** 5 tecnici (ARC, 3 DEV, TST) presi dai 5–6 sviluppatori dell'azienda, più un PM a tempo parziale, che è il carico di management della Construction. Ipotesi: il PM non è uno dei 5–6 sviluppatori.
- **Il picco:** la capacità è 5,6 persone contro le 6,0 che servono in media in Construction. È il picco del problema 2 di `DATI_DI_PARTENZA.md`, e lo risolve Giorgio con il livellamento. Una leva possibile è aggiungere il sesto sviluppatore dell'azienda solo in Construction. La lezione 08 la chiama "add resources" e dice che di solito non si può fare, ma qui la persona è già in azienda.
- **Costo orario uguale per tutti** (5.000 € / 152 h = 32,9 €/h), come nel Task 2. Tariffe diverse per ruolo cambierebbero il totale di 414,5 k€ già consegnato.

---

## K4 – Criterio di scomposizione e codici dei WP (propone Francesco, posizione di Marco)

**Proposta: per fasi, poi iterazioni, poi moduli, poi attività.** Con la decomposizione della lezione 08 vuol dire:
- **by phases** ai livelli 1–2: fasi RUP e iterazioni (K6);
- **by parts/functions** al livello 3: i moduli A–F del Task 1;
- al livello 4 i WP, uno per attività della Tabella 57.

| Livello | Contenuto | Esempio di `wbs_id` |
|---|---|---|
| 1 | 1 Project management (trasversale, `fase = PM`), 2 Inception, 3 Elaboration, 4 Construction, 5 Transition | `4` |
| 2 | Management per fase (come la Tabella 50: AA…AD). Nelle fasi, le iterazioni I1, E1–E2, C1–C3, T1–T2 | `4.1` = C1 |
| 3 | Moduli dell'iterazione, più un nodo "integration and release" per iterazione | `4.1.1` = modulo A in C1 |
| 4 | WP: requirements, design, implementation, assessment del modulo | `4.1.1.2` = design di A in C1 |

**Milestone** come ultimo figlio della loro fase o iterazione, per esempio `2.9` LCO, `3.9` LCA, `4.1.9` Alpha 1, `4.9` IOC, `5.9` PRR.

**Perché:**
- Ogni WP cade in una sola cella della matrice top-down (fase × attività × modulo), quindi la stima è immediata e il totale torna con il Task 2.
- I summary task (fasi, iterazioni, moduli) hanno senso per il cliente, mentre i WP servono al team (08/33: livelli diversi per pubblici diversi).
- È la struttura della WBS MBASE/RUP del manuale (Tabella 50), adattata al progetto invece di copiata (08: peccati 4 e 5).

**Il problema da dire al kickoff: quanti WP?** Ci sono 12.601 ore di lavoro:
- con la regola 8/80 (massimo 80 ore-persona per WP) servono **almeno 158 WP** (12.601 ÷ 80);
- con WP di al massimo 10 giorni lavorativi e 2 persone (152 h) ne servono **almeno 83**.

In entrambi i casi le descrizioni dei task non stanno in 2–3 slide (K5, decisione aperta fino al 30/11). Proposta: applicare la regola del periodo di reporting (K7) come vincolo duro, cioè durata ≤ 10 giorni lavorativi. La 8/80 resta un riferimento: con 2 persone un WP di 10 giorni arriva a 152 ore. Così i WP sono circa 80–100 e le descrizioni vanno in appendice. I WP di management e CM durano quanto la loro fase o iterazione (come nella Tabella 50) e sono l'eccezione dichiarata.

---

## K5 – Campi delle descrizioni dei task (propone Francesco, posizione di Marco)

**Proposta:** le colonne che `controlli.py --genera-descrizioni` crea già, cioè ID, nome, deliverable, criterio di completamento, effort, durata, predecessori, risorse, descrizione. Due ritocchi:
- **effort in ore-persona** invece che in PM: i WP sono piccoli, e 0,4 PM si legge peggio di 61 h;
- **predecessori con tipo e lag** dove non sono FS semplici, per esempio `3.1.4 FS+10`.

Facoltativa una colonna "critico" (sì/no), dal `cpm.csv`.

**Dove:** si decide il 30/11. Con 80–100 WP (K4) la risposta è quasi certamente l'appendice.

---

## K6 – Numero di iterazioni per fase (decisione B3)

Regole della lezione 08 per il RUP, applicate al nostro progetto:

| Fase | Regola del prof | Il nostro caso | Iterazioni | Durata (giorni lavorativi) |
|---|---|---|---|---|
| Inception | 2 se c'è un sistema esistente da analizzare, altrimenti 1 | Sistema nuovo. L'associazione oggi usa fogli e carta, da migrare in Transition ma non da analizzare come sistema | **1** (I1) | 35 |
| Elaboration | Secondo i rischi architetturali. Almeno 2 se il processo è complesso (sistema nuovo per l'organizzazione, tecnologie nuove…) | Dominio sportivo nuovo per l'azienda, framework front-end ancora da scegliere, due integrazioni esterne (pagamenti e prenotazioni) e dati sanitari | **2** (E1, E2) | 106 (circa 53 + 53) |
| Construction | Secondo la capacità del team di lavorare per incrementi e la quantità di funzionalità | 6 moduli, 490 UFP, 6 persone in media, team CMM 2 abituato ai gestionali web | **3** (C1, C2, C3) | 177 (58 + 64 + 56, in proporzione agli UFP) |
| Transition | Almeno 2 se c'è un beta test | Beta test con l'associazione (pilota con la segreteria), poi formazione e avvio | **2** (T1, T2) | 35 (circa 18 + 18) |

**Elaboration.**
- **E1:** requisiti di base (SSRD), scelta del framework front-end con la revisione PVOL promessa dal Task 2, spike sulle API del provider di pagamento (sandbox) e del servizio di prenotazione, prima descrizione dell'architettura.
- **E2:** architettura di riferimento con i componenti critici (pagamenti, certificati medici e privacy), nuova stima Post-Architecture e LCA.

**Construction per moduli, con iterazioni bilanciate per UFP e ordinate secondo le dipendenze funzionali:**

| Iterazione | Moduli | UFP | Perché in quest'ordine | Fine |
|---|---|---|---|---|
| C1 | A Configuration and access + B Members and certificates | 160 | Base di tutto: utenti, ruoli, soci. Tutti gli altri moduli leggono i soci | Alpha 1 |
| C2 | C Teams and sports activity + E Fees and payments | 176 | Servono i soci. I pagamenti vanno presto perché sono l'integrazione più rischiosa (ASAP, decisione B7) | Alpha 2 |
| C3 | D Facilities (con prenotazioni) + F Public portal (con news e sponsor) | 154 | Leggono squadre e attività. Contengono i due blocchi opzionali, che così restano gli ultimi e si possono togliere senza disfare il resto | Beta = **IOC** |

Le release interne alpha e beta sono quelle della WBS MBASE/RUP del manuale COCOMO (Tabella 50: "Alpha release" e "Beta release (IOC)").

**Alternative scartate**
- **6 iterazioni**, una per modulo: sei integrazioni invece di tre, e moduli dipendenti (C ha bisogno di B) costruiti in serie, con più costo di gestione.
- **2 iterazioni** di 4,4 mesi: troppo lunghe per avere un riscontro dal cliente, e i pagamenti arriverebbero tardi.

**Incrementi del 5% per complessità (decisione B4): proposta di non applicarli.** La lezione 08 li prevede quando un processo è complesso. Nel nostro caso, però, la durata viene già da COCOMO II, che tiene conto della novità del dominio (PREC, PREX) e della piattaforma (PVOL). Aggiungere il 5% conterebbe due volte la stessa cosa. In più:
- la Construction non soddisfa nessuna delle condizioni di complessità (c'è un ambiente di test separato, il team è in una sola sede ed è esperto della tecnologia);
- con una sola release non si applica nemmeno il +15% della Transition.

Lo diciamo nella slide 8.

---

## K7 – Periodo di reporting (propone Francesco, posizione di Marco)

| Opzione | WP massimo (regola del periodo di reporting) | Status meeting in 17,7 mesi | Contro |
|---|---|---|---|
| Settimanale | 5 giorni lavorativi | circa 75 | Molti più WP (circa 160–190) e più lavoro di controllo, il micromanagement della lezione 08. Il management è solo il 10–14% dell'effort |
| **Ogni due settimane** | 10 giorni lavorativi | circa 38 | — |
| Mensile | 20 giorni lavorativi | circa 18 | WP troppo grandi da controllare. Un'iterazione di Construction (56–64 giorni) avrebbe solo 3 controlli |

**Proposta: ogni due settimane.**
- Il WP massimo è di 10 giorni lavorativi, il limite alto della regola "1–10 giorni" del prof.
- A ogni status meeting un WP è finito, iniziato o non iniziato, e nessun WP risulta "iniziato" per due riunioni di fila (08/40).
- Ogni iterazione ha 5–6 status meeting. Nel Task 4 il reporting period diventa il passo della curva BCWS e dei controlli di earned value (lezione 10).
