#!/usr/bin/env python3
"""Calendario del piano (proposta K2 / decisione B2).

Regola: un PM = 152 ore per persona, ferie e festivi gia' esclusi (Task 2).
Quindi in un anno il calendario deve dare 12 x 152 = 1.824 ore per persona.
Si confrontano tre equivalenze e si calcolano le date di fine fase.
"""
import datetime as dt
from collections import Counter

ORE_PM = 152.0

def pasquetta(anno):
    # algoritmo di Gauss/Meeus per la Pasqua gregoriana
    a, b, c = anno % 19, anno // 100, anno % 100
    d, e = b // 4, b % 4
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = c // 4, c % 4
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    mese = (h + l - 7 * m + 114) // 31
    giorno = ((h + l - 7 * m + 114) % 31) + 1
    return dt.date(anno, mese, giorno) + dt.timedelta(days=1)

def festivi(anno):
    fissi = [(1, 1), (1, 6), (4, 25), (5, 1), (6, 2), (8, 15), (11, 1), (12, 8), (12, 25), (12, 26)]
    return {dt.date(anno, m, g) for m, g in fissi} | {pasquetta(anno)}

def chiusure(anno):
    """Chiusure collettive proposte: due settimane con Ferragosto e la settimana di Natale (24-31/12)."""
    giorni = set()
    # due settimane di agosto: lunedi' della settimana di Ferragosto - 1 settimana ... venerdi'
    f = dt.date(anno, 8, 15)
    lun = f - dt.timedelta(days=f.weekday())
    if f.weekday() >= 5:            # Ferragosto nel weekend: settimana successiva
        lun += dt.timedelta(days=7)
    inizio = lun - dt.timedelta(days=7)
    for k in range(14):
        giorni.add(inizio + dt.timedelta(days=k))
    for g in range(24, 32):
        giorni.add(dt.date(anno, 12, g))
    return giorni

def lavorativo(d, con_chiusure=True):
    if d.weekday() >= 5 or d in festivi(d.year):
        return False
    return not (con_chiusure and d in chiusure(d.year))

def giorni_anno(anno, con_chiusure=True):
    d, n = dt.date(anno, 1, 1), 0
    while d.year == anno:
        n += lavorativo(d, con_chiusure)
        d += dt.timedelta(days=1)
    return n

def aggiungi_giorni_lavorativi(inizio, n, con_chiusure=True):
    """Data dell'n-esimo giorno lavorativo a partire da inizio (inizio = giorno 1 se lavorativo)."""
    d, contati = inizio, 0
    while True:
        if lavorativo(d, con_chiusure):
            contati += 1
            if contati >= n:
                return d
        d += dt.timedelta(days=1)

TDEV = 14.1563513029381          # mesi di Elaboration + Construction (Task 2, precisione piena)
ORE_GIORNO = 7.6                  # 20 giorni x 7,6 h = 152 h = 1 PM
FASI = [("Inception", "LCO", 0.125), ("Elaboration", "LCA", 0.375),
        ("Construction", "IOC", 0.625), ("Transition", "PRR", 0.125)]


def date_fasi(inizio):
    """Fine di ogni fase in giorni lavorativi e in data, con 20 giorni lavorativi per mese COCOMO."""
    import math
    cum, out = 0.0, []
    for nome, ms, quota in FASI:
        gg = TDEV * quota * 152 / ORE_GIORNO
        cum += gg
        out.append((nome, ms, gg, cum, aggiungi_giorni_lavorativi(inizio, math.ceil(cum - 1e-9))))
    return out


def scrivi_csv(inizio, path):
    """Giorni lavorativi per mese dall'inizio (serve alla curva dei costi e al Gantt in mesi)."""
    import csv
    righe, d, mese = [], inizio, 1
    fine = date_fasi(inizio)[-1][4]
    while d <= fine:
        succ = (d.replace(day=1) + dt.timedelta(days=32)).replace(day=1)
        succ = succ.replace(day=min(inizio.day, 28)) if inizio.day > 1 else succ
        n = sum(lavorativo(d + dt.timedelta(days=k)) for k in range((succ - d).days))
        righe.append((mese, d.isoformat(), (succ - dt.timedelta(days=1)).isoformat(), n, round(n * ORE_GIORNO, 1)))
        d, mese = succ, mese + 1
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["mese", "dal", "al", "giorni_lavorativi", "ore_per_persona"])
        w.writerows(righe)
    return righe


if __name__ == "__main__":
    import argparse
    from pathlib import Path
    ap = argparse.ArgumentParser()
    ap.add_argument("--inizio", default="2027-02-01", help="data di inizio del progetto (K2)")
    ap.add_argument("--scrivi", action="store_true", help="scrive ../dati/calendario.csv")
    args = ap.parse_args()
    for anno in (2027, 2028):
        g = giorni_anno(anno)
        print(f"{anno}: lun-ven senza festivi {giorni_anno(anno, False)}, con chiusure {g}, "
              f"ore per persona {g * ORE_GIORNO:.0f} (servono 12 x 152 = 1.824, scarto {g * ORE_GIORNO / 1824 - 1:+.1%})")
    for inizio in sorted({dt.date(2027, 3, 1), dt.date.fromisoformat(args.inizio)}):
        print(f"\nInizio {inizio} ({inizio.strftime('%a')}):")
        for nome, ms, gg, cum, data in date_fasi(inizio):
            print(f"  {nome:13s} {gg:7.2f} gg  cumulati {cum:7.2f}  {ms} il {data}")
        fine = date_fasi(inizio)[-1][4]
        marg = sum(lavorativo(fine + dt.timedelta(days=k)) for k in range(1, (dt.date(2028, 9, 1) - fine).days))
        print(f"  giorni lavorativi tra il PRR e l'inizio della stagione (1/9/2028): {marg}")
    if args.scrivi:
        p = Path(__file__).resolve().parent.parent / "dati" / "calendario.csv"
        righe = scrivi_csv(dt.date.fromisoformat(args.inizio), p)
        print(f"\nScritto {p.name}: {len(righe)} mesi, {sum(r[3] for r in righe)} giorni lavorativi")
