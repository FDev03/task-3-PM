# Parte B – lavoro preparatorio (prima della WBS)

Cosa si può fare prima di giovedì 26/11, quando arriva `wbs.csv`. Tutti i numeri si ricalcolano con gli script in `script/`.

| File | Cosa fa | Comando |
|---|---|---|
| `script/topdown.py` | Matrice top-down fase × attività × modulo | `python script/topdown.py` |
| `script/calendario.py` | Calendario (K2), date di fine fase, giorni lavorativi per mese | `python script/calendario.py --inizio 2027-02-01 --scrivi` |
| `script/cpm.py` | Passata in avanti e all'indietro, slack totale e libero, percorso critico | `--esempio-prof`, `--esempio-b`, oppure senza argomenti sul piano vero |
| `script/costi.py` | `dati/costi_non_personale.csv` con fonti e date | `python script/costi.py` |

---

## 1. Matrice top-down (slide 7, decisione B1)

**Come si calcola**

Effort(fase, attività, modulo) = PM_EC × q_fase × p_attività,fase × u_modulo

| Simbolo | Significato | Valore |
|---|---|---|
| PM_EC | Effort COCOMO II di Elaboration + Construction (Task 2) | 70,256 PM |
| q_fase | Quota della fase sull'effort COCOMO (manuale COCOMO II.2000, Tabella 57) | 6 / 24 / 76 / 12% |
| p_attività,fase | Quota dell'attività dentro la fase (Tabella 57) | vedi `DATI_DI_PARTENZA.md` |
| u_modulo | Quota di UFP del modulo (Task 1). Vale solo per Requirements, Design, Implementation e Assessment | 74/490 … 65/490 |

Management, Environment/CM e Deployment non si dividono per modulo: sono **trasversali** e diventano i WP di gestione (fase `PM`) e di ambiente/rilascio. È anche l'indicazione della lezione 08: la gestione del progetto è lavoro del progetto, e va nella WBS.

**Matrice componente × fase (come nella lezione 06), in ore** (`dati/matrice_modulo_fase.csv`):

| Modulo | Inception | Elaboration | Construction | Transition | Totale ore | PM | Costo |
|---|---|---|---|---|---|---|---|
| A | 70,6 | 298,0 | 1.005,1 | 98,7 | 1.472,4 | 9,69 | 48.435 € |
| B | 82,1 | 346,4 | 1.168,0 | 114,7 | 1.711,2 | 11,26 | 56.289 € |
| C | 111,7 | 471,2 | 1.589,1 | 156,1 | 2.328,0 | 15,32 | 76.580 € |
| D | 85,0 | 358,4 | 1.208,8 | 118,7 | 1.770,9 | 11,65 | 58.253 € |
| E | 56,3 | 237,6 | 801,3 | 78,7 | 1.174,0 | 7,72 | 38.617 € |
| F | 62,0 | 261,8 | 882,8 | 86,7 | 1.293,3 | 8,51 | 42.544 € |
| Trasversali (–) | 173,0 | 589,5 | 1.460,9 | 627,9 | 2.851,3 | 18,76 | 93.792 € |
| **Totale** | **640,7** | **2.562,9** | **8.116,0** | **1.281,5** | **12.601,1** | **82,90** | **414.511 €** |

Il totale coincide con il Task 2 (82,9 PM, 414,5 k€). Le ore sono 12.601,1 a precisione piena, contro le 12.600,8 di `controlli.py` (che usa 82,9 arrotondato): lo scarto è 0,002%.

**Attenzione per la slide 7.** Nel Task 2 (slide 14) il modulo A ha 12,5 PM "in tutte le fasi" perché lì anche management e deployment sono divisi per UFP. Qui A ha 9,69 PM più la sua parte dei 18,76 PM trasversali. Il totale è lo stesso, cambia solo dove si contano le attività comuni. Va detto in una riga.

**Matrice fase × attività, in ore** (`dati/matrice_fase_attivita.csv`): management 1.388 h, environment/CM 739, requirements 1.405, design 2.394, implementation 3.387, assessment 2.563, deployment 724.

**Quando arriva la WBS** l'effort di ogni WP sarà la cella (fase, attività, modulo) che il WP copre, divisa tra i WP della stessa cella in proporzione a un peso da concordare con Francesco (per esempio il numero di funzioni del Task 1 nel WP, oppure parti uguali). Il controllo bottom-up a campione (WP dell'Elaboration) si fa stimando ore per ore i WP di una o due celle e confrontandoli con la cella.

---

## 2. Milestone (decisione B6)

Le milestone hanno durata zero e sono un modo semplice, a grana grossa, di misurare l'avanzamento (lezione 08). Proposta:

| Milestone | Quando | Cosa la chiude | Perché è un punto di controllo |
|---|---|---|---|
| **LCO** – Life Cycle Objectives | Fine Inception | Obiettivi, requisiti di massima, stima e piano concordati. Firma del contratto | Il cliente si impegna. Senza LCO non parte l'Elaboration |
| Framework front-end scelto | Dentro E1 | Valutazione dei framework conclusa | Promessa del Task 2: da qui parte la **revisione PVOL** (WP subito dopo) |
| Credenziali di prova del servizio di prenotazione | Dentro E1 | Il fornitore esterno consegna l'accesso all'API | Acquisizione da terzi: è l'esempio del prof di milestone. Ha un lag e può essere critica (vedi l'esempio CPM sotto) |
| **LCA** – Life Cycle Architecture | Fine Elaboration | Architettura approvata, rischi principali risolti o coperti dal piano dei rischi | Promessa del Task 2: **nuova stima con Post-Architecture**. Se la stima cambia, si ripianifica la Construction |
| Alpha 1 | Fine C1 | Moduli A e B integrati | Prima verifica del ritmo della Construction |
| Alpha 2 | Fine C2 | Moduli C ed E, pagamenti compresi | L'integrazione più rischiosa è chiusa |
| **IOC** – Initial Operational Capability | Fine C3 (beta) | Sistema completo installato per il pilota | Si entra in Transition |
| **PRR** – Product Release Review | Fine Transition | Prodotto rilasciato, utenti formati | Fine del progetto. Va prima dell'inizio della stagione (scadenza, non milestone del progetto) |

LCO, LCA, IOC e PRR sono le milestone del manuale COCOMO II per MBASE/RUP (Tabella 43) e quelle consegnate nel Task 2 (slide 14). Le altre quattro sono milestone interne, utili per il controllo nel Task 4.

---

## 3. Tipi di vincolo e lag (decisione B5)

Regola del prof: si mettono vincoli **solo tra WP** (i summary task seguono) e **solo quelli necessari**, senza pensare alle risorse. Il fatto che la stessa persona non possa fare due cose insieme si risolve dopo, con il livellamento. Esempi che useremo, da agganciare ai `wbs_id` veri:

| Tipo | Esempio | Perché |
|---|---|---|
| FS | Fine della valutazione del framework → inizio del front-end dei moduli | Non si scrive interfaccia senza il framework |
| FS con lag 10 gg | Richiesta delle credenziali API di prenotazione → spike sull'API | 1 giorno di lavoro, poi circa 10 giorni lavorativi di attesa del fornitore (ipotesi da verificare). È come l'esempio del prof del componente acquistato da terzi: durata ed effort sono cose diverse |
| SS con lag 5 gg | Inizio dei requisiti (SSRD) → inizio della descrizione dell'architettura | L'architettura parte quando c'è una prima base di requisiti, senza aspettare che siano finiti |
| FF con lag 3 gg | Fine della descrizione dell'architettura → fine del prototipo architetturale | Il prototipo può finire solo dopo la descrizione che verifica, con qualche giorno per l'ultima prova |
| SF | Non lo usiamo | Serve per i passaggi di turno, che nel nostro progetto non ci sono. Lo diciamo per mostrare che abbiamo considerato tutti i tipi |

---

## 4. Percorso critico calcolato a mano (slide 9)

Frammento di E1 con WP e durate **di esempio** (giorni lavorativi), finché non ci sono i WP veri. Contiene un FS con lag, un SS, un FF e due milestone. `python script/cpm.py --esempio-b`:

| Id | WP | Durata | ES | EF | LS | LF | Slack totale | Slack libero |
|---|---|---|---|---|---|---|---|---|
| E1 | Requirements baselining (SSRD) | 10 | 1 | 10 | 5 | 14 | 4 | 3 |
| E2 | Front-end framework evaluation | 8 | 1 | 8 | 2 | 9 | 1 | 0 |
| E4 | Request booking API credentials | 1 | 1 | 1 | 1 | 1 | **0** | 0 |
| M1 | Milestone: framework chosen | 0 | 9 | 8 | 10 | 9 | 1 | 0 |
| E7 | Payment provider spike (sandbox) | 5 | 9 | 13 | 13 | 17 | 4 | 4 |
| E5 | Booking API spike (FS da E4, lag 10) | 6 | 12 | 17 | 12 | 17 | **0** | 0 |
| E3 | PVOL review | 1 | 9 | 9 | 27 | 27 | 18 | 18 |
| E6 | Architecture description (SS da E1 +5, FS da M1) | 15 | 9 | 23 | 10 | 24 | 1 | 1 |
| E8 | Architecture prototype (SS da E6 +5, FF da E6 +3, FS da E5 ed E7) | 10 | 18 | 27 | 18 | 27 | **0** | 0 |
| M2 | Milestone: end of E1 | 0 | 28 | 27 | 28 | 27 | **0** | 0 |

**Percorso critico: E4 → (lag 10) → E5 → E8 → M2, 27 giorni.**

**Come leggerlo (per il paragrafo del report):**
- Il percorso critico non passa per il lavoro più lungo (l'architettura, 15 giorni) ma per l'attesa del fornitore esterno.
- La richiesta delle credenziali dura un giorno ma va fatta il primo giorno (ASAP, decisione B7): un giorno di ritardo sposta la fine di E1.
- La revisione PVOL ha 18 giorni di slack totale e libero, quindi si può posizionare ALAP senza toccare nessun altro WP.

**Convenzione usata (quella delle slide del prof):**
- primo giorno = 1; EF = ES + durata − 1; LS = LF − durata + 1; slack totale = LS − ES;
- vincoli: FS: ES_b ≥ EF_a + 1 + lag; SS: ES_b ≥ ES_a + lag; FF: EF_b ≥ EF_a + lag;
- le milestone hanno durata 0, quindi EF = ES − 1: l'evento cade alla fine del giorno EF.

Lo script riproduce esattamente l'esempio della lezione 08 (`--esempio-prof`).

---

## 5. Persone nominali per WP (decisione B8), in attesa di `risorse.csv`

Profilo medio per fase del Task 2: 2,4 / 3,2 / 6,0 / 4,8 persone. Proposta di regola per `persone_nominali`:
- WP di sviluppo di un modulo (requirements, design, implementation, assessment): 1–2 persone. La regola 8/80 e quella del periodo di reporting tengono i WP piccoli, e su un WP piccolo più di 2 persone si intralciano.
- WP trasversali (management, CM): 1 persona a tempo parziale, con durata uguale alla fase o all'iterazione (sono WP "di livello" che durano quanto ciò che gestiscono).
- Controllo: la somma delle persone sui WP paralleli del piano iniziale deve avvicinarsi al profilo della fase. Se lo supera molto, si vede il picco che Giorgio dovrà livellare (problema 2 di `DATI_DI_PARTENZA.md`).

Durata = effort_ore ÷ (persone_nominali × 7,6), arrotondata al giorno intero (`controlli.py --ore-giorno 7.6`).

---

## 6. Calendario per mese (per Giorgio)

`dati/calendario.csv` dà i giorni lavorativi e le ore per persona di ogni mese dall'inizio proposto (1/2/2027, opzione B di K2). Se al kickoff si sceglie un'altra data, basta rilanciare `python script/calendario.py --inizio AAAA-MM-GG --scrivi`. Agosto ha 12 giorni lavorativi e dicembre 16: la curva dei costi di Giorgio scende in quei mesi.

---

## 7. Cosa resta dopo giovedì 26/11 (WBS congelata)

1. `stime.csv`: effort di ogni WP dalla cella top-down, persone nominali, durata, iterazione.
2. Controllo bottom-up a campione sui WP dell'Elaboration, con la differenza spiegata.
3. `dipendenze.csv` con i tipi e i lag sopra e un motivo per ogni riga.
4. `python script/cpm.py` → `cpm.csv`, poi `python comune/controlli.py --ore-giorno 7.6`.
5. `piano_iniziale.xml` nello strumento scelto a K1, con WP, durate, vincoli e milestone.
6. Slide 6–10 e 16, paragrafi del report.
