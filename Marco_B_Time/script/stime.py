#!/usr/bin/env python3
"""Parte B: stime dei WP (B1), persone nominali (B8), dipendenze (B5).

Scrive in ../dati/:
  stime.csv              effort, fonte, persone nominali, durata, iterazione (colonne di INTERFACCE.md)
  dipendenze.csv         da, a, tipo, lag, motivo
  controllo_bottomup.csv il campione bottom-up (B1) contro il top-down

Effort (B1, top-down). Ogni cella fase x attivita' x modulo della matrice top-down
(matrice_topdown.csv, da COCOMO II + Tabella 57 + quote di UFP) si divide tra i WP che la
coprono secondo dati/mappa_tabella57.csv di Francesco (parte della WBS): prima le ore fisse,
poi il resto in proporzione ai pesi. Il totale resta 12.601,1 h = 82,90 PM.

Durata (B8). durata = effort / (persone nominali x 7,6 h), arrotondata al giorno, minimo 1.
Persone nominali = somma delle disponibilita' dei ruoli che lavorano al WP (K3: PM 0,7;
ARC, DEV, TST 1 per persona). Regole in PERSONE qui sotto.
I WP di gestione e controllo di un'iterazione durano quanto l'iterazione (A5 di Francesco):
la loro durata si calcola dopo una prima passata del CPM, e le persone = effort / (durata x 7,6).

Uso: python Marco_B_Time/script/stime.py   (poi python Marco_B_Time/script/cpm.py)
"""
import csv
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cpm import cpm  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
DATI = ROOT / "Marco_B_Time" / "dati"
WBS = ROOT / "Francesco_A_Scope" / "dati" / "wbs.csv"
MAPPA = ROOT / "Francesco_A_Scope" / "dati" / "mappa_tabella57.csv"
ORE_GIORNO = 7.6
ORE_PM = 152.0

# --------------------------------------------------------------------------------------
# B8 - persone nominali. Disponibilita' per ruolo (K3): PM 0,7; ARC, DEV, TST 1.
# Regola:
#  - WP dettagliati (I1, E1): il minimo di persone che tiene il WP entro 10 giorni
#    lavorativi (K7), una per ruolo indicato in wbs.csv, due dello stesso ruolo se serve.
#  - Pacchetti della Construction: una coppia per modulo (ARC+DEV = 2) e una per
#    l'integrazione (TST+DEV = 2), cosi' in C1 il piano iniziale usa 2 ARC, 3 DEV e 1 TST,
#    cioe' il team di K3. Il modulo C (1.124 h, il piu' grande) ha un DEV in piu'.
#  - Transition: i 3 DEV su installazione e correzioni, coppie sul resto.
# --------------------------------------------------------------------------------------
PERSONE = {
    # Inception
    "1.1.1": 1.7, "1.1.2": 2, "1.1.3": 2, "1.1.4": 1, "1.1.5": 1.7, "1.1.6": 1, "1.1.7": 0.7, "1.1.8": 1.7,
    # E1
    "2.1.2": 2, "2.1.3": 2, "2.1.4": 2, "2.1.5": 2, "2.1.6": 2, "2.1.7": 2, "2.1.8": 2,
    "2.1.9": 2, "2.1.11": 1.7, "2.1.12": 1, "2.1.14": 1, "2.1.15": 1, "2.1.16": 2, "2.1.17": 2, "2.1.18": 2,
    # E2
    "2.2.2": 1, "2.2.3": 3, "2.2.4": 2, "2.2.5": 2, "2.2.6": 1.7, "2.2.7": 2, "2.2.8": 1.7,
    # C1, C2, C3
    "3.1.2": 2, "3.1.3": 2, "3.1.4": 2,
    "3.2.2": 3, "3.2.3": 2, "3.2.4": 2,
    "3.3.2": 2, "3.3.3": 1, "3.3.4": 2, "3.3.5": 2, "3.3.6": 2, "3.3.7": 2, "3.3.8": 0.7,
    # T1, T2
    "4.1.2": 3, "4.1.3": 2, "4.2.1": 3, "4.2.2": 2, "4.2.3": 1,
}
# WP di gestione e controllo dell'iterazione: durano quanto l'iterazione (inizio, ultimo WP)
GESTIONE = {"2.1.1": ("1.1.9", "2.1.18"), "2.2.1": ("2.1.18", "2.2.8"),
            "3.1.1": ("2.2.9", "3.1.4"), "3.2.1": ("3.1.5", "3.2.4"),
            "3.3.1": ("3.2.5", "3.3.6"), "4.1.1": ("3.3.9", "4.1.3"), "4.2.4": ("4.1.3", "4.2.3")}

# --------------------------------------------------------------------------------------
# B5 - dipendenze: solo i vincoli necessari, senza pensare alle risorse (lezione 08).
# (da, a, tipo, lag_gg, motivo)
# --------------------------------------------------------------------------------------
DIP = [
    # ---- Inception
    ("1.1.1", "1.1.2", "SS", 3, "Requirements are written once the operational concept has a first draft of goals and users"),
    ("1.1.2", "1.1.3", "SS", 4, "The top-level architecture needs a first set of requirements"),
    ("1.1.2", "1.1.4", "SS", 4, "The prototype shows the screens of the first requirements"),
    ("1.1.2", "1.1.5", "FS", 0, "The estimate needs the functional size (490 UFP)"),
    ("1.1.3", "1.1.5", "FS", 0, "The estimate needs the platform and provider choices for the cost drivers"),
    ("1.1.3", "1.1.6", "FS", 0, "Environment and configuration management depend on the chosen platform"),
    ("1.1.5", "1.1.7", "FS", 0, "The life cycle plan is built on the estimate"),
    ("1.1.7", "1.1.8", "FS", 0, "The LCO package contains the life cycle plan"),
    ("1.1.4", "1.1.8", "FS", 0, "The prototype is shown at the LCO review"),
    ("1.1.6", "1.1.8", "FS", 0, "The LCO package contains the environment scope"),
    ("1.1.1", "1.1.8", "FS", 0, "The LCO package contains the operational concept"),
    ("1.1.8", "1.1.9", "FS", 0, "LCO is reached when the package is reviewed"),
    # ---- E1
    ("1.1.9", "2.1.2", "FS", 0, "Elaboration starts after the client accepts the objectives (LCO)"),
    ("1.1.9", "2.1.3", "FS", 0, "Elaboration starts after LCO"),
    ("1.1.9", "2.1.4", "FS", 0, "Elaboration starts after LCO"),
    ("1.1.9", "2.1.5", "FS", 0, "Elaboration starts after LCO"),
    ("1.1.9", "2.1.6", "FS", 0, "Elaboration starts after LCO"),
    ("1.1.9", "2.1.7", "FS", 0, "Elaboration starts after LCO"),
    ("1.1.9", "2.1.8", "FS", 0, "Elaboration starts after LCO"),
    ("1.1.9", "2.1.9", "FS", 0, "Elaboration starts after LCO"),
    ("1.1.9", "2.1.12", "FS", 0, "Elaboration starts after LCO; the request goes out on the first day (ASAP, B7)"),
    ("2.1.9", "2.1.10", "FS", 0, "The framework is chosen when the evaluation ends"),
    ("2.1.10", "2.1.11", "FS", 0, "The PVOL review needs the chosen framework (promise of Task 2)"),
    ("2.1.12", "2.1.13", "FS", 10, "Third-party lead time: about 10 working days for the provider to issue test credentials (assumption to verify)"),
    ("2.1.13", "2.1.14", "FS", 0, "The spike needs the test credentials"),
    ("2.1.2", "2.1.14", "FS", 0, "The spike runs in the installed development environment"),
    ("2.1.2", "2.1.15", "FS", 0, "The spike runs in the installed development environment (sandbox needs no wait)"),
    ("2.1.3", "2.1.16", "FS", 0, "The data model covers the logical files of all six baselines"),
    ("2.1.4", "2.1.16", "FS", 0, "The data model covers the logical files of all six baselines"),
    ("2.1.5", "2.1.16", "FS", 0, "The data model covers the logical files of all six baselines"),
    ("2.1.6", "2.1.16", "FS", 0, "The data model covers the logical files of all six baselines"),
    ("2.1.7", "2.1.16", "FS", 0, "The data model covers the logical files of all six baselines"),
    ("2.1.8", "2.1.16", "FS", 0, "The data model covers the logical files of all six baselines"),
    ("2.1.10", "2.1.17", "FS", 0, "The candidate architecture is described on the chosen front-end framework"),
    ("2.1.16", "2.1.17", "SS", 4, "The architecture starts when the main entities of the data model are stable"),
    ("2.1.14", "2.1.17", "FF", 2, "The architecture can only be closed after the booking spike, with 2 days to include its results"),
    ("2.1.15", "2.1.17", "FF", 2, "The architecture can only be closed after the payment spike, with 2 days to include its results"),
    ("2.1.16", "2.1.18", "FS", 0, "The inspection checks the finished data model"),
    ("2.1.17", "2.1.18", "FS", 0, "The inspection checks the finished candidate architecture"),
    # ---- E2
    ("2.1.18", "2.2.2", "FS", 0, "E2 starts after the inspection that closes E1"),
    ("2.1.18", "2.2.3", "FS", 0, "The baseline is built on the inspected candidate architecture"),
    ("2.2.3", "2.2.4", "SS", 5, "Critical components are built once the baseline has its first layers"),
    ("2.2.2", "2.2.5", "FS", 0, "The assessment runs in the test environment"),
    ("2.2.3", "2.2.5", "FS", 0, "The assessment checks the finished baseline"),
    ("2.2.4", "2.2.5", "FS", 0, "The assessment checks the critical components"),
    ("2.1.11", "2.2.6", "FS", 0, "The re-estimate uses the PVOL rating from the review"),
    ("2.2.5", "2.2.6", "FS", 0, "The Post-Architecture re-estimate needs the assessed architecture"),
    ("2.2.3", "2.2.7", "FS", 0, "The deployment plan follows the architecture baseline"),
    ("2.2.6", "2.2.8", "FS", 0, "The detailed Construction plan uses the re-estimate"),
    ("2.2.7", "2.2.8", "FS", 0, "The LCA package contains the deployment plan"),
    ("2.2.8", "2.2.9", "FS", 0, "LCA is reached when the package is reviewed"),
    # ---- C1
    ("2.2.9", "3.1.2", "FS", 0, "Construction starts after LCA (architecture and framework fixed)"),
    ("2.2.9", "3.1.3", "FS", 0, "Construction starts after LCA"),
    ("3.1.2", "3.1.4", "SS", 5, "Integration and testing start on the first increments of module A"),
    ("3.1.2", "3.1.4", "FF", 5, "Integration ends 5 days after module A, to test its last increment"),
    ("3.1.3", "3.1.4", "FF", 5, "Integration ends 5 days after module B, to test its last increment"),
    ("3.1.4", "3.1.5", "FS", 0, "Alpha 1 is released when integration and assessment end"),
    # ---- C2
    ("3.1.5", "3.2.2", "FS", 0, "Module C reads members and roles released in Alpha 1"),
    ("3.1.5", "3.2.3", "FS", 0, "Module E charges fees to the members released in Alpha 1"),
    ("3.2.2", "3.2.4", "SS", 5, "Integration and testing start on the first increments of module C"),
    ("3.2.2", "3.2.4", "FF", 5, "Integration ends 5 days after module C"),
    ("3.2.3", "3.2.4", "FF", 5, "Integration ends 5 days after module E"),
    ("3.2.4", "3.2.5", "FS", 0, "Alpha 2 is released when integration and assessment end"),
    # ---- C3
    ("3.2.5", "3.3.2", "FS", 0, "Facilities are assigned to the teams released in Alpha 2"),
    ("3.2.5", "3.3.4", "FS", 0, "The public portal shows teams and activities released in Alpha 2"),
    ("3.3.2", "3.3.3", "SS", 10, "Booking integration needs the facility model of module D"),
    ("3.3.4", "3.3.5", "SS", 5, "News and sponsors are pages of the public portal"),
    ("3.3.2", "3.3.6", "SS", 5, "Integration and testing start on the first increments of module D"),
    ("3.3.2", "3.3.6", "FF", 5, "Integration ends 5 days after module D"),
    ("3.3.3", "3.3.6", "FF", 5, "Integration ends 5 days after the booking integration"),
    ("3.3.4", "3.3.6", "FF", 5, "Integration ends 5 days after module F"),
    ("3.3.5", "3.3.6", "FF", 5, "Integration ends 5 days after news and sponsors"),
    ("3.3.6", "3.3.7", "SS", 25, "Installation scripts, migration scripts and training material need a nearly stable beta"),
    ("3.3.6", "3.3.8", "FF", 0, "The IOC package reports the result of the beta assessment"),
    ("3.3.6", "3.3.9", "FS", 0, "IOC requires the beta release"),
    ("3.3.7", "3.3.9", "FS", 0, "IOC requires the Transition to be prepared"),
    ("3.3.8", "3.3.9", "FS", 0, "IOC is reached when the package is reviewed"),
    # ---- T1
    ("3.3.9", "4.1.2", "FS", 0, "Installation in production starts after IOC"),
    ("4.1.2", "4.1.3", "SS", 5, "The pilot starts once the system is installed, while the data migration goes on"),
    ("4.1.2", "4.1.3", "FF", 3, "The pilot ends at least 3 days after the migration, to work on the migrated data"),
    # ---- T2
    ("4.1.3", "4.2.1", "FS", 0, "Corrections come from the pilot"),
    ("4.2.1", "4.2.2", "SS", 3, "Training starts on the first corrected version"),
    ("4.1.3", "4.2.3", "FS", 0, "The release assessment starts after the pilot"),
    ("4.2.1", "4.2.3", "FF", 2, "The release assessment ends 2 days after the last correction"),
    ("4.2.1", "4.2.5", "FS", 0, "PRR requires the corrected product"),
    ("4.2.2", "4.2.5", "FS", 0, "PRR requires the users to be trained"),
    ("4.2.3", "4.2.5", "FS", 0, "PRR requires the release assessment"),
    ("4.2.4", "4.2.5", "FS", 0, "PRR is reached when the package is reviewed"),
]


# Gestione: inizio con FS dal nodo di inizio, fine con FF sull'ultimo WP dell'iterazione
def dip_gestione():
    out = []
    for g, (inizio, fine) in GESTIONE.items():
        out.append((inizio, g, "FS", 0, "Management of the iteration starts with the iteration"))
        out.append((fine, g, "FF", 0, "Management of the iteration ends with its last work package (level of effort)"))
    out += [("2.1.1", "2.2.2", "FS", 0, "E2 starts when E1 is closed"),
            ("2.1.1", "2.2.3", "FS", 0, "E2 starts when E1 is closed"),
            ("4.1.1", "4.2.3", "FS", 0, "T2 starts when T1 is closed"),
            ("2.2.1", "2.2.9", "FS", 0, "LCA closes the management of E2"),
            ("3.1.1", "3.1.5", "FS", 0, "Alpha 1 closes the management of C1"),
            ("3.2.1", "3.2.5", "FS", 0, "Alpha 2 closes the management of C2"),
            ("3.3.1", "3.3.9", "FS", 0, "IOC closes the management of C3"),
            ("4.1.1", "4.2.1", "FS", 0, "T2 starts when T1 is closed")]
    return out


# --------------------------------------------------------------------------------------
# B1 - controllo bottom-up a campione: le sei baseline dei requisiti di E1, i due spike
# e la valutazione del framework. Stima "per esperti" fatta dal team, ipotesi esplicite:
#   baseline del modulo m = n_m x (2 h ARC flussi e casi alternativi + 1 h TST criteri di
#   accettazione + 1 h revisione ARC+TST) + 10 h (workshop di 4 h con 2 persone e 2 h di
#   approvazione). Il Task 1 ha gia' campi e file di ogni processo, quindi qui si scrivono
#   solo flussi e criteri.
#   spike = 5 giorni di 1 DEV (38 h): account o credenziali, chiamata, webhook, nota.
#   valutazione del framework = 3 candidati x 2 persone x 2 giorni di prototipo (91,2 h)
#   + 2 persone x 1 giorno di confronto e decisione (15,2 h).
# --------------------------------------------------------------------------------------
PROCESSI = {"A": 17, "B": 17, "C": 22, "D": 18, "E": 11, "F": 14}   # Task 1, foglio Transactions
BASELINE = {"2.1.3": "A", "2.1.4": "B", "2.1.5": "C", "2.1.6": "D", "2.1.7": "E", "2.1.8": "F"}


def bottom_up():
    bu = {w: PROCESSI[m] * (2 + 1 + 1) + 10 for w, m in BASELINE.items()}
    bu["2.1.14"] = 5 * ORE_GIORNO
    bu["2.1.15"] = 5 * ORE_GIORNO
    bu["2.1.9"] = 3 * 2 * 2 * ORE_GIORNO + 2 * ORE_GIORNO
    return bu


def leggi(path):
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def effort_topdown():
    td = {(r["fase"], r["attivita"], r["modulo"]): float(r["effort_pm"]) * ORE_PM
          for r in leggi(DATI / "matrice_topdown.csv")}

    def esp(m):
        return ["-"] if m == "-" else (list("ABCDEF") if m == "*" else list(m))
    claims = defaultdict(list)
    for r in leggi(MAPPA):
        mods = esp(r["moduli"])
        tot = sum(td.get((r["fase"], r["attivita"], x), 0) for x in mods)
        for x in mods:
            c = (r["fase"], r["attivita"], x)
            if c not in td:
                sys.exit(f"cella {c} di {r['wbs_id']} non esiste nella matrice top-down")
            claims[c].append((r["wbs_id"], float(r["peso"]), float(r["ore_fisse"]) * td[c] / tot if tot else 0))
    scoperte = [c for c in td if td[c] > 0 and c not in claims]
    if scoperte:
        sys.exit(f"celle senza WP: {scoperte}")
    eff = defaultdict(float)
    for c, lst in claims.items():
        fisse = sum(q for _, _, q in lst)
        pesi = sum(p for _, p, _ in lst)
        for i, p, q in lst:
            eff[i] += q + (td[c] - fisse) * p / pesi if pesi else q
    return eff


def durata(ore, persone):
    return max(1, int(math.floor(ore / (persone * ORE_GIORNO) + 0.5)))


def main():
    wbs = leggi(WBS)
    wp = [r["wbs_id"] for r in wbs if r["tipo"] == "wp"]
    ms = [r["wbs_id"] for r in wbs if r["tipo"] == "milestone"]
    iterazione = {}
    nomi_it = {"1.1": "I1", "2.1": "E1", "2.2": "E2", "3.1": "C1", "3.2": "C2", "3.3": "C3", "4.1": "T1", "4.2": "T2"}
    for r in wbs:
        iterazione[r["wbs_id"]] = nomi_it.get(".".join(r["wbs_id"].split(".")[:2]), "")
    eff = effort_topdown()
    mancano = [w for w in wp if w not in PERSONE and w not in GESTIONE]
    if mancano:
        sys.exit(f"WP senza persone nominali: {mancano}")
    dip = DIP + dip_gestione()
    nodi = set(wp) | set(ms)
    for a, b, *_ in dip:
        if a not in nodi or b not in nodi:
            sys.exit(f"vincolo {a} -> {b}: codice non in wbs.csv")

    dur = {m: 0 for m in ms}
    pers = {}
    for w in wp:
        if w in PERSONE:
            pers[w] = PERSONE[w]
            dur[w] = durata(eff[w], PERSONE[w])
    # prima passata: gestione con durata 1, per misurare le iterazioni
    for g in GESTIONE:
        dur[g] = 1
    for _ in range(3):
        ris, fine, _ = cpm(dur, [d[:4] for d in dip])
        for g, (inizio, ultimo) in GESTIONE.items():
            es = ris[inizio]["EF"] + 1
            dur[g] = max(1, ris[ultimo]["EF"] - es + 1)
    for g in GESTIONE:
        pers[g] = eff[g] / (dur[g] * ORE_GIORNO)

    bu = bottom_up()
    with (DATI / "stime.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["wbs_id", "effort_ore", "fonte", "persone_nominali", "durata_gg", "iterazione"])
        for i in wp:
            w.writerow([i, f"{eff[i]:.1f}", "bottom-up" if i in bu else "top-down",
                        f"{pers[i]:.2f}", dur[i], iterazione[i]])
    with (DATI / "dipendenze.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["da", "a", "tipo", "lag_gg", "motivo"])
        for a, b, t, lag, m in dip:
            w.writerow([a, b, t, lag, m])
    with (DATI / "controllo_bottomup.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["wbs_id", "top_down_ore", "bottom_up_ore", "scarto_pct"])
        for i in bu:
            w.writerow([i, f"{eff[i]:.1f}", f"{bu[i]:.1f}", f"{(bu[i] / eff[i] - 1) * 100:+.1f}"])
        td_s, bu_s = sum(eff[i] for i in bu), sum(bu.values())
        w.writerow(["totale", f"{td_s:.1f}", f"{bu_s:.1f}", f"{(bu_s / td_s - 1) * 100:+.1f}"])

    tot = sum(eff[i] for i in wp)
    print(f"Effort: {tot:.1f} h = {tot / ORE_PM:.2f} PM su {len(wp)} WP")
    print(f"Bottom-up a campione: {bu_s:.1f} h contro {td_s:.1f} h top-down ({(bu_s / td_s - 1):+.1%})")
    print(f"Vincoli: {len(dip)}")


if __name__ == "__main__":
    main()
