#!/usr/bin/env python3
"""Matrice top-down fase x attivita' x modulo (decisione B1, slide 7).

Effort del Task 2 a precisione piena (foglio Fasi_Moduli dell'Excel interno):
  PM_EC = 70.2561096340764 PM per Elaboration + Construction (COCOMO II Early Design)
  fasi  = 6 / 24 / 76 / 12 % di PM_EC (manuale COCOMO II.2000, Tabella 57, riga "COCOMO II Effort")
Attivita' dentro ogni fase: Tabella 57, righe 6-12.
Moduli: quota di UFP (Task 1). Solo le attivita' legate al prodotto (Requirements, Design,
Implementation, Assessment) si dividono per modulo; Management, Environment/CM e Deployment
sono trasversali (modulo "-"), come i WP di gestione della WBS (fase PM).

Uscite in ../dati/:
  matrice_topdown.csv      una riga per fase x attivita' x modulo, in ore e PM
  matrice_fase_attivita.csv  la tabella fase x attivita' (ore)
  matrice_modulo_fase.csv    la matrice componente x fase della lezione 06 (ore, totale, costo)
"""
import csv
from pathlib import Path

ORE_PM = 152.0
COSTO_PM = 5000.0
PM_EC = 70.2561096340764
FASI = {"I": ("Inception", 0.06), "E": ("Elaboration", 0.24),
        "C": ("Construction", 0.76), "T": ("Transition", 0.12)}
ATTIVITA = {  # % dell'effort di fase, Tabella 57
    "Management":       {"I": 14, "E": 12, "C": 10, "T": 14},
    "Environment/CM":   {"I": 10, "E": 8,  "C": 5,  "T": 5},
    "Requirements":     {"I": 38, "E": 18, "C": 8,  "T": 4},
    "Design":           {"I": 19, "E": 36, "C": 16, "T": 4},
    "Implementation":   {"I": 8,  "E": 13, "C": 34, "T": 19},
    "Assessment":       {"I": 8,  "E": 10, "C": 24, "T": 24},
    "Deployment":       {"I": 3,  "E": 3,  "C": 3,  "T": 30},
}
TRASVERSALI = {"Management", "Environment/CM", "Deployment"}
MODULI = {"A": 74, "B": 86, "C": 117, "D": 89, "E": 59, "F": 65}
UFP = sum(MODULI.values())

OUT = Path(__file__).resolve().parent.parent / "dati"


def calcola():
    righe = []
    for f, (nome_f, quota_f) in FASI.items():
        pm_fase = PM_EC * quota_f
        for att, perc in ATTIVITA.items():
            pm_att = pm_fase * perc[f] / 100
            if att in TRASVERSALI:
                righe.append((f, nome_f, att, "-", pm_att))
            else:
                for m, u in MODULI.items():
                    righe.append((f, nome_f, att, m, pm_att * u / UFP))
    return righe


def main():
    for f in FASI:  # controllo: le percentuali di ogni fase sommano a 100
        assert sum(p[f] for p in ATTIVITA.values()) == 100, f
    righe = calcola()
    OUT.mkdir(exist_ok=True)
    tot_pm = sum(r[4] for r in righe)

    with (OUT / "matrice_topdown.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["fase", "nome_fase", "attivita", "modulo", "effort_pm", "effort_ore"])
        for f, nf, a, m, pm in righe:
            w.writerow([f, nf, a, m, f"{pm:.4f}", f"{pm * ORE_PM:.2f}"])

    with (OUT / "matrice_fase_attivita.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["attivita"] + [FASI[f][0] for f in FASI] + ["totale_ore", "totale_pm"])
        for a in ATTIVITA:
            ore = [sum(r[4] for r in righe if r[0] == f and r[2] == a) * ORE_PM for f in FASI]
            w.writerow([a] + [f"{x:.1f}" for x in ore] + [f"{sum(ore):.1f}", f"{sum(ore) / ORE_PM:.2f}"])
        ore = [sum(r[4] for r in righe if r[0] == f) * ORE_PM for f in FASI]
        w.writerow(["Totale"] + [f"{x:.1f}" for x in ore] + [f"{sum(ore):.1f}", f"{sum(ore) / ORE_PM:.2f}"])

    with (OUT / "matrice_modulo_fase.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["modulo"] + [FASI[f][0] for f in FASI] + ["totale_ore", "totale_pm", "costo_eur"])
        for m in list(MODULI) + ["-"]:
            ore = [sum(r[4] for r in righe if r[0] == f and r[3] == m) * ORE_PM for f in FASI]
            w.writerow([m] + [f"{x:.1f}" for x in ore] + [f"{sum(ore):.1f}", f"{sum(ore) / ORE_PM:.2f}",
                                                          f"{sum(ore) / ORE_PM * COSTO_PM:.0f}"])
        ore = [sum(r[4] for r in righe if r[0] == f) * ORE_PM for f in FASI]
        w.writerow(["Totale"] + [f"{x:.1f}" for x in ore] + [f"{sum(ore):.1f}", f"{sum(ore) / ORE_PM:.2f}",
                                                             f"{sum(ore) / ORE_PM * COSTO_PM:.0f}"])

    print(f"Totale: {tot_pm:.4f} PM = {tot_pm * ORE_PM:,.1f} ore = {tot_pm * COSTO_PM:,.0f} EUR")
    for f, (nf, _) in FASI.items():
        print(f"  {nf:13s} {sum(r[4] for r in righe if r[0] == f):7.3f} PM")
    for m in list(MODULI) + ["-"]:
        print(f"  modulo {m}: {sum(r[4] for r in righe if r[3] == m):7.3f} PM")


if __name__ == "__main__":
    main()
