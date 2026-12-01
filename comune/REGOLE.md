# Regole

Obiettivo: il voto massimo. Il prof valuta come è stato svolto il task: **decisioni prese, risultati ottenuti, illustrati e discussi**. Ogni scelta va quindi motivata con i concetti delle sue lezioni (soprattutto 08 Planning, poi 06, 07, 10). La valutazione è definitiva: non si può riconsegnare.

## 1. Cosa consegna ognuno nella propria cartella

| File | Cosa contiene |
|---|---|
| `slide/parte_X.pptx` | Le proprie slide, partendo da una copia di `comune/template_task3.pptx` (template del Task 2 adattato: stessi font, colori, stili, stepper a 6 passi) |
| `report/slide_NN.md` | Un file per slide: titolo uguale a quello della slide e **1 o 2 paragrafi in inglese** che spiegano cosa mostra la slide, quali decisioni contiene e perché |
| `decisioni.md` | Le proprie decisioni nel formato della sezione 4 |
| `dati/` | I file di scambio descritti in `INTERFACCE.md` |
| (B e C) file dello strumento | Il piano nello strumento scelto al kickoff (K1) |

Una parte è **finita**, cioè pronta per essere unita alle altre senza modifiche, quando:
- `python comune/controlli.py` non dà errori sui suoi file;
- tutte le sue slide hanno il paragrafo del report;
- ogni decisione in `decisioni.md` compare in una slide;
- ogni numero nelle slide si ricalcola dai file in `dati/`;
- la revisione incrociata è chiusa;
- la parte è stata presentata al suo walkthrough (sezione 7);
- le slide sono già nel formato finale del template (titoli, stepper, tabelle, legende) e i paragrafi del report sono già scritti in inglese definitivo.

## 2. Regole del deck

- In inglese, circa 16 slide (massimo 17). Le descrizioni dei task stanno nell'appendice del report, non nel deck (decisione del gruppo del 30/11).
- **Autonomo:** nessun rimando a Word, Excel o file esterni, tranne il rimando della slide 4 all'appendice del report con le descrizioni dei task.
- **Titolo esplicativo:** dice il messaggio della slide, non l'argomento ("The critical path runs through Construction", non "Critical path"). Senza punto e virgola.
- **Ogni tabella ha un titolo** che dice cosa mostra.
- **Concetti delle slide del prof:** si usano, non si citano. Niente numeri di slide nel deck. I riferimenti come "08/40" in questa repo sono solo per noi.
- **Formule:** dicono da dove vengono e a cosa servono, con la legenda di ogni simbolo.
- **Numeri arrotondati** per la lettura (23, non 22.98), con i calcoli a precisione piena nei file.
- **Decimali con il punto** (70.3 PM), come nel Task 2. I termini sono quelli di `GLOSSARIO.md`: un nome per ogni concetto in tutto il deck.
- **Legende dei grafici** con colori, non con simboli o etichette di testo.
- Niente punti e virgola e niente "·" come separatore nel testo.
- Niente frasi telegrafiche o con aria da AI.
- **Stepper:** quello di `template_task3.pptx`, con i passi WBS, Dependencies, Estimates, Schedule, Resources, Budget. Il badge del passo solo nella slide dove il passo inizia.
- **Gantt leggibili.** Con decine di WP un Gantt intero non si legge su una slide. Nella slide va il Gantt per fasi e summary task, con il percorso critico evidenziato e le milestone, più eventualmente uno zoom su una parte significativa (per esempio un'iterazione della Construction). È anche un concetto del prof: livelli di dettaglio diversi per pubblici diversi (08/33). Esportate le immagini ad alta risoluzione.
- Dove serve per motivare, più testo o un diagramma: meglio una slide densa e chiara che una slide vuota che rimanda altrove.
- Tutti devono saper presentare tutto: il prof può chiedere la presentazione a chiunque.

## 3. Regole del report

- In inglese, nello stile del Task 2: per ogni slide un titolo `Slide N. <titolo della slide>` e 1–2 paragrafi.
- Spiega le decisioni con le alternative scartate e il motivo. Non ripete la slide parola per parola.
- Non parla di se stesso: niente "This document accompanies the slides".
- Francesco monta il .docx finale dai file `report/slide_NN.md` di tutti.

## 4. Decisioni

Ogni decisione si scrive in `decisioni.md` della propria cartella:

```
### B3 – Number of iterations per phase
- Contesto: cosa c'era da decidere e perché conta per il piano
- Alternative: le opzioni considerate
- Scelta: cosa abbiamo deciso
- Motivazione: perché, con il concetto del corso (riferimento solo per noi, per esempio 08/56–59)
- Effetto sui numeri: cosa cambia nel piano (durata, effort, costo, picco)
- Dove compare: slide N, report slide N
```

- Codici provvisori: A1, A2… (Francesco), B1… (Marco), C1… (Giorgio).
- All'assemblaggio Francesco li rinumera da **DEC-25**, perché il Task 2 si è chiuso con DEC-24. I numeri restano interni (`decisioni.md`): nel deck e nel report, come nel Task 2, ogni riquadro inizia solo con "Decision." o "Decisions." (decisione del gruppo del 1/12). Mappa in `Francesco_A_Scope/consegna/numerazione_decisioni.md`.
- Nel deck la decisione compare con il suo codice DEC, come nel Task 1 e nel Task 2.
- Una decisione che cambia i numeri di un altro si comunica subito, non a fine lavoro.

## 5. Regole della repo

- Ognuno scrive **solo nella propria cartella**.
- `comune/` si modifica solo con l'accordo di tutti: per esempio, dopo il kickoff si compila `KICKOFF.md`.
- `00_consegnati/` non si tocca.
- Messaggi di commit chiari: `B: dipendenze e milestone`, `C: carico prima del livellamento`.
- Prima di pushare un file di scambio: `python comune/controlli.py`, e niente push con errori.
- **Consegnare un file di scambio** (sezione "Interfacce") = pushare il file e chiudere la issue corrispondente: agli altri arriva la notifica. Chi lo riceve non lo modifica: se trova un errore, lo segnala a chi l'ha prodotto.
- Si lavora direttamente su `main`, ognuno nella propria cartella, senza pull request: la revisione incrociata si fa aprendo le slide e commentando nel gruppo.
- Prima di lavorare: `git pull`. Per evitare conflitti, file binari (pptx, mpp) solo nella propria cartella.
- Chi usa Claude gli fa leggere prima `CLAUDE.md` e `comune/`.

## 6. Sui file prodotti con Claude

Va bene usare Claude per calcolare, scrivere e costruire le slide. Prima di pushare, però, ognuno controlla tre cose:
- ogni numero torna con `DATI_DI_PARTENZA.md` e con i file degli altri;
- ogni concetto citato esiste davvero nelle slide del prof o nel manuale COCOMO II (in `materiale_corso/`);
- il testo non sembra scritto da un'AI.

Il prof valuta le decisioni: devono essere nostre e sappiamo spiegarle a voce.

## 7. Walkthrough e controllo finale

Due regole di processo, uguali per tutte e tre le parti, prese dalle lezioni del prof sul controllo della qualità (lezione 10: walkthrough e ispezioni).

**Walkthrough di gruppo (15–20 minuti, anche in call)**
- Ogni parte presenta le sue decisioni chiave **prima** di consegnare il file da cui dipendono gli altri:

| Quando | Chi presenta | Cosa | Prima di |
|---|---|---|---|
| mer 25/11 sera | Francesco (A) | Bozza della WBS: criterio di scomposizione, livello di dettaglio, WP di gestione e integrazione, blocchi opzionali (A3–A6) | Congelamento della WBS, gio 26/11 |
| ven 27/11 | Marco (B) | Metodo di stima, iterazioni, equivalenza delle ore nel calendario, incrementi per complessità, milestone, prime righe di `stime.csv` (B1–B4, B6) | Consegna del piano iniziale, sab 28/11 |
| sab 28/11 | Giorgio (C) | Metodi di livellamento e ordine in cui si applicano, soluzione del picco della Construction (C5, C6) | Inizio del livellamento |

- Si cercano problemi, non soluzioni: le correzioni le fa l'autore.
- L'autore porta la bozza del file e le decisioni scritte in `decisioni.md`.
- Serve anche a un'altra cosa: ognuno conosce le parti degli altri, come serve se il prof chiede di presentare.

**Assemblaggio (mar 1/12 – mer 2/12 mattina)**
- Assemblare vuol dire **unire** le slide e i paragrafi che ognuno consegna già finiti: ordine delle slide, numerazione, rinumerazione interna delle decisioni da DEC-25 (nel deck e nel report solo "Decision." o "Decisions."), montaggio del report .docx dai file `report/slide_NN.md`, tabella delle descrizioni generata dallo script.
- Chi assembla può fare solo **ritocchi minori**: qualche parola, un refuso, un allineamento, il formato di una o due slide.
- Tutto il resto torna a chi ha scritto la slide (regola sotto).

**Controllo finale (mer 2/12: deck montato la mattina, controllo il pomeriggio, correzioni la sera)**
- Chi produce un risultato non è chi lo verifica: Francesco assembla, **Marco e Giorgio controllano** il deck e il report montati.

**Chi corregge cosa (vale per tutte le fasi: walkthrough, revisione incrociata, controllo finale)**
- **Ritocco minore** (parole, refusi, allineamenti, formato di una o due slide): lo fa chi assembla.
- **Modifica di contenuto su una slide** (un numero, una decisione, una motivazione, una tabella, un grafico): la fa **l'autore della slide**, e la ripassa a chi assembla.
- **Modifica che tocca più parti** (un numero che cambia in più slide, una decisione da rivedere, una slide da aggiungere o togliere): si decide **insieme**, in una breve call, e ognuno corregge le proprie slide.
- Le segnalazioni del controllo finale si scrivono nella issue #15, ognuna con il numero della slide. L'autore la corregge entro mercoledì 2/12 sera e lo scrive nella issue.
- Cosa controllano:
  - stessi numeri in slide 1, 7, 10, 13, 14, 15 e 16, e coerenti con `DATI_DI_PARTENZA.md`;
  - totale effort = 82,9 PM, oppure differenza spiegata;
  - date e milestone uguali tra Gantt iniziale, Gantt di baseline e slide 16;
  - ogni decisione di `decisioni.md` (DEC-25…51) spiegata nel riquadro "Decision."/"Decisions." della sua slide e nel paragrafo del report;
  - nessun segnaposto `[[…]]` rimasto;
  - `python comune/controlli.py` senza errori;
  - regole del deck (sezione 2) e termini del `GLOSSARIO.md`.
- I commenti si scrivono nella issue del controllo finale.
