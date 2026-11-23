# Proposte di Marco per il kickoff (lun 23/11): K1, K2, K6

Ogni proposta ha alternative, scelta consigliata e motivazione. I numeri vengono dagli script in `script/` (calcoli a precisione piena). Dopo la riunione la decisione presa va in `comune/KICKOFF.md`.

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
