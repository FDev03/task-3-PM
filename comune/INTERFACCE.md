# Interfacce: i dati che ci passiamo

Le tre parti si uniscono senza rifare niente perché si scambiano file con colonne fisse. Ogni file ha un solo proprietario, che è l'unico a modificarlo.

**Unità comuni**
- Effort in **ore-persona**, che sono univoche. 1 PM = 152 ore.
- Durate in **giorni lavorativi**.
- Codici dei WP = `wbs_id` di Francesco, uguali in tutti i file.
- Numeri con il punto decimale nei CSV.

## Mappa delle dipendenze

| File | Proprietario | Pronto il | Lo usa | Per cosa |
|---|---|---|---|---|
| `comune/KICKOFF.md` | Tutti | lun 23/11 | Tutti | Strumento, data, ruoli, codici, iterazioni, reporting |
| `Giorgio_C_Risorse_e_costi/dati/risorse.csv` | Giorgio | **mer 25/11** | Francesco, Marco | Ruoli nei WP, persone nominali per le durate |
| `Francesco_A_Scope/dati/wbs.csv` | Francesco | **gio 26/11** | Marco, Giorgio | Elenco dei WP su cui si stima, si schedula e si assegna |
| `Marco_B_Time/dati/stime.csv` | Marco | **sab 28/11** | Giorgio, Francesco | Effort e durata di ogni WP |
| `Marco_B_Time/dati/dipendenze.csv` | Marco | **sab 28/11** | Giorgio, Francesco | Predecessori, per il livellamento e per le descrizioni dei task |
| `Marco_B_Time/dati/cpm.csv` | Marco | **sab 28/11** | Giorgio | Slack: dove si può spostare un task senza ritardare la fine |
| `Marco_B_Time/piano_iniziale.*` | Marco | **sab 28/11** | Giorgio | File dello strumento da cui Giorgio parte |
| `Marco_B_Time/dati/costi_non_personale.csv` | Marco | **sab 28/11** | Giorgio | Costi non di personale nel budget (hosting, licenze, commissioni, trasferte, formazione) |
| `Giorgio_C_Risorse_e_costi/dati/assegnazioni.csv` | Giorgio | **lun 30/11** | Francesco | Risorse per WP, per le descrizioni dei task |
| `Giorgio_C_Risorse_e_costi/dati/budget_mensile.csv` | Giorgio | **lun 30/11** | Francesco, Marco | Slide 1, slide 16 (BAC) |
| `Giorgio_C_Risorse_e_costi/piano_baseline.*` | Giorgio | **lun 30/11** | Marco, Francesco | Percorso critico dopo il livellamento, Gantt finale |

## Chi dipende da chi, e cosa fa nell'attesa

### Parte C (Giorgio): la più dipendente
- **Prima di gio 26/11** non ci sono WP a cui assegnare risorse. Intanto: `risorse.csv` (serve agli altri entro mer 25/11), istogramma dei profili per fase del Task 2 contro il team disponibile, metodo di livellamento scelto in anticipo.
- **Prima di sab 28/11** non ci sono date né slack. Intanto: assegnazioni provvisorie per ruolo sui WP di `wbs.csv`, struttura del budget e del foglio della curva dei costi.
- **Dopo il livellamento (lun 30/11)** i numeri tornano a Marco (slide 16) e a Francesco (slide 1, descrizioni dei task). Se il livellamento sposta la data di fine o il percorso critico, Giorgio lo scrive subito nel gruppo.

### Parte B (Marco)
- **Prima di gio 26/11** non c'è l'elenco dei WP. Intanto: calendario, iterazioni (K6), matrice top-down fase × attività × modulo (si può fare sui moduli A–F anche senza i WP), proposta delle milestone, costi non di personale con le fonti (non dipendono da nessun file).
- **Usa da Giorgio, da mer 25/11,** `risorse.csv`: le persone nominali per calcolare la durata dalla stima.
- **Dopo lun 30/11** controlla sul `piano_baseline` se il percorso critico è cambiato e aggiorna la slide 16.

### Parte A (Francesco)
- Dipende dal kickoff (K3, K4, K6, K7) e dai codici dei ruoli di `risorse.csv` (mer 25/11).
- **Slide 1 e descrizioni dei task** usano numeri di B (durate, predecessori, percorso critico) e di C (risorse, picco, budget). Fino a lun 30/11 tengono dei segnaposto evidenti, per esempio `[[B: lunghezza percorso critico]]`.

## Colonne dei file

### `wbs.csv` (Francesco)
| Colonna | Significato |
|---|---|
| `wbs_id` | Codice gerarchico, per esempio `3.2.1` |
| `nome` | Nome in inglese, come comparirà nel deck |
| `livello` | 1, 2, 3… |
| `tipo` | `summary`, `wp`, `milestone` |
| `fase` | `I`, `E`, `C`, `T`, oppure `PM` per la gestione trasversale |
| `modulo` | `A`–`F`, oppure `-` se trasversale |
| `opzionale` | `core`, `booking` (blocco prenotazioni) o `news` (blocco news e sponsor) |
| `deliverable` | Cosa produce il WP |
| `criterio_completamento` | Quando il WP è finito (per il monitoraggio) |
| `ruoli` | Codici di `risorse.csv`, separati da `+`, per esempio `DEV+TST` |
| `descrizione` | 1–3 frasi, la base delle descrizioni dei task |

### `risorse.csv` (Giorgio)
| Colonna | Significato |
|---|---|
| `id_ruolo` | Codice breve, per esempio `PM`, `ARC`, `DEV`, `TST` |
| `ruolo` | Nome in inglese |
| `tipo` | `limitata`, `illimitata` o `economica` (lezione 08, slide 86–89) |
| `quantita` | Persone equivalenti disponibili |
| `disponibilita_pct` | Per persona, 100 = tempo pieno |
| `costo_ora` | € all'ora. Con 5.000 €/PM e 152 h/PM fanno 32,9 €/h, salvo scelta motivata diversa |

### `stime.csv` (Marco)
| Colonna | Significato |
|---|---|
| `wbs_id` | Come in `wbs.csv` |
| `effort_ore` | Effort del WP in ore-persona |
| `fonte` | `top-down` o `bottom-up` (se rientra nel controllo a campione) |
| `persone_nominali` | Persone previste per il WP prima del livellamento |
| `durata_gg` | Giorni lavorativi = effort ÷ (persone × ore al giorno del calendario K2) |
| `iterazione` | Per esempio `C2`, se il WP appartiene a un'iterazione |

### `dipendenze.csv` (Marco)
| Colonna | Significato |
|---|---|
| `da` | `wbs_id` del predecessore |
| `a` | `wbs_id` del successore |
| `tipo` | `FS`, `SS`, `FF` o `SF` |
| `lag_gg` | Ritardo in giorni lavorativi (0 se non c'è) |
| `motivo` | Perché il vincolo è necessario |

### `cpm.csv` (Marco)
`wbs_id, ES, EF, LS, LF, slack_totale, slack_libero, critico` (ES/EF/LS/LF in giorni lavorativi dall'inizio, `critico` = sì/no).
Convenzione delle slide del prof: il primo giorno è 1, EF = ES + durata − 1 e LS = LF − durata + 1. Le milestone hanno durata 0.

### `costi_non_personale.csv` (Marco)
| Colonna | Significato |
|---|---|
| `voce` | Per esempio `Cloud hosting`, `IDE licences`, `Payment provider fees` |
| `tipo` | `illimitata` (si compra quanto serve, per esempio il cloud) o `economica` (solo un costo, per esempio trasferte) (lezione 08, slide 88–89) |
| `quantita` | Quantità nel periodo |
| `unita` | Unità della quantità, per esempio `mese`, `licenza`, `trasferta` |
| `costo_unitario_eur` | € per unità |
| `mese_inizio`, `mese_fine` | Mesi dall'inizio del progetto in cui il costo c'è (per la curva dei costi di Giorgio) |
| `totale_eur` | `quantita × costo_unitario_eur` |
| `fonte` | Link o riferimento del prezzo. **Obbligatoria** |
| `data_fonte` | Data in cui il prezzo è stato letto |
| `note` | Ipotesi fatte (per esempio volume di pagamenti per le commissioni) |

### `assegnazioni.csv` (Giorgio)
`wbs_id, id_ruolo, unita_pct, ore, inizio, fine, livellato` (`livellato` = metodo applicato al WP: nessuno, ritardo, divisione, non uniforme, ecc.).

### `budget_mensile.csv` (Giorgio)
`mese, personale_eur, altri_costi_eur, totale_eur, cumulato_eur`. L'ultimo `cumulato_eur` è il BAC.

## Controlli che tornano sempre

Li fa in automatico `python comune/controlli.py`, da lanciare prima di ogni push di dati. Con `--genera-descrizioni` lo script unisce `wbs.csv`, `stime.csv`, `dipendenze.csv` e `assegnazioni.csv` in `Francesco_A_Scope/dati/descrizioni_task.csv`, la tabella delle descrizioni dei task, con `[[B]]` e `[[C]]` dove i dati non sono ancora arrivati.


- Somma di `effort_ore` in `stime.csv` = 82,9 PM × 152 = 12.600,8 ore (± arrotondamento). Se il controllo bottom-up cambia il totale, va spiegato in slide 7.
- Somma delle `ore` in `assegnazioni.csv` = somma di `effort_ore`, salvo una differenza voluta e spiegata in slide 13.
- Personale nel budget = ore assegnate × costo orario.
