#!/usr/bin/env python3
"""Parte A: numeri per la decisione K7 (periodo di reporting) e per la slide 5.

Uso, dalla cartella principale della repo (dopo script/wbs.py):
    python Francesco_A_Scope/script/k7_reporting.py

Confronta tre periodi di reporting (1, 2, 4 settimane) su:
- quante ore di status meeting costano, rispetto all'effort di Management (Tabella 57);
- quanto puo' durare al massimo un WP (regola del reporting period);
- quanti WP servirebbero nell'orizzonte dettagliato (Inception ed E1) per rispettarla.
Solo libreria standard.
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ORE_GIORNO = 7.6            # K2
GG_PIANO = 353.9            # 17.7 mesi x 20 giorni lavorativi (Marco, B2)
PERSONE_MEDIE = 82.9 / 17.7  # Task 2: 4.7 persone medie
DURATA_MEETING_H = 1.0      # ipotesi: un'ora a riunione
ORE_TOT = 82.9 * 152

mgmt = 0.0
with (ROOT / "Marco_B_Time/dati/matrice_fase_attivita.csv").open(encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["attivita"] == "Management":
            mgmt = float(r["totale_ore"])

det = []
with (ROOT / "Francesco_A_Scope/dati/dimensione_wp.csv").open(encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r["livello_dettaglio"] == "dettagliato" and r["reporting_period"] != "livello di attivita (gestione)":
            det.append(r)

print(f"Management (Tabella 57): {mgmt:,.1f} h. Piano: {GG_PIANO} giorni lavorativi, {PERSONE_MEDIE:.2f} persone medie")
print(f"8/80 su tutto il progetto: {ORE_TOT:,.1f} h / 80 h = {ORE_TOT / 80:.1f} -> almeno {math.ceil(ORE_TOT / 80)} WP")
print(f"WP dettagliati considerati (gestione esclusa): {len(det)}")
print(f"{'periodo':>10} {'riunioni':>9} {'ore meeting':>12} {'% management':>13} {'WP max gg':>10} {'WP 1 persona max h':>19} {'WP dettagliati necessari':>25}")
for sett in (1, 2, 4):
    gg = 5 * sett
    riunioni = GG_PIANO / gg
    ore = riunioni * DURATA_MEETING_H * PERSONE_MEDIE
    necessari = sum(max(1, math.ceil(float(r["durata_gg_indicativa"]) / gg)) for r in det)
    print(f"{sett:>7} sett {riunioni:9.1f} {ore:12.1f} {ore / mgmt:13.1%} {gg:10d} {gg * ORE_GIORNO:19.1f} {necessari:25d}")
