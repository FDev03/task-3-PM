#!/usr/bin/env python3
"""Controlli di coerenza tra i file di scambio del Task 3.

Uso (dalla cartella principale della repo):
    python comune/controlli.py                         # controlla i file presenti
    python comune/controlli.py --ore-giorno 7.6        # controlla anche durata = effort / (persone x ore al giorno)
    python comune/controlli.py --genera-descrizioni    # crea la tabella delle descrizioni dei task

Serve solo Python 3, nessuna libreria esterna. I file mancanti vengono saltati:
si puo' lanciare in qualsiasi momento, prima e dopo ogni consegna.
Colonne e regole sono quelle di comune/INTERFACCE.md.
"""
import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = {
    "wbs": ROOT / "Francesco_A_Scope/dati/wbs.csv",
    "risorse": ROOT / "Giorgio_C_Risorse_e_costi/dati/risorse.csv",
    "stime": ROOT / "Marco_B_Time/dati/stime.csv",
    "dipendenze": ROOT / "Marco_B_Time/dati/dipendenze.csv",
    "cpm": ROOT / "Marco_B_Time/dati/cpm.csv",
    "costi": ROOT / "Marco_B_Time/dati/costi_non_personale.csv",
    "assegnazioni": ROOT / "Giorgio_C_Risorse_e_costi/dati/assegnazioni.csv",
    "budget": ROOT / "Giorgio_C_Risorse_e_costi/dati/budget_mensile.csv",
}
COLONNE = {
    "wbs": ["wbs_id", "nome", "livello", "tipo", "fase", "modulo", "opzionale",
            "deliverable", "criterio_completamento", "ruoli", "descrizione"],
    "risorse": ["id_ruolo", "ruolo", "tipo", "quantita", "disponibilita_pct", "costo_ora"],
    "stime": ["wbs_id", "effort_ore", "fonte", "persone_nominali", "durata_gg", "iterazione"],
    "dipendenze": ["da", "a", "tipo", "lag_gg", "motivo"],
    "cpm": ["wbs_id", "ES", "EF", "LS", "LF", "slack_totale", "slack_libero", "critico"],
    "costi": ["voce", "tipo", "quantita", "unita", "costo_unitario_eur", "mese_inizio", "mese_fine",
              "totale_eur", "fonte", "data_fonte", "note"],
    "assegnazioni": ["wbs_id", "id_ruolo", "unita_pct", "ore", "inizio", "fine", "livellato"],
    "budget": ["mese", "personale_eur", "altri_costi_eur", "totale_eur", "cumulato_eur"],
}
EFFORT_TOTALE_ORE = 82.9 * 152  # 12.600,8 ore dal Task 2
COSTO_PM = 5000.0
ORE_PM = 152.0

errori, avvisi = [], []


def err(msg):
    errori.append(msg)


def warn(msg):
    avvisi.append(msg)


def num(valore, dove):
    try:
        return float(str(valore).replace(",", "."))
    except ValueError:
        err(f"{dove}: '{valore}' non e' un numero")
        return None


def leggi(chiave):
    path = FILES[chiave]
    if not path.exists():
        return None
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        mancanti = [c for c in COLONNE[chiave] if c not in (reader.fieldnames or [])]
        if mancanti:
            err(f"{path.relative_to(ROOT)}: mancano le colonne {mancanti}")
        righe = [{k.strip(): (v or "").strip() for k, v in r.items() if k} for r in reader]
    print(f"  letto {path.relative_to(ROOT)} ({len(righe)} righe)")
    return righe


def controlla_wbs(wbs, risorse):
    ids = [r["wbs_id"] for r in wbs]
    doppi = {i for i in ids if ids.count(i) > 1}
    if doppi:
        err(f"wbs.csv: codici ripetuti {sorted(doppi)}")
    insieme = set(ids)
    ruoli_validi = {r["id_ruolo"] for r in risorse} if risorse else None
    for r in wbs:
        i = r["wbs_id"]
        if r["tipo"] not in ("summary", "wp", "milestone"):
            err(f"wbs.csv {i}: tipo '{r['tipo']}' non valido (summary, wp, milestone)")
        if r["fase"] not in ("I", "E", "C", "T", "PM"):
            err(f"wbs.csv {i}: fase '{r['fase']}' non valida (I, E, C, T, PM)")
        if r["opzionale"] not in ("core", "booking", "news"):
            err(f"wbs.csv {i}: opzionale '{r['opzionale']}' non valido (core, booking, news)")
        if "." in i and i.rsplit(".", 1)[0] not in insieme:
            err(f"wbs.csv {i}: manca il padre {i.rsplit('.', 1)[0]}")
        if r["tipo"] == "wp":
            if not r["criterio_completamento"]:
                warn(f"wbs.csv {i}: criterio di completamento vuoto")
            if not r["descrizione"]:
                warn(f"wbs.csv {i}: descrizione vuota")
            if ruoli_validi is not None:
                for ruolo in filter(None, r["ruoli"].split("+")):
                    if ruolo not in ruoli_validi:
                        err(f"wbs.csv {i}: ruolo '{ruolo}' non presente in risorse.csv")
    n_wp = sum(r["tipo"] == "wp" for r in wbs)
    print(f"  WBS: {n_wp} work package, {sum(r['tipo'] == 'milestone' for r in wbs)} milestone")


def controlla_stime(stime, wbs, ore_giorno):
    wp = {r["wbs_id"] for r in wbs if r["tipo"] == "wp"} if wbs else None
    totale = 0.0
    for r in stime:
        i = r["wbs_id"]
        if wp is not None and i not in wp:
            err(f"stime.csv {i}: non e' un work package di wbs.csv")
        e = num(r["effort_ore"], f"stime.csv {i} effort_ore")
        p = num(r["persone_nominali"], f"stime.csv {i} persone_nominali")
        d = num(r["durata_gg"], f"stime.csv {i} durata_gg")
        if r["fonte"] not in ("top-down", "bottom-up"):
            err(f"stime.csv {i}: fonte '{r['fonte']}' non valida (top-down, bottom-up)")
        if e is not None:
            totale += e
        if ore_giorno and None not in (e, p, d) and p > 0:
            attesa = e / (p * ore_giorno)
            if abs(attesa - d) > max(1.0, 0.1 * attesa):
                warn(f"stime.csv {i}: durata {d:g} gg, attesa {attesa:.1f} gg con {ore_giorno} h/giorno")
    if wp is not None:
        senza = wp - {r["wbs_id"] for r in stime}
        if senza:
            err(f"stime.csv: work package senza stima {sorted(senza)}")
    scarto = (totale - EFFORT_TOTALE_ORE) / EFFORT_TOTALE_ORE
    msg = f"effort totale {totale:,.1f} h = {totale / ORE_PM:.1f} PM (Task 2: {EFFORT_TOTALE_ORE:,.1f} h = 82.9 PM, scarto {scarto:+.1%})"
    print("  " + msg)
    if abs(scarto) > 0.005:
        warn(msg + ": se e' voluto va spiegato in slide 7")
    return {r["wbs_id"]: num(r["effort_ore"], "") or 0.0 for r in stime}


def controlla_dipendenze(dip, wbs):
    ids = {r["wbs_id"] for r in wbs if r["tipo"] in ("wp", "milestone")} if wbs else None
    grafo = defaultdict(list)
    for r in dip:
        da, a = r["da"], r["a"]
        if ids is not None:
            for x in (da, a):
                if x not in ids:
                    err(f"dipendenze.csv {da}->{a}: '{x}' non e' un WP o una milestone di wbs.csv (le dipendenze vanno solo tra WP)")
        if r["tipo"] not in ("FS", "SS", "FF", "SF"):
            err(f"dipendenze.csv {da}->{a}: tipo '{r['tipo']}' non valido")
        num(r["lag_gg"] or "0", f"dipendenze.csv {da}->{a} lag_gg")
        if not r["motivo"]:
            warn(f"dipendenze.csv {da}->{a}: motivo vuoto")
        grafo[da].append(a)
    # ricerca di cicli
    stato = {}

    def visita(n, cammino):
        stato[n] = 1
        for m in grafo[n]:
            if stato.get(m) == 1:
                err(f"dipendenze.csv: ciclo {' -> '.join(cammino + [n, m])}")
            elif m not in stato:
                visita(m, cammino + [n])
        stato[n] = 2

    for n in list(grafo):
        if n not in stato:
            visita(n, [])


def controlla_cpm(cpm, stime):
    durate = {}
    if stime:
        durate = {r["wbs_id"]: num(r["durata_gg"], "") for r in stime}
    critici = 0
    for r in cpm:
        i = r["wbs_id"]
        es, ef, ls, lf, st = (num(r[c], f"cpm.csv {i} {c}") for c in ("ES", "EF", "LS", "LF", "slack_totale"))
        if None in (es, ef, ls, lf, st):
            continue
        if abs((ls - es) - st) > 0.01:
            err(f"cpm.csv {i}: slack_totale {st:g} diverso da LS - ES = {ls - es:g}")
        crit = r["critico"].lower() in ("si", "sì", "yes", "true", "1")
        critici += crit
        if crit != (abs(st) < 0.01):
            err(f"cpm.csv {i}: critico='{r['critico']}' ma slack_totale = {st:g}")
        d = durate.get(i)
        if d and abs((ef - es + 1) - d) > 0.01:
            warn(f"cpm.csv {i}: EF - ES + 1 = {ef - es + 1:g} diverso dalla durata {d:g} (convenzione EF = ES + durata - 1)")
    print(f"  percorso critico: {critici} task critici")


def controlla_costi(costi):
    totale = 0.0
    for r in costi:
        v = r["voce"] or "(senza nome)"
        if r["tipo"] not in ("illimitata", "economica"):
            err(f"costi_non_personale.csv {v}: tipo '{r['tipo']}' non valido (illimitata, economica)")
        if not r["fonte"]:
            err(f"costi_non_personale.csv {v}: manca la fonte del prezzo")
        if not r["data_fonte"]:
            err(f"costi_non_personale.csv {v}: manca la data della fonte")
        q, c, t = (num(r[k], f"costi_non_personale.csv {v} {k}") for k in ("quantita", "costo_unitario_eur", "totale_eur"))
        i, f_ = (num(r[k], f"costi_non_personale.csv {v} {k}") for k in ("mese_inizio", "mese_fine"))
        if None not in (q, c, t) and abs(q * c - t) > 0.5:
            err(f"costi_non_personale.csv {v}: quantita x costo_unitario = {q * c:,.2f}, totale = {t:,.2f}")
        if None not in (i, f_) and f_ < i:
            err(f"costi_non_personale.csv {v}: mese_fine prima di mese_inizio")
        if t is not None:
            totale += t
    print(f"  costi non di personale: {totale:,.0f} EUR in {len(costi)} voci")


def controlla_assegnazioni(ass, stime_ore, risorse):
    ruoli = {r["id_ruolo"] for r in risorse} if risorse else None
    per_wp = defaultdict(float)
    for r in ass:
        i = r["wbs_id"]
        if stime_ore and i not in stime_ore:
            err(f"assegnazioni.csv {i}: WP senza stima in stime.csv")
        if ruoli is not None and r["id_ruolo"] not in ruoli:
            err(f"assegnazioni.csv {i}: ruolo '{r['id_ruolo']}' non presente in risorse.csv")
        o = num(r["ore"], f"assegnazioni.csv {i} ore")
        if o is not None:
            per_wp[i] += o
    if stime_ore:
        for i, e in stime_ore.items():
            if abs(per_wp.get(i, 0.0) - e) > max(1.0, 0.01 * e):
                warn(f"WP {i}: {per_wp.get(i, 0.0):g} h assegnate contro {e:g} h stimate (va spiegato in slide 13 se voluto)")
    print(f"  ore assegnate in totale: {sum(per_wp.values()):,.1f} h")
    return sum(per_wp.values())


def controlla_budget(bud, ore_assegnate, risorse):
    cum = 0.0
    personale = 0.0
    for r in bud:
        m = r["mese"]
        p, a, t, c = (num(r[k], f"budget_mensile.csv mese {m} {k}") for k in
                      ("personale_eur", "altri_costi_eur", "totale_eur", "cumulato_eur"))
        if None in (p, a, t, c):
            continue
        personale += p
        if abs(p + a - t) > 1:
            err(f"budget_mensile.csv mese {m}: personale + altri = {p + a:,.0f}, totale = {t:,.0f}")
        cum += t
        if abs(cum - c) > 1:
            err(f"budget_mensile.csv mese {m}: cumulato {c:,.0f}, somma dei totali {cum:,.0f}")
    print(f"  BAC (ultimo cumulato): {cum:,.0f} EUR, di cui personale {personale:,.0f} EUR")
    if ore_assegnate:
        costo_ora = COSTO_PM / ORE_PM
        if risorse:
            costi = {num(r["costo_ora"], "") for r in risorse if r["tipo"] == "limitata"}
            if len(costi) == 1:
                costo_ora = costi.pop()
            else:
                print("  costi orari diversi per ruolo: il controllo del personale usa 5.000 EUR / 152 h")
        atteso = ore_assegnate * costo_ora
        if abs(atteso - personale) > max(100.0, 0.005 * atteso):
            warn(f"personale nel budget {personale:,.0f} EUR, ore assegnate x costo orario = {atteso:,.0f} EUR")


def genera_descrizioni(wbs, stime, dip, ass):
    if not wbs:
        err("--genera-descrizioni: manca wbs.csv")
        return
    st = {r["wbs_id"]: r for r in (stime or [])}
    # Dopo il livellamento la durata da mostrare e' quella della baseline (piano_livellato.csv di Giorgio)
    liv = ROOT / "Giorgio_C_Risorse_e_costi/dati/piano_livellato.csv"
    dur_base = {}
    if liv.exists():
        with liv.open(encoding="utf-8") as f:
            dur_base = {r["wbs_id"]: r["duration_days"] for r in csv.DictReader(f) if r["type"] == "wp"}
    pred = defaultdict(list)
    for r in dip or []:
        lag = r["lag_gg"] or "0"
        pred[r["a"]].append(r["da"] + ("" if r["tipo"] == "FS" and lag in ("0", "") else f" {r['tipo']}" + ("" if lag in ("0", "") else f"+{lag}")))
    ris = defaultdict(list)
    for r in ass or []:
        ris[r["wbs_id"]].append(f"{r['id_ruolo']} {r['unita_pct']}%")
    out = ROOT / "Francesco_A_Scope/dati/descrizioni_task.csv"
    campi = ["wbs_id", "nome", "deliverable", "criterio_completamento", "effort_pm",
             "durata_gg", "predecessori", "risorse", "descrizione"]
    with out.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campi)
        w.writeheader()
        for r in wbs:
            if r["tipo"] == "summary":
                continue
            s = st.get(r["wbs_id"], {})
            e = s.get("effort_ore")
            w.writerow({
                "wbs_id": r["wbs_id"], "nome": r["nome"], "deliverable": r["deliverable"],
                "criterio_completamento": r["criterio_completamento"],
                "effort_pm": f"{float(e) / ORE_PM:.1f}" if e else ("0" if r["tipo"] == "milestone" else "[[B]]"),
                "durata_gg": dur_base.get(r["wbs_id"]) or s.get("durata_gg", "0" if r["tipo"] == "milestone" else "[[B]]"),
                "predecessori": ", ".join(pred.get(r["wbs_id"], [])) or ("-" if dip else "[[B]]"),
                "risorse": ", ".join(ris.get(r["wbs_id"], [])) or ("-" if r["tipo"] == "milestone" else "[[C]]"),
                "descrizione": r["descrizione"],
            })
    print(f"  creato {out.relative_to(ROOT)} ([[B]] e [[C]] = dati non ancora consegnati)")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ore-giorno", type=float, help="ore lavorative al giorno del calendario (decisione K2)")
    ap.add_argument("--genera-descrizioni", action="store_true", help="crea Francesco_A_Scope/dati/descrizioni_task.csv")
    args = ap.parse_args()

    print("File trovati:")
    d = {k: leggi(k) for k in FILES}
    if not any(v is not None for v in d.values()):
        print("  nessun file di scambio ancora presente")
    print("Controlli:")
    if d["wbs"] is not None:
        controlla_wbs(d["wbs"], d["risorse"])
    stime_ore = {}
    if d["stime"] is not None:
        stime_ore = controlla_stime(d["stime"], d["wbs"], args.ore_giorno)
    if d["dipendenze"] is not None:
        controlla_dipendenze(d["dipendenze"], d["wbs"])
    if d["cpm"] is not None:
        controlla_cpm(d["cpm"], d["stime"])
    if d["costi"] is not None:
        controlla_costi(d["costi"])
    ore_ass = 0.0
    if d["assegnazioni"] is not None:
        ore_ass = controlla_assegnazioni(d["assegnazioni"], stime_ore, d["risorse"])
    if d["budget"] is not None:
        controlla_budget(d["budget"], ore_ass, d["risorse"])
    if args.genera_descrizioni:
        genera_descrizioni(d["wbs"], d["stime"], d["dipendenze"], d["assegnazioni"])

    for a in avvisi:
        print("AVVISO  " + a)
    for e in errori:
        print("ERRORE  " + e)
    print(f"Esito: {len(errori)} errori, {len(avvisi)} avvisi")
    sys.exit(1 if errori else 0)


if __name__ == "__main__":
    main()
