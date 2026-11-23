# Parte A – scheletro delle slide e del report (da trasformare in `slide/parte_A.pptx` e `report/slide_NN.md`)

Titoli in inglese come andranno nel deck. Note in italiano. I segnaposto `[[B: …]]` e `[[C: …]]` si riempiono il 1/12 con i file di Marco e Giorgio. Le decisioni hanno i codici provvisori (A1…A8): diventano DEC-25 e seguenti all'assemblaggio.

---

## Slide 1 – "The plan delivers the platform in 17.7 months with 55 work packages and a peak of [[C: picco]] people"
**Stepper:** panoramica dei 6 passi (WBS, Dependencies, Estimates, Schedule, Resources, Budget), senza badge.
**Contenuto**
- Riga di risultati, uno per passo:
  - WBS: 55 WP, 8 milestone, 4 fasi, 8 iterazioni;
  - Dependencies: [[B: numero di vincoli]];
  - Estimates: 82.9 PM, 12,601 person-hours;
  - Schedule: percorso critico di [[B: giorni]] giorni lavorativi;
  - Resources: picco di [[C: persone]] dopo il livellamento;
  - Budget: BAC [[C: BAC]].
- Tabella "Plan at a glance, phases with milestones and dates": fase, effort, durata, milestone e data.
  - Date: LCO 22/3/2027, LCA 2/9/2027, IOC 24/5/2028, PRR 13/7/2028, da confermare con [[C: baseline]].
  - Inizio 1/2/2027, stagione 1/9/2028.
- Una riga sotto: "Task 1 and Task 2 belong to Inception, and the plan covers all four phases."

**Report (1–2 paragrafi)**
- Cosa consegna il piano e come i 6 passi della pianificazione si incastrano. Ogni passo è di una parte, e i numeri tornano con il Task 2.
- Il messaggio chiave: la release unica sta prima della stagione con [[B/C: margine]] giorni lavorativi di margine.

## Slide 2 – "Task 2 fixed the objectives, and the plan adds policies, standards and tools" (A1)
**Stepper:** badge "1 WBS".
**Contenuto:** quattro riquadri, le quattro attività della pianificazione prima del piano operativo.
- **Objectives** (dal Task 2): 490 UFP, 82.9 PM, 17.7 months, €415k, release unica sulla durata nominale.
- **Strategies and policies:**
  - ciclo di vita MBASE/RUP con 4 fasi e iterazioni;
  - nessun fornitore esterno di sviluppo, solo provider di servizi;
  - dati nell'UE;
  - i blocchi opzionali li decide il cliente.
- **Working standards:** convenzioni di codice controllate nella pipeline, revisione di ogni merge, ispezione dei documenti prima di ogni milestone, baseline taggata in Git a ogni milestone, lingue della documentazione.
- **Operational alternatives:**
  - ambiente: repository, CI, test, staging e produzione su cloud UE;
  - strumento di pianificazione (decisione di Marco, K1);
  - calendario a 7.6 h effettive (decisione di Marco, K2).
- Striscia del calendario: 1/2/2027 inizio, 13/7/2028 PRR, 1/9/2028 stagione.

**Report**
- Perché si fissa il quadro prima della WBS: senza obiettivi precisi non si prendono buone decisioni durante il progetto.
- Cosa viene dal Task 2 e cosa è nuovo.
- Come le politiche spiegano la WBS: nessun WP di acquisto di componenti, solo l'attesa delle credenziali di un servizio.

## Slide 3 – "The WBS adapts the COCOMO II template and decomposes by phases, iterations and modules" (A2, A3, A4)
**Stepper:** nessun badge (passo 1 continua).
**Contenuto**
- **Sinistra, tabella "Decomposition criteria considered and where each one is used":**
  - fasi → livello 1, coincidono con LCO, LCA, IOC, PRR e l'effort torna con il Task 2;
  - release → livello 2 (alpha 1, alpha 2, beta);
  - funzioni (moduli A–F del Task 1) → livello 3;
  - parti → scartato, i componenti si conoscono solo a LCA;
  - obiettivi → scartato;
  - geografico → scartato, una sola sede.
- **Destra, tabella "How the COCOMO II MBASE/RUP template was adapted":**
  - kept: 7 attività, pacchetti di milestone, versioni del life cycle plan, alpha e beta;
  - reordered: fase prima dell'attività;
  - removed: elementi COTS, generazione successiva;
  - added: framework e PVOL, ristima Post-Architecture, credenziali e spike, modello dei dati, migrazione dei dati, pilota, formazione, blocchi opzionali.
- **Riquadro A4:** gestione e integrazione sono WP espliciti.
  - 11 WP di gestione, 1,408 h, 11% dell'effort;
  - 3 WP di integrazione, 15.5 PM, più dei 11.1 PM di diseconomia del Task 2, senza ore aggiunte.
- **Riga sotto:** tutte le celle fase × attività × modulo sono coperte al 100%, quindi nessuna attività è stata dimenticata.

**Report**
- Primo paragrafo: tecnica (template contro top-down e analogia, nessun progetto simile) e cosa si è adattato. Applicarlo così com'è sarebbe un piano preconfezionato. Ambiente e migrazione dei dati sono proprio le attività che i piani di solito dimenticano.
- Secondo paragrafo: criterio a tre livelli e criteri scartati. I WP non cambiano se si raggruppano per modulo. Perché la gestione e l'integrazione hanno i loro WP.

## Slide 4 – "Four phases, eight iterations and 55 work packages, with the optional blocks separable" (A3, A6)
**Stepper:** nessun badge.
**Contenuto**
- **WBS grafica, livelli 1–3:** radice → 4 fasi → 8 iterazioni → sotto ogni iterazione la colonna dei suoi WP e milestone, con codice e nome breve.
  - Otto colonne: I1, E1, E2, C1, C2, C3, T1, T2.
  - Codici uguali a `wbs.csv`.
- **Legenda a colori:**
  - gestione e integrazione;
  - blocco booking;
  - blocco news;
  - WP dettagliati (pieni) contro pacchetti di pianificazione (chiari);
  - milestone (rombo).
- **Riquadro A6:**
  - booking = 3 WP + 1 milestone, 175 h nei WP marcati;
  - news = 1 WP, 394 h;
  - il costo di blocco del Task 2 (€10k e €32k) resta quello da dare al cliente, perché comprende gestione, test e integrazione sparsi nel piano.
- **Rimando:** "Task descriptions in the appendix".

**Report**
- Come leggere la WBS. Perché i blocchi stanno in C3 e in WP separati: il cliente può toglierli senza toccare il resto, e servono come ultima leva del livellamento.
- Perché le ore dei WP marcati sono meno del costo di blocco.

## Slide 5 – "Work packages are planned in detail only when they are about to start" (A5, A8)
**Stepper:** nessun badge.
**Contenuto**
- **Il conto:** 82.9 PM × 152 h = 12,601 h, e con WP da 80 h servirebbero almeno 158 WP decisi 18 mesi prima.
- **Le tre regole:**
  - 8/80, letta come 1–10 giorni;
  - reporting period: status meeting ogni due settimane, quindi un WP di una persona arriva al massimo a 10 × 7.6 = 76 h, dentro le 80;
  - "if it's useful": al massimo due ruoli e un responsabile per WP.
- **Tabella "Reporting period options compared":**

  | Periodo | Riunioni | Ore | % del management | WP dettagliati |
  |---|---|---|---|---|
  | settimana | 71 | 332 h | 24% | 40 |
  | **due settimane** | **35** | **166 h** | **12%** | **22** |
  | mese | 18 | 83 h | 6% | ritardi visti dopo 4 settimane |

- **Linea del tempo a ondate (rolling wave):**
  - adesso Inception ed E1, 24 WP dettagliati, da 8 a 135 h, tutti entro i 10 giorni;
  - E2 dettagliata alla fine di E1;
  - Construction dettagliata a LCA, con la ristima Post-Architecture;
  - Transition dettagliata a IOC.
- **Riga:** come si controlla un pacchetto. Non si esegue mai così com'è. Fino al dettaglio porta stima, risorse e budget. In Construction l'avanzamento si misura con i processi elementari del Task 1 completati.

**Report**
- Primo paragrafo: perché non 158 WP. Il piano macro va fatto subito da un capo all'altro, il dettaglio poche settimane alla volta. Un piano dettagliato troppo presto diventa un piano da scaffale. Chi dettaglia e quando, nelle versioni del life cycle plan del template.
- Secondo paragrafo: perché due settimane, con i numeri della tabella. Il margine di 25 giorni lavorativi rende un mese di ritardo non visto troppo costoso.

## Appendice A1–A6 – "Appendix – Task descriptions (N of 6): …" (A7)
**Colonne:** ID, Work package, Deliverable, Completion criterion, Effort (PM), Duration (working days), Predecessors, Resources. Generate con `python comune/controlli.py --genera-descrizioni`.
**Marcature:** colore per blocco opzionale e per pacchetto di pianificazione. Milestone in corsivo, con effort e durata 0. Titolo della tabella in ogni slide.

| Slide | Righe | Titolo indicativo |
|---|---|---|
| A1 | 1.1.1–1.1.9, 2.1.1–2.1.4 (13) | "…(1 of 5): Inception sets the objectives and E1 starts the requirements baseline" |
| A2 | 2.1.5–2.1.18 (14) | "…(2 of 5): E1 removes the technology risks" |
| A3 | 2.2.1–2.2.9, 3.1.1–3.1.5 (14) | "…(3 of 5): E2 builds the architecture and C1 the base modules" |
| A4 | 3.2.1–3.3.9 (14) | "…(4 of 5): C2 and C3 complete the modules and the optional blocks" |
| A5 | 4.1.1–4.2.5 (8) | "…(5 of 5): Transition installs, pilots and releases" |

**Report (un paragrafo per slide):** cosa fa quel gruppo di WP. I WP con un deliverable non ovvio (per esempio 1.1.2 e 1.1.5, cioè Task 1 e Task 2 già completati, o 2.1.12 con l'attesa del fornitore). La prima slide spiega i campi e perché ci sono: sono le caratteristiche di un task del piano operativo, cioè durata, risorse e relazioni, più deliverable e criterio per il controllo.
