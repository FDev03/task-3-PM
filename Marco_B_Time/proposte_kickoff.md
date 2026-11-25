# Proposte di Marco per il kickoff (lun 23/11): K1, K2, K6

Ogni proposta ha i criteri di scelta, le alternative, la scelta e la motivazione, legata ai concetti del corso (lezione 08 Planning, manuale COCOMO II.2000) e ai risultati del Task 2. I numeri si ricalcolano con gli script in `script/` (precisione piena). Dopo la riunione la decisione presa va in `comune/KICKOFF.md` e la motivazione in `decisioni.md`.

---

## K1 – Strumento di pianificazione

> **Aggiornamento 25/11.** Il prof ha indicato di usare **Microsoft Project** per i Gantt, quindi K1 non ha più alternative.
> - **Strumento:** MS Project Professional per tutti e tre. ProjectLibre non è più un'opzione.
> - **File di scambio:** il formato nativo `piano_iniziale.mpp`. In più un export XML (`piano_iniziale.xml`), solo come copia di riserva per chi deve aprirlo da un computer senza Project.
> - **I CSV restano la fonte dei numeri:** il percorso critico di Project si confronta con `script/cpm.py`.
> - **Da verificare:** la licenza (Azure Dev Tools for Teaching con l'account Insubria) e un computer Windows per ciascuno. Project non esiste per Mac: chi ha un Mac usa una macchina virtuale Windows, un PC del laboratorio o il computer di un altro del gruppo.
>
> Sotto resta il confronto fatto al kickoff, utile per la motivazione nel report.

**Cosa deve fare lo strumento.** Deve coprire i passi della pianificazione della lezione 08, quelli che il prof mostra con MS Project:
1. WBS con summary task e WP;
2. vincoli FS/SS/FF/SF con lag;
3. schedulazione iniziale con ES/EF/LS/LF, slack e percorso critico;
4. Gantt;
5. posizionamento ASAP/ALAP come proprietà del task;
6. istogramma delle risorse per vedere i picchi;
7. livellamento.

Inoltre Marco e Giorgio lavorano **sullo stesso piano, uno dopo l'altro** (piano iniziale → piano livellato), quindi il file deve passare tra due computer senza perdere niente.

| Criterio | MS Project Professional | ProjectLibre | Solo fogli di calcolo / Python |
|---|---|---|---|
| Passi 1–5 | Sì | Sì | Solo calcolo, il Gantt va disegnato a mano |
| Istogramma delle risorse (6) | Sì | Sì | No |
| Livellamento automatico (7) | Sì | **No**: si livella a mano guardando l'istogramma (confermato dal forum ufficiale di ProjectLibre) | No |
| Sistemi operativi | Solo Windows | Windows, Mac, Linux | Tutti |
| Costo | Licenza, forse gratis con Azure Dev Tools for Teaching se Insubria aderisce (altre università italiane, per esempio Polimi, lo danno agli studenti): **da verificare** | Gratuito | Gratuito |
| Scambio | `.mpp`, XML | Apre e salva `.mpp` e XML di MS Project | CSV |

**Proposta**
1. **MS Project** se almeno Giorgio lo può installare (è lui che livella), altrimenti **ProjectLibre**.
2. **File di scambio: XML di MS Project** (`piano_iniziale.xml`), che apre sia MS Project sia ProjectLibre. La scelta dello strumento di ciascuno non blocca l'altro.
3. **I numeri vengono dai CSV, non dallo strumento.** `stime.csv`, `dipendenze.csv` e `cpm.csv` sono la fonte, e `script/cpm.py` calcola ES/EF/LS/LF e gli slack con la convenzione del prof. Lo script riproduce esattamente l'esempio della lezione 08 (ES/EF/LS/LF uguali, slack 9, 0, 7, 7, 0). Lo strumento serve per Gantt, istogrammi e livellamento, e il suo percorso critico si confronta con quello dello script: se non coincidono, c'è un errore da trovare.

**Motivazione**
- È lo strumento delle lezioni, quindi le slide useranno le stesse viste che il prof conosce.
- Il rischio vero è che solo uno di noi possa usarlo. Il formato XML e i CSV come fonte dei numeri lo eliminano.
- Se resta solo ProjectLibre, livellare a mano non toglie niente al voto. Il prof chiede di mostrare i metodi (ritardo sfruttando lo slack, divisione dei task, allocazione non uniforme, aggiunta di risorse), e applicati a mano si vedono meglio di un clic su "livella".

**Da fare in riunione:** ognuno prova ad accedere ad Azure Dev Tools for Teaching con l'account Insubria e dice se trova Project Professional.

---

## K2 – Data di inizio e calendario

### Il calendario (decisione B2)

**Il vincolo che viene dal Task 2.** Nel Task 2:
- un PM vale **152 ore, con ferie e festivi già esclusi**;
- la durata di COCOMO II (TDEV) è in **mesi di calendario**.

Quindi in un mese di calendario una persona dà 152 ore, e in un anno 12 × 152 = **1.824 ore**. Il calendario dello strumento deve dare esattamente queste ore: se ne dà di più il piano si accorcia senza motivo, se ne dà di meno si allunga senza motivo.

| Opzione | Ore per persona all'anno | Effetto |
|---|---|---|
| 8 h, lunedì–venerdì, nessun festivo (default degli strumenti) | circa 2.090 | Il piano si **accorcia** del 13%: ferie e festivi spariscono |
| 8 h, con festivi e chiusure collettive | circa 1.910 | Il piano si **accorcia** del 5%: mancano le assenze individuali (malattia, permessi, formazione) |
| 8 h, con festivi e chiusure, e mesi da 21 × 8 = 168 h al posto di 152 | circa 1.910, ma con il PM gonfiato a 168 h | Ferie e festivi **contano due volte** (nel calendario e nel PM): il piano si **allunga** senza motivo |
| **Calendario reale con giornata effettiva tarata** | **1.816** (−0,4% rispetto a 1.824) | Coerente con il Task 2 |

**Proposta:**
- Lunedì–venerdì, con le **festività nazionali italiane** (compresa Pasquetta).
- **Due chiusure collettive**: le due settimane di agosto con Ferragosto e la settimana di Natale (24–31/12). Risultato: 239 giorni lavorativi nel 2027 e 238 nel 2028.
- **Giornata di 7,6 ore effettive.** L'equivalenza è comoda e si ricorda: **20 giorni lavorativi × 7,6 h = 152 h = 1 PM**.
- Durata di un WP in giorni = effort in ore ÷ (persone × 7,6).

**Motivazione**
- Peccato 2 di McConnell (lezione 08): i piani dimenticano ferie, malattie e formazione. Con questo calendario le ferie ci sono, e una volta sola.
- Le ferie collettive si mettono nel calendario perché hanno una data e lo strumento deve saltarle.
- Le assenze individuali (malattia, permessi, formazione) non hanno una data prevedibile, quindi si distribuiscono nelle 0,4 ore che mancano alle 8 del contratto: circa 12 giorni a persona all'anno.

### La data di inizio

**Il vincolo che viene dal Task 2.**
- Release unica sulla durata nominale di **17,7 mesi**, con partenza "circa 18 mesi prima della stagione" (DEC-14). Il margine è di **0,3 mesi**.
- La Transition comprende installazione, migrazione dei dati e formazione: la fanno insieme a noi la segreteria e i volontari dell'associazione.
- Il Task 2 lavora in mesi medi, senza date.

**Ipotesi da confermare in riunione:** la stagione inizia **martedì 1 settembre 2028**. È l'inizio tipico dell'attività delle società sportive dilettantistiche, e il Task 2 non ha fissato un giorno preciso.

Con il calendario sopra le date diventano queste (`python script/calendario.py`):

| Inizio | LCO | LCA | IOC | PRR | Giorni lavorativi tra PRR e 1/9/2028 |
|---|---|---|---|---|---|
| A. lun 1/3/2027 (18 mesi prima) | 20/4/2027 | 30/9/2027 | 22/6/2028 | **24/8/2028** | 5 |
| **B. lun 1/2/2027 (19 mesi prima)** | 22/3/2027 | 2/9/2027 | 24/5/2028 | **13/7/2028** | 25 |

**Che cosa mostra il calendario.** I 17,7 mesi del Task 2 sono mesi medi. Nel calendario reale la finestra marzo 2027 – agosto 2028 contiene due agosti, quindi l'opzione A finisce in 17,8 mesi di calendario. Soprattutto, la Transition dell'opzione A cade a luglio-agosto 2028:
- attraversa la chiusura di agosto;
- richiede i volontari proprio quando sono in ferie;
- arriva al PRR una settimana prima della stagione.

Il margine di 0,3 mesi del Task 2 in pratica non c'è più.

**Proposta: opzione B, inizio lunedì 1 febbraio 2027 (mese 0).**

**Motivazione**
- Il PRR cade a metà luglio, con installazione e formazione prima delle ferie.
- Restano **25 giorni lavorativi più agosto** prima della stagione. È il margine vero per il rischio "ritardo rispetto all'inizio della stagione", che il Task 2 passa al Task 4. Diventa visibile nel piano invece di restare implicito.
- **Non cambia nessun numero consegnato:** effort 82,9 PM, durata 17,7 mesi (353,9 giorni lavorativi), costo 414,5 k€. Cambia solo quando si parte, che dipende dalla firma del cliente. Il Task 2 parlava già di "circa" 18 mesi.
- È un risultato della pianificazione da mostrare nel deck: "con il calendario reale, partire 18 mesi prima porta la Transition ad agosto, quindi consigliamo 19 mesi".

**Se il gruppo preferisce l'opzione A**, lo si scrive come decisione: il PRR al 24/8 e la Transition in estate diventano un rischio esplicito del Task 4.

Nel deck il Gantt resta in **mesi dall'inizio**, come nel Task 2. Le date reali compaiono solo per le milestone e per la stagione.

---

## K6 – Numero di iterazioni per fase (decisione B3)

**Le regole del prof (lezione 08, fasi del RUP):**
- **Inception:** 2 iterazioni se c'è un sistema esistente da analizzare, altrimenti 1.
- **Elaboration:** il numero dipende dai rischi architetturali da eliminare, almeno 2 se il processo è complesso (sistema nuovo per l'organizzazione, tecnologie nuove…).
- **Construction:** dipende dalla capacità del team di lavorare per incrementi e dalla quantità di funzionalità da consegnare.
- **Transition:** almeno 2 se c'è un beta test.

| Fase | Il nostro caso (dal Task 1 e dal Task 2) | Iterazioni | Durata in giorni lavorativi |
|---|---|---|---|
| Inception | Sistema nuovo. L'associazione oggi usa fogli e carta: sono dati da migrare in Transition, non un sistema da analizzare. Task 1 e Task 2 fanno già parte di questa fase | **1** (I1) | 35 |
| Elaboration | I rischi architetturali sono quelli lasciati aperti dal Task 2 (RESL Nominal): framework front-end da scegliere, interfacce dei provider (pagamenti, prenotazioni), dati sanitari dei certificati (DEC-22). In più il dominio sportivo è nuovo per l'azienda | **2** (E1, E2) | 106 (circa 53 + 53) |
| Construction | 6 moduli e 490 UFP, 6 persone in media, team CMM 2 con 3 anni di gestionali web, quindi capace di lavorare per incrementi | **3** (C1, C2, C3) | 177 (58 + 64 + 56, in proporzione agli UFP) |
| Transition | Beta test con l'associazione: pilota con la segreteria, poi formazione dei volontari e avvio | **2** (T1, T2) | 35 (circa 18 + 18) |

### Elaboration

| Iterazione | Contenuto | Fine |
|---|---|---|
| E1 | Requisiti di base (SSRD), valutazione e scelta del framework front-end con la **revisione PVOL** promessa dal Task 2, spike sulle API del provider di pagamento (sandbox) e del servizio di prenotazione, prima descrizione dell'architettura | Architettura candidata, framework scelto |
| E2 | Architettura di riferimento con i componenti critici (pagamenti, certificati medici e privacy), **nuova stima con Post-Architecture** promessa dal Task 2 | **LCA** |

Due iterazioni perché i rischi sono di due tipi. Prima si scelgono le tecnologie (E1): il framework decide il PVOL e la ristima. Poi si costruisce e si prova l'architettura su quelle scelte (E2). Con una sola iterazione la scelta del framework e l'architettura sarebbero in parallelo, e un cambio di framework a metà fase butterebbe via lavoro.

### Construction

**Per moduli, con iterazioni bilanciate per UFP e ordinate secondo le dipendenze tra i moduli del Task 1:**

| Iterazione | Moduli | UFP | Perché in quest'ordine | Fine |
|---|---|---|---|---|
| C1 | A Configuration and access + B Members and certificates | 160 | Utenti, ruoli e soci sono la base: tutti gli altri moduli leggono i soci. I certificati medici, il dato più delicato, si fanno e si verificano subito | Alpha 1 |
| C2 | C Teams and sports activity + E Fees and payments | 176 | Servono i soci di C1. I pagamenti sono l'integrazione esterna più rischiosa e vanno presto, così un problema si scopre quando c'è ancora tempo (posizionamento per rischio, lezione 08) | Alpha 2 |
| C3 | D Facilities (con prenotazioni) + F Public portal (con news e sponsor) | 154 | Leggono squadre e attività di C2. Contengono i **due blocchi opzionali** del Task 1 (+13 e +41 UFP): così sono gli ultimi, e se il cliente decide di toglierli (DEC-23) si tolgono senza disfare il resto | Beta = **IOC** |

Le release alpha e beta sono quelle della WBS MBASE/RUP del manuale COCOMO II (Tabella 50: "Alpha release" e "Beta release (IOC)").

**Alternative scartate**

| Alternativa | Perché no |
|---|---|
| 6 iterazioni, una per modulo (circa 30 giorni ciascuna) | Sei cicli di integrazione e rilascio invece di tre, quindi più costo di gestione. Inoltre i moduli dipendono l'uno dall'altro (C ha bisogno di B) e verrebbero costruiti in serie, con 6 persone su un modulo solo |
| 2 iterazioni (circa 88 giorni ciascuna) | Il cliente vede il prodotto per la prima volta dopo più di 4 mesi di Construction. I pagamenti finirebbero nella seconda metà e un problema arriverebbe tardi |

### Transition

| Iterazione | Contenuto | Fine |
|---|---|---|
| T1 | Installazione in produzione, migrazione dei dati dai fogli dell'associazione, pilota con la segreteria (beta test) | Pilota concluso |
| T2 | Correzioni dal pilota, formazione dei volontari, avvio | **PRR** |

Due iterazioni perché c'è il beta test (regola del prof). Una sola ("big bang") è prevista solo quando l'ambiente la impone, e non è il nostro caso.

### Incrementi del 5% per complessità (decisione B4): proposta di non applicarli

La lezione 08 dice che la durata totale del progetto può aumentare del 5% per ogni fase complessa. Proponiamo di **non** applicare l'aumento:

1. **Doppio conteggio.** La nostra durata non è un'ipotesi: viene da COCOMO II (TDEV). COCOMO misura già la novità del prodotto (PREC), l'esperienza del team (PREX) e la volatilità della piattaforma (PVOL). Aggiungere il 5% per "sistema nuovo per l'organizzazione" conterebbe due volte gli stessi fattori.
2. **La Construction non è complessa** secondo i criteri del prof:
   - c'è un ambiente di test separato (cloud di test e staging, nei costi non di personale);
   - il team è in una sola sede (FCIL del Task 2);
   - il team conosce la tecnologia (Java, TypeScript, PostgreSQL).
3. **Una sola release**, quindi non si applica nemmeno il +15% della Transition.
4. **L'incertezza è un rischio, non durata.** Il Task 2 ha già passato l'incertezza della stima al Task 4 come riserva. Metterla anche nella durata la conterebbe due volte e la nasconderebbe.

**Effetto:** con il 5% sulla sola Elaboration la durata salirebbe di 0,9 mesi (17,7 × 5%), tre volte il margine di 0,3 mesi. Le condizioni di complessità le usiamo per scegliere il numero di iterazioni (2 in Elaboration), non per allungare la durata. Lo diciamo nella slide 8.
