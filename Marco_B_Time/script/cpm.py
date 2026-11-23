#!/usr/bin/env python3
"""Percorso critico (CPM) con la convenzione delle slide del prof (lezione 08).

Convenzione (08, esempio "Initial Scheduling"):
  - il primo giorno e' 1;  EF = ES + durata - 1;  LS = LF - durata + 1
  - slack totale = LS - ES;  critico se slack totale = 0
  - slack libero = ritardo massimo senza spostare l'inizio (o la fine) di nessun successore
  - milestone: durata 0, quindi EF = ES - 1 (l'evento cade alla fine del giorno EF)

Vincoli con lag L (giorni lavorativi). Un task "finisce" a fine giornata e "inizia" a inizio giornata:
  FS: ES_b >= EF_a + 1 + L        SS: ES_b >= ES_a + L
  FF: EF_b >= EF_a + L            SF: EF_b >= ES_a - 1 + L

Uso:
  python cpm.py --esempio-prof    # verifica sull'esempio della lezione 08 (slack 9, 0, 7, 7, 0)
  python cpm.py --esempio-b       # frammento dell'Elaboration con lag, SS, FF e milestone (slide 9)
  python cpm.py                   # piano vero: legge wbs.csv, stime.csv, dipendenze.csv e scrive dati/cpm.csv
"""
import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATI = ROOT / "Marco_B_Time" / "dati"


def ordine_topologico(nodi, succ):
    entranti = {n: 0 for n in nodi}
    for a in nodi:
        for b, _, _ in succ[a]:
            entranti[b] += 1
    coda = [n for n in nodi if entranti[n] == 0]
    out = []
    while coda:
        n = coda.pop(0)
        out.append(n)
        for b, _, _ in succ[n]:
            entranti[b] -= 1
            if entranti[b] == 0:
                coda.append(b)
    if len(out) != len(nodi):
        raise SystemExit("La rete ha un ciclo: " + ", ".join(sorted(set(nodi) - set(out))))
    return out


def cpm(durate, vincoli):
    """durate: {id: giorni}; vincoli: lista (da, a, tipo, lag). Restituisce {id: dict}."""
    nodi = list(durate)
    succ, pred = defaultdict(list), defaultdict(list)
    for a, b, t, lag in vincoli:
        succ[a].append((b, t, lag))
        pred[b].append((a, t, lag))
    ordine = ordine_topologico(nodi, succ)

    ES, EF = {}, {}
    for n in ordine:  # passata in avanti
        d = durate[n]
        es = 1
        for a, t, lag in pred[n]:
            if t == "FS":
                es = max(es, EF[a] + 1 + lag)
            elif t == "SS":
                es = max(es, ES[a] + lag)
            elif t == "FF":
                es = max(es, EF[a] + lag - d + 1)
            elif t == "SF":
                es = max(es, ES[a] - 1 + lag - d + 1)
        ES[n], EF[n] = es, es + d - 1
    fine = max(EF.values())

    LS, LF = {}, {}
    for n in reversed(ordine):  # passata all'indietro
        d = durate[n]
        lf = fine
        for b, t, lag in succ[n]:
            if t == "FS":
                lf = min(lf, LS[b] - 1 - lag)
            elif t == "SS":
                lf = min(lf, LS[b] - lag + d - 1)
            elif t == "FF":
                lf = min(lf, LF[b] - lag)
            elif t == "SF":
                lf = min(lf, LF[b] + 1 - lag + d - 1)
        LF[n], LS[n] = lf, lf - d + 1

    ris = {}
    for n in nodi:
        d = durate[n]
        # slack libero: quanto puo' slittare n con i successori alle loro date early
        libero = fine - EF[n]
        for b, t, lag in succ[n]:
            if t == "FS":
                gap = ES[b] - (EF[n] + 1 + lag)
            elif t == "SS":
                gap = ES[b] - (ES[n] + lag)
            elif t == "FF":
                gap = EF[b] - (EF[n] + lag)
            else:  # SF
                gap = EF[b] - (ES[n] - 1 + lag)
            libero = min(libero, gap)
        totale = LS[n] - ES[n]
        ris[n] = dict(ES=ES[n], EF=EF[n], LS=LS[n], LF=LF[n], slack_totale=totale,
                      slack_libero=libero, critico="si" if totale == 0 else "no", durata=d)
    return ris, fine, ordine


def stampa(ris, ordine, nomi=None, fine=None):
    print(f"{'id':6s} {'nome':40s} {'dur':>4s} {'ES':>4s} {'EF':>4s} {'LS':>4s} {'LF':>4s} {'TS':>4s} {'FS':>4s}  critico")
    for n in ordine:
        r = ris[n]
        print(f"{n:6s} {(nomi or {}).get(n, ''):40s} {r['durata']:4g} {r['ES']:4g} {r['EF']:4g} {r['LS']:4g} "
              f"{r['LF']:4g} {r['slack_totale']:4g} {r['slack_libero']:4g}  {r['critico']}")
    if fine is not None:
        print(f"Fine del progetto: giorno {fine}")


def esempio_prof():
    """Esempio della lezione 08 (Verzuh): attesi ES/EF/LS/LF e slack 9, 0, 7, 7, 0."""
    durate = {"1": 2, "2": 4, "3": 4, "4": 1, "5": 12}
    vincoli = [("1", "3", "FS", 0), ("2", "3", "FS", 0), ("3", "4", "FS", 0), ("2", "5", "FS", 0)]
    nomi = {"1": "Analysis", "2": "GUI design", "3": "Module 1 development",
            "4": "Module 2 development", "5": "Module 3 development"}
    ris, fine, ordine = cpm(durate, vincoli)
    stampa(ris, ordine, nomi, fine)
    atteso = {"1": (1, 2, 10, 11, 9), "2": (1, 4, 1, 4, 0), "3": (5, 8, 12, 15, 7),
              "4": (9, 9, 16, 16, 7), "5": (5, 16, 5, 16, 0)}
    for n, (es, ef, ls, lf, s) in atteso.items():
        r = ris[n]
        assert (r["ES"], r["EF"], r["LS"], r["LF"], r["slack_totale"]) == (es, ef, ls, lf, s), (n, r)
    assert fine == 16
    print("OK: stessi valori delle slide del prof")


# Frammento illustrativo per la slide 9: WP e durate sono di esempio finche' non arriva wbs.csv
ESEMPIO_B = {
    "durate": {"E1": 10, "E2": 8, "M1": 0, "E3": 1, "E4": 1, "E5": 6, "E6": 15, "E7": 5, "E8": 10, "M2": 0},
    "nomi": {"E1": "Requirements baselining (SSRD)", "E2": "Front-end framework evaluation",
             "M1": "Milestone: framework chosen", "E3": "PVOL review", "E4": "Request booking API credentials",
             "E5": "Booking API spike", "E6": "Architecture description (SSAD)",
             "E7": "Payment provider spike (sandbox)", "E8": "Architecture prototype",
             "M2": "Milestone: end of E1"},
    "vincoli": [("E2", "M1", "FS", 0), ("M1", "E3", "FS", 0), ("E1", "E6", "SS", 5),
                ("M1", "E6", "FS", 0), ("E4", "E5", "FS", 10), ("E2", "E7", "FS", 0),
                ("E6", "E8", "SS", 5), ("E5", "E8", "FS", 0), ("E7", "E8", "FS", 0),
                ("E6", "E8", "FF", 3), ("E8", "M2", "FS", 0), ("E3", "M2", "FS", 0)],
}


def esempio_b():
    ris, fine, ordine = cpm(ESEMPIO_B["durate"], ESEMPIO_B["vincoli"])
    stampa(ris, ordine, ESEMPIO_B["nomi"], fine)
    crit = [n for n in ordine if ris[n]["critico"] == "si"]
    print("Percorso critico:", " -> ".join(crit))
    return ris, fine


def leggi_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as fh:
        return [{k.strip(): (v or "").strip() for k, v in r.items()} for r in csv.DictReader(fh)]


def piano_vero():
    wbs_path = ROOT / "Francesco_A_Scope" / "dati" / "wbs.csv"
    for p in (wbs_path, DATI / "stime.csv", DATI / "dipendenze.csv"):
        if not p.exists():
            sys.exit(f"Manca {p.relative_to(ROOT)}: il piano vero si calcola dopo la consegna della WBS")
    wbs = leggi_csv(wbs_path)
    stime = {r["wbs_id"]: float(r["durata_gg"]) for r in leggi_csv(DATI / "stime.csv")}
    durate = {}
    for r in wbs:
        if r["tipo"] == "milestone":
            durate[r["wbs_id"]] = 0
        elif r["tipo"] == "wp":
            durate[r["wbs_id"]] = round(stime[r["wbs_id"]])
    vincoli = [(r["da"], r["a"], r["tipo"], int(float(r["lag_gg"] or 0))) for r in leggi_csv(DATI / "dipendenze.csv")]
    ris, fine, ordine = cpm(durate, vincoli)
    with (DATI / "cpm.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["wbs_id", "ES", "EF", "LS", "LF", "slack_totale", "slack_libero", "critico"])
        for n in ordine:
            r = ris[n]
            w.writerow([n, r["ES"], r["EF"], r["LS"], r["LF"], r["slack_totale"], r["slack_libero"], r["critico"]])
    print(f"Scritto {(DATI / 'cpm.csv').relative_to(ROOT)}: {len(ris)} nodi, fine al giorno {fine}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--esempio-prof", action="store_true")
    ap.add_argument("--esempio-b", action="store_true")
    a = ap.parse_args()
    if a.esempio_prof:
        esempio_prof()
    elif a.esempio_b:
        esempio_b()
    else:
        piano_vero()
