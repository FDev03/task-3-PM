# Parte A – Scope (Francesco)

**Responsabilità:** dire *che cosa* si fa. Quadro del piano, WBS, dimensione dei work package (WP), descrizioni dei task. In più l'unione delle slide e dei paragrafi di tutti nel deck e nel report finali.

Lezione di riferimento: 08 Planning, slide 4–8 e 27–45. Poi il manuale COCOMO II.2000 (Tabelle 49–50, template di WBS). Tutto in `materiale_corso/`.

## Da dove partire

1. Leggi `comune/DATI_DI_PARTENZA.md`, `comune/REGOLE.md` e la parte su `wbs.csv` di `comune/INTERFACCE.md`.
2. **Prima del kickoff (lun 23/11):** prepara le proposte per K4 (criterio e codici dei WP), K5 (campi delle descrizioni) e K7 (periodo di reporting).
3. **Da lunedì a mercoledì:** costruisci la WBS e presentane la bozza al **walkthrough di mercoledì 25/11 sera** (issue #12, regole in `comune/REGOLE.md`, sezione 7). Poi correggi e pusha `dati/wbs.csv` entro **gio 26/11**. Marco e Giorgio la aspettano. Poi chiudi la issue #3.
4. Poi slide 1–5 e descrizioni dei task. **Martedì 1/12:** revisione della parte C (issue #8) e inizio dell'assemblaggio. **Mercoledì 2/12:** deck montato a Marco e Giorgio la mattina, la sera riunisci le slide corrette dagli autori (issue #9). **Giovedì 3/12:** consegna (issue #10).

## Slide

| # | Messaggio (titolo indicativo) | Contenuto | Concetti del prof da usare |
|---|---|---|---|
| 1 | Titolo e risultati: "The plan delivers the platform in X months with Y work packages and a peak of Z people" | Numero di WP, durata, lunghezza del percorso critico, picco di personale dopo il livellamento, budget (BAC). I numeri si mettono il 1/12, quando arrivano quelli di B e C | – |
| 2 | Il quadro in cui si pianifica | Obiettivi (prodotto, durata, costo dal Task 2), ciclo di vita MBASE/RUP, release unica, politiche (niente fornitori di sviluppo esterni, solo i provider), standard di lavoro (convenzioni, revisioni, versionamento), ambiente di sviluppo, strumento di pianificazione (K1). Il Task 1 e il Task 2 sono già Inception | 08/4–8: definire obiettivi, strategie e politiche, standard, alternative operative |
| 3 | Fasi al primo livello, moduli al secondo | Tabella dei criteri di scomposizione (per parti, funzioni, obiettivi, fasi, release, geografico) con quello scelto e gli scartati. WP di project management e di integrazione espliciti | 08/32–36 (summary task e WP, criteri, i WP non cambiano tra scomposizioni), 08/43 (il PM è lavoro del progetto) |
| 4 | La WBS | WBS grafica, livelli 1–3. Codici uguali a `wbs.csv`. Blocchi opzionali riconoscibili | 08/28–31 (WBS grafica e testuale, a cosa serve) |
| 5 | Quanto è grande un WP | Regola 8/80, regola del reporting period (K7), regola "if it's useful". Il conto: 82,9 PM × 152 h = 12.600 h, quindi almeno 158 WP da 80 h. Decisione sul livello di dettaglio per fase, numero di WP risultante | 08/39–42 (dimensione dei WP), 08/108 (peccato 7: troppo dettaglio troppo presto) |
| Da decidere (deck principale o appendice) | Descrizioni dei task | WBS testuale in tabella: ID, nome, deliverable, criterio di completamento, effort, durata, predecessori, risorse. Tante slide quante servono, leggibili | 08/30 (WBS testuale) e la richiesta del prof: "all the relevant task descriptions" |

## Decisioni da prendere e motivare

Da scrivere in `decisioni.md`. Ognuna va **nella slide e nel report**.

| Codice | Decisione | Cosa deve dire la motivazione |
|---|---|---|
| A1 | **Quadro del piano** | Cosa riprendiamo dal Task 2 (release unica, 18 mesi, MBASE/RUP) e cosa aggiungiamo: standard, ambiente, strumento |
| A2 | **Tecnica per costruire la WBS** | Template del manuale (Tabelle 49–50) adattato al progetto, contro top-down puro o per analogia (08/37–38). Va mostrato cosa si toglie e cosa si aggiunge: applicarlo così com'è è il peccato 5 (08/106) |
| A3 | **Criterio di scomposizione** (K4) | Perché fasi e poi moduli: le fasi coincidono con le milestone del Task 2, i moduli con la misura del Task 1. Perché non per release (una sola) e non per funzioni |
| A4 | **WP di gestione e di integrazione espliciti** | Il PM è lavoro del progetto (08/43), e il management vale il 10–14% di ogni fase (Tabella 57). L'integrazione vale 11,1 PM di diseconomia di scala (Task 2, slide 14): se non è un WP, non si vede e non si controlla |
| A5 | **Dimensione dei WP e livello di dettaglio** | Con 8/80 su tutto servirebbero più di 158 WP, cioè micromanagement. Proposta: Inception ed Elaboration a livello 8/80 e reporting period, Construction a livello di modulo per iterazione, ripianificazione di dettaglio a LCA insieme alla ristima Post-Architecture (peccato 7, 08/108). Va spiegato come si monitora un WP grande (criterio di completamento) |
| A6 | **Blocchi opzionali nella WBS** | WP separati e marcati (`opzionale` in `wbs.csv`), così il cliente può toglierli e Giorgio può usarli nel livellamento come ultima risorsa |
| A7 | **Formato delle descrizioni dei task** (K5) | Quali campi e perché (stima, assegnazione, monitoraggio, 08/31), e dove stanno: nel deck principale o in appendice, da decidere entro il 30/11 con le due opzioni del `README.md` principale. In ogni caso dentro il deck, per tenerlo autonomo |

## Dipendenze

| Mi serve | Da chi | Quando | Cosa faccio nell'attesa |
|---|---|---|---|
| K3 ruoli, K4 codici, K6 iterazioni, K7 reporting | Kickoff | lun 23/11 | Preparo le proposte per K4, K5 e K7 |
| `risorse.csv` (codici dei ruoli) | Giorgio | mer 25/11 | Uso i ruoli decisi al kickoff |
| Effort, durate, predecessori (`stime.csv`, `dipendenze.csv`) | Marco | sab 28/11 | Scrivo le descrizioni e lascio i segnaposto nella tabella |
| Risorse per WP, picco, budget (`assegnazioni.csv`, `budget_mensile.csv`) | Giorgio | lun 30/11 | Segnaposto in slide 1 e nella tabella delle descrizioni |

**Quello che consegno:** `dati/wbs.csv` **congelata a gio 26/11**. Dopo gio 26/11, ogni modifica si concorda con Marco e Giorgio, perché le loro stime e assegnazioni si basano su quei codici.

## Assemblaggio (da martedì 1/12 a giovedì 3/12)

Assemblare vuol dire unire parti già finite. Si fanno solo ritocchi minori (parole, refusi, allineamenti, formato di una o due slide): ogni modifica di contenuto torna all'autore della slide, e quelle che toccano più parti si decidono insieme (`comune/REGOLE.md`, sezione 7).


1. Unire le slide di tutti in una copia di `comune/template_task3.pptx`: numerazione, stepper, font, colori.
2. Rinumerare le decisioni da DEC-25 e aggiornare i riferimenti in slide e report.
3. Montare il report .docx dai file `report/slide_NN.md`, con la struttura del Task 2.
4. Generare la tabella delle descrizioni con `python comune/controlli.py --genera-descrizioni` e controllare che lo script non dia errori.
5. Entro mercoledì 2/12 mattina, passare il deck e il report montati a Marco e Giorgio per il **controllo finale** (issue #15, `comune/REGOLE.md`, sezione 7). La sera riunire le slide che gli autori hanno corretto, e fare i ritocchi minori segnalati.
6. Mettere i file finali in `Francesco_A_Scope/consegna/`.

## Checklist

- [ ] Proposte K4, K5, K7 pronte per il kickoff
- [ ] Bozza della WBS presentata al walkthrough (mer 25/11)
- [ ] `dati/wbs.csv` pushata, `controlli.py` senza errori, issue #3 chiusa (gio 26/11)
- [ ] Slide 1–5 e slide delle descrizioni dei task in `slide/parte_A.pptx` (partendo da `comune/template_task3.pptx`)
- [ ] `report/slide_01.md` … `slide_05.md` e i paragrafi delle slide delle descrizioni
- [ ] `decisioni.md` con A1–A7
- [ ] Revisione della parte C fatta
- [ ] Slide 1–5 corrette, se il controllo finale segnala problemi (mer 2/12 sera)
- [ ] Deck e report finali in `consegna/` (issue #9), consegna al prof (issue #10)
