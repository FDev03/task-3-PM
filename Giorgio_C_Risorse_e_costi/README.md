# Parte C – Risorse e costi (Giorgio)

**Responsabilità:** dire *chi* fa il lavoro e *quanto costa*. Risorse, assegnazione, carico, livellamento, Gantt di baseline, budget e curva dei costi.

È la parte con **più dipendenze**: per assegnare e livellare servono la WBS di Francesco (gio 26/11) e il piano iniziale di Marco (sab 28/11). Per questo il lavoro è diviso in tre fasi, sotto.

Lezione di riferimento: 08 Planning, slide 85–100. Poi la lezione 10 (baseline ed earned value) e il Task 2 (slide 5 per il costo, slide 16 per i costi non di personale). Tutto in `materiale_corso/` e `00_consegnati/`.

## Da dove partire

1. Leggi `comune/DATI_DI_PARTENZA.md`, `comune/REGOLE.md` e la parte su `risorse.csv`, `assegnazioni.csv` e `budget_mensile.csv` di `comune/INTERFACCE.md`.
2. **Prima del kickoff (lun 23/11):** prepara la proposta per K3 (ruoli del team, quantità, disponibilità).
3. **Entro mer 25/11:** pusha `dati/risorse.csv`, che serve a Francesco e a Marco, e chiudi la issue #2.
4. **Fino a sabato:** profilo per fase contro il team, ordine dei metodi di livellamento, assegnazioni provvisorie sui WP di Francesco (da gio 26/11).
5. **Sabato 28/11:** presenta i metodi di livellamento al walkthrough (issue #14, regole in `comune/REGOLE.md`, sezione 7), poi parte.
6. **Da sabato 28/11 a lunedì 30/11:** livellamento sul piano iniziale di Marco, baseline e budget. Pusha entro **lun 30/11** e chiudi la issue #5. Sono due giorni stretti: per questo conviene arrivarci con tutto il resto già pronto.
7. **Martedì 1/12:** revisione della parte B (issue #8). **Mercoledì 2/12 pomeriggio:** controllo finale del deck montato, con Marco (issue #15). **La sera:** correggi le tue slide se qualcuno ha segnalato problemi, e ripassale a Francesco.

## Slide

| # | Messaggio (titolo indicativo) | Contenuto | Concetti del prof da usare |
|---|---|---|---|
| 11 | Le risorse del progetto | Ruoli (K3), quantità, disponibilità in %, costo. Tre tipi: limitate (persone), illimitate (cloud), economiche (trasferte, formazione dei volontari). Criterio di allocazione. Profilo per fase del Task 2 (2,4 / 3,2 / 6,0 / 4,8 persone) contro il team disponibile | 08/86–91 (uso continuo, evitare ingressi e uscite, curva di apprendimento, tipi di risorse, criteri di allocazione) |
| 12 | Dove il piano iniziale sovraccarica il team | Istogramma del carico per ruolo nel tempo, dal piano iniziale. Picchi oltre la disponibilità evidenziati, e sotto-allocazioni | 08/90 (sovra e sotto-allocazione), 08/92–94 (passi dell'allocazione, istogramma) |
| 13 | Il livellamento | Metodi considerati e scelti, in ordine, con il perché. Prima e dopo: istogramma, data di fine, percorso critico | 08/95–98 (aggiungere risorse, ritardare nello slack, dividere i task, allocazione non uniforme), nota di 08/96 sui task a bassa priorità |
| 14 | Il Gantt di baseline | Gantt dopo il livellamento, con percorso critico, milestone e risorse. È il piano di riferimento per il controllo | 08/77, lezione 10 (baseline) |
| 15 | Budget e curva dei costi | Personale (ore × costo) più costi non di personale. Curva cumulata per mese: il valore finale è il BAC. Confronto con i 414,5 k€ del Task 2 | 08/99–100 (costo delle risorse interne, overhead, HW/SW, cost baseline), 08/94 (export dal tool al foglio di calcolo) |

## Decisioni da prendere e motivare

Da scrivere in `decisioni.md`. Ognuna va **nella slide e nel report**.

| Codice | Decisione | Cosa deve dire la motivazione |
|---|---|---|
| C1 | **Ruoli e costi** (K3) | Quali ruoli, quante persone, disponibilità. Un costo unico di 5.000 €/PM come nel Task 2, oppure costi diversi per ruolo con la media che torna a 5.000 €? Se il budget del personale non torna con il Task 2, va spiegato |
| C2 | **Tipi di risorse** | Cosa è limitato, cosa illimitato, cosa economico, con un esempio concreto del progetto per ciascuno (08/86–89) |
| C3 | **Criterio di allocazione** | Percentuale, tempo, oppure tempo e percentuale (08/91), e perché per questo progetto |
| C4 | **Continuità del team** | Niente ingressi e uscite a metà progetto, per la curva di apprendimento (08/86). Come si concilia con il profilo per fase del Task 2, che sale da 2,4 a 6,0 persone. Chi fa cosa nelle fasi con meno persone |
| C5 | **Metodo di livellamento** | **È la decisione più importante del Task 3.** Il margine sulla stagione è di 0,3 mesi, quindi ritardare i task sul percorso critico fa saltare la scadenza. Aggiungere persone si scarta (08/95, curva di apprendimento). Restano: ritardo solo dentro lo slack, divisione dei task, allocazione non uniforme. Ultima risorsa: rinviare un blocco opzionale, con approvazione del cliente (nota agile di 08/96). Va mostrato l'effetto di ogni metodo sulla data di fine |
| C6 | **Picco della Construction** | 6,0 persone medie con 5–6 sviluppatori, e il PM rientra negli 82,9 PM. Come si risolve e con quale effetto |
| C7 | **Costi non di personale nel budget** | Li raccoglie Marco (`costi_non_personale.csv`, entro sab 28/11). Giorgio controlla che ogni voce abbia fonte e data, le distribuisce nei mesi della curva dei costi e motiva quelle che decide di escludere |
| C8 | **Overhead** | È già nel fattore 1,7 del costo aziendale (Task 2, slide 5): non va contato due volte (08/99) |
| C9 | **Riserva per i rischi** | Fuori dal budget del Task 3: la calcola il Task 4. Il budget del Task 3 è la baseline senza riserva |

## Dipendenze: le tre fasi del lavoro

### Fase 1, da lun 23/11 a gio 26/11: senza WP
Non ci sono ancora WP a cui assegnare risorse. Intanto:
- [ ] Proposta K3 per il kickoff
- [ ] **`dati/risorse.csv` pushato entro mer 25/11** (issue #2): Francesco e Marco lo usano
- [ ] Istogramma del profilo per fase del Task 2 contro il team disponibile: il picco della Construction si vede già qui
- [ ] Ordine dei metodi di livellamento deciso in anticipo (C5)

### Fase 2, da gio 26/11 a sab 28/11: WP senza date
Si ricevono `wbs.csv` di Francesco e i ruoli per WP. Intanto:
- [ ] Assegnazioni provvisorie per ruolo su ogni WP
- [ ] Struttura del budget e del foglio della curva dei costi

### Fase 3, da sab 28/11 a lun 30/11: si livella
Si ricevono da Marco `stime.csv`, `dipendenze.csv`, `cpm.csv`, `piano_iniziale.*` e `costi_non_personale.csv`.
- [ ] Metodi di livellamento presentati al walkthrough (sab 28/11)
- [ ] Risorse nel piano iniziale, istogramma prima del livellamento (slide 12)
- [ ] Livellamento con i metodi scelti, prima e dopo (slide 13)
- [ ] `piano_baseline.*` salvato come baseline (slide 14)
- [ ] Curva cumulata e BAC (slide 15)
- [ ] **Push di `assegnazioni.csv`, `budget_mensile.csv` e `piano_baseline.*` entro lun 30/11**, `controlli.py` senza errori, issue #5 chiusa

**Attenzione:** se il livellamento sposta la data di fine o cambia il percorso critico, va detto subito. Cambiano la slide 16 di Marco e la slide 1 di Francesco.

| Mi serve | Da chi | Quando |
|---|---|---|
| K1 strumento, K2 data, K3 ruoli | Kickoff | lun 23/11 |
| `wbs.csv` | Francesco | **gio 26/11** |
| `stime.csv`, `dipendenze.csv`, `cpm.csv`, `piano_iniziale.*`, `costi_non_personale.csv` | Marco | **sab 28/11** |

## Controlli

- Ore assegnate = ore stimate (12.600,8), oppure differenza spiegata.
- Personale nel budget = ore × costo orario. Con 5.000 €/PM fa 414,5 k€.
- Nessuna risorsa oltre la disponibilità dopo il livellamento, oppure sovraccarico residuo dichiarato e motivato.
- La data di fine della baseline confrontata con il mese 18.

## Checklist

- [ ] Proposta K3 pronta per il kickoff
- [ ] `risorse.csv` pushato, issue #2 chiusa (mer 25/11)
- [ ] `assegnazioni.csv`, `budget_mensile.csv`, `piano_baseline.*` pushati, issue #5 chiusa (lun 30/11)
- [ ] Slide 11–15 in `slide/parte_C.pptx` (partendo da `comune/template_task3.pptx`)
- [ ] `report/slide_11.md` … `slide_15.md`
- [ ] `decisioni.md` con C1–C9
- [ ] Revisione della parte B fatta
- [ ] Controllo finale del deck montato, con Marco (mer 2/12)
