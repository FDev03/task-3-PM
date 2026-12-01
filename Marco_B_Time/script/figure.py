#!/usr/bin/env python3
"""Figure per le slide della parte B (PNG ad alta risoluzione in ../slide/img/).

gantt_iterazioni.png (slide 10): Gantt per iterazioni del piano iniziale (cpm.csv) con le milestone,
confrontato con la baseline livellata di Giorgio
(dati/da_giorgio/logical_cpm.csv). Asse in mesi dall'inizio (1 mese = 20 giorni lavorativi).
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.rcParams["font.family"] = "Carlito"
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "Marco_B_Time"
OUT = B / "slide" / "img"
VERDE, VERDE_MED, VERDE_CH, ARANCIO, GRIGIO = "#12372A", "#4E7D63", "#B9CFC3", "#C55A11", "#595959"
IT = [("1.1", "Inception (I1)"), ("2.1", "Elaboration 1 (E1)"), ("2.2", "Elaboration 2 (E2)"),
      ("3.1", "Construction 1 (C1)\naccess, members"), ("3.2", "Construction 2 (C2)\nteams, fees"),
      ("3.3", "Construction 3 (C3)\nfacilities, portal"), ("4.1", "Transition 1 (T1)"), ("4.2", "Transition 2 (T2)")]
MS = {"1.1.9": "LCO", "2.2.9": "LCA", "3.1.5": "Alpha 1", "3.2.5": "Alpha 2", "3.3.9": "IOC", "4.2.5": "PRR"}


def leggi(p):
    with p.open(encoding="utf-8") as fh:
        return {r["wbs_id"]: r for r in csv.DictReader(fh)}


def gantt():
    ini = leggi(B / "dati" / "cpm.csv")
    bas = leggi(B / "dati" / "da_giorgio" / "logical_cpm.csv")
    fig, ax = plt.subplots(figsize=(7.4, 3.6), dpi=300)
    m = lambda g: g / 20.0  # noqa: E731
    for k, (pref, nome) in enumerate(IT):
        y = len(IT) - 1 - k
        ids = [i for i in ini if i.startswith(pref + ".")]
        es = min(int(ini[i]["ES"]) for i in ids) - 1
        ef = max(int(ini[i]["EF"]) for i in ids)
        ax.barh(y + 0.17, m(ef - es), left=m(es), height=0.30, color=VERDE_CH, edgecolor="none")
        bes = min(int(bas[i]["ES"]) for i in ids) - 1
        bef = max(int(bas[i]["EF"]) for i in ids)
        ax.barh(y - 0.19, m(bef - bes), left=m(bes), height=0.22, color=VERDE, edgecolor="none")
    for i, nome in MS.items():
        x = m(int(ini[i]["EF"]))
        ax.plot(x, 8.05, marker="D", color=VERDE_CH, markersize=4.5, clip_on=False)
        ax.text(x, 8.35, nome, ha="center", va="bottom", fontsize=6.2, color=GRIGIO)
        xb = m(int(bas[i]["EF"]))
        ax.plot(xb, -0.75, marker="D", color=VERDE, markersize=4.5, clip_on=False)
    ax.set_yticks(range(len(IT)))
    ax.set_yticklabels([n for _, n in reversed(IT)], fontsize=7, linespacing=1.0)
    ax.set_ylim(-1.0, 8.0)
    ax.set_xlim(0, 18)
    ax.set_xticks(range(0, 19, 2))
    ax.tick_params(axis="x", labelsize=7)
    ax.set_xlabel("Months from the start (1 month = 20 working days)", fontsize=7, color=GRIGIO)
    ax.axvline(m(354), color=GRIGIO, lw=0.8, ls="--")
    ax.text(m(354) - 0.1, 3.5, "Task 2 nominal\n17.7 months", fontsize=6, color=GRIGIO, ha="right", va="center")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="x", color="#E3E8E5", lw=0.5)
    ax.set_axisbelow(True)
    ax.text(m(int(ini["4.2.5"]["EF"])) + 0.1, 0.17, "15.7", fontsize=6.5, color=VERDE_MED, va="center")
    ax.text(m(int(bas["4.2.5"]["EF"])) + 0.1, -0.19, "17.0", fontsize=6.5, color=VERDE, va="center", weight="bold")
    leg = [Patch(color=VERDE_CH, label="Initial schedule (no resource limits)"),
           Patch(color=VERDE, label="Baseline after leveling"),
           Line2D([], [], marker="D", color="w", markerfacecolor=VERDE_CH, markersize=5, label="Milestone, initial"),
           Line2D([], [], marker="D", color="w", markerfacecolor=VERDE, markersize=5, label="Milestone, baseline")]
    ax.legend(handles=leg, fontsize=6, loc="lower left", ncol=4, frameon=False, bbox_to_anchor=(0, -0.36))
    fig.tight_layout()
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / "gantt_iterazioni.png", dpi=300)
    print("Scritto", (OUT / "gantt_iterazioni.png").relative_to(ROOT))


if __name__ == "__main__":
    gantt()
