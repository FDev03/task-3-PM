#!/usr/bin/env python3
"""Slide della parte B (6, 7, 8, 9, 10, 16) da comune/template_task3.pptx -> ../slide/parte_B.pptx

Tutti i numeri vengono dai file in ../dati/ (e ../dati/da_giorgio/ per la baseline).
Prima: python script/figure.py (immagine del Gantt).
I codici delle decisioni sono [[DEC-Bn]]: Francesco li rinumera all'assemblaggio (da DEC-25).
"""
import copy
import csv
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt, Emu
from lxml import etree

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cpm import cpm  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
B = ROOT / "Marco_B_Time"
DATI = B / "dati"
GIO = DATI / "da_giorgio"
TEMPLATE = ROOT / "comune" / "template_task3.pptx"
OUT = B / "slide" / "parte_B.pptx"

VERDE, VERDE_MED, VERDE_CH, ARANCIO = "12372A", "4E7D63", "8FB3A0", "C55A11"
ARANCIO_CH, GRIGIO_CH, GRIGIO, NERO, BORDO = "FBE5D6", "F3F6F4", "595959", "1F1F1F", "C9D3CD"
FONT = "Calibri"


# ----------------------------------------------------------------------------- dati
def leggi(p):
    with p.open(encoding="utf-8-sig") as fh:
        return list(csv.DictReader(fh))


def num(x, dec=0):
    return f"{x:,.{dec}f}"


WBS = {r["wbs_id"]: r for r in leggi(ROOT / "Francesco_A_Scope" / "dati" / "wbs.csv")}
STIME = {r["wbs_id"]: r for r in leggi(DATI / "stime.csv")}
DIP = leggi(DATI / "dipendenze.csv")
CPM = {r["wbs_id"]: r for r in leggi(DATI / "cpm.csv")}
BU = leggi(DATI / "controllo_bottomup.csv")
MOD_FASE = leggi(DATI / "matrice_modulo_fase.csv")
COSTI = leggi(DATI / "costi_non_personale.csv")
MS_G = {r["wbs_id"]: r for r in leggi(GIO / "milestones.csv")}
LCPM = {r["wbs_id"]: r for r in leggi(GIO / "logical_cpm.csv")}
MET = json.loads((GIO / "metrics.json").read_text())
REC = {r["item"]: float(r["amount_eur"]) for r in leggi(GIO / "cost_reconciliation.csv")}

N_DIP = {t: sum(1 for d in DIP if d["tipo"] == t) for t in ("FS", "SS", "FF", "SF")}
N_LAG = sum(1 for d in DIP if int(float(d["lag_gg"])) > 0)
INIZIALE = max(int(r["EF"]) for r in CPM.values())
BASELINE = MET["days"]
PERSONALE = REC["D6 personnel"]
NON_PERS = sum(float(r["totale_eur"]) for r in COSTI)
BAC = PERSONALE + NON_PERS
assert abs(NON_PERS - REC["Known non-personnel"]) < 0.01, "costi non di personale diversi da quelli di Giorgio"
assert abs(BAC - REC["Known planned total (provisional BAC)"]) < 0.01


def solo_fs():
    """Durata del piano iniziale se SS e FF tecnici diventassero FS senza lag (motivazione di B5)."""
    gest = {"2.1.1", "2.2.1", "3.1.1", "3.2.1", "3.3.1", "4.1.1", "4.2.4"}
    dur = {i: (0 if r["tipo"] == "milestone" else int(STIME[i]["durata_gg"]))
           for i, r in WBS.items() if r["tipo"] != "summary"}
    for g in gest:
        dur[g] = 1
    vinc, alt = [], []
    for d in DIP:
        v = (d["da"], d["a"], d["tipo"], int(float(d["lag_gg"])))
        vinc.append(v)
        alt.append(v if (d["a"] in gest or d["tipo"] == "FS") else (d["da"], d["a"], "FS", 0))
    return cpm(dur, vinc)[1], cpm(dur, alt)[1]


CON_SS_FF, TUTTO_FS = solo_fs()

# riferimenti COCOMO per iterazione: giorni di fase del Task 2 divisi in proporzione alle ore
TDEV = 14.1563513029381
FASE_GG = {"1": TDEV * .125 * 20, "2": TDEV * .375 * 20, "3": TDEV * .625 * 20, "4": TDEV * .125 * 20}


def giorni_iter(cpmrows, pref):
    ids = [i for i in cpmrows if i.startswith(pref + ".")]
    return max(int(cpmrows[i]["EF"]) for i in ids) - min(int(cpmrows[i]["ES"]) for i in ids) + 1


def mese(g):
    return f"{int(g) / 20:.1f}"


def data(iso):
    y, m, d = iso.split("-")
    mesi = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    return f"{int(d)} {mesi[int(m) - 1]} {y}"


# ----------------------------------------------------------------------------- disegno
def set_titolo(slide, t):
    sh = [x for x in slide.shapes if x.name == "Text 0"][0]
    runs = sh.text_frame.paragraphs[0].runs
    runs[0].text = t
    for r in runs[1:]:
        r.text = ""


def rgb(h):
    return RGBColor.from_string(h)


def testo(slide, x, y, w, h, parti, size=12, color=NERO, bold=False, align=PP_ALIGN.LEFT,
          anchor=MSO_ANCHOR.TOP, margin=0.0, spazio=0):
    """parti: stringa, oppure lista di paragrafi; ogni paragrafo = stringa o lista di (testo, opzioni)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, f"margin_{side}", Inches(margin))
    paras = parti if isinstance(parti, list) else [parti]
    for k, p in enumerate(paras):
        para = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        para.alignment = align
        if spazio:
            para.space_after = Pt(spazio)
        runs = p if isinstance(p, list) else [(p, {})]
        for t, o in runs:
            r = para.add_run()
            r.text = t
            f = r.font
            f.name = FONT
            f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold)
            f.italic = o.get("italic", False)
            f.color.rgb = rgb(o.get("color", color))
    return tb


def box(slide, x, y, w, h, fill, line=None, forma=MSO_SHAPE.RECTANGLE):
    s = slide.shapes.add_shape(forma, Inches(x), Inches(y), Inches(w), Inches(h))
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(fill)
    if line:
        s.line.color.rgb = rgb(line)
        s.line.width = Pt(0.75)
    else:
        s.line.fill.background()
    s.shadow.inherit = False
    return s


def titolo_tabella(slide, x, y, w, t):
    testo(slide, x, y, w, 0.3, t, size=12.5, color=VERDE_MED, bold=True)


def tabella(slide, x, y, w, larghezze, righe, size=10.5, evid=(), tot=(), alt_riga=0.25, allinea=None):
    """righe[0] = intestazione. evid = righe (indice >=1) evidenziate in arancio chiaro, tot = righe in grassetto."""
    nr, nc = len(righe), len(righe[0])
    gf = slide.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(alt_riga * nr))
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    for a in ("firstRow", "bandRow"):
        tblPr.set(a, "0")
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is not None:
        tblPr.remove(sid)
    scala = w / sum(larghezze)
    for j, lw in enumerate(larghezze):
        tbl.columns[j].width = Inches(lw * scala)
    for i in range(nr):
        tbl.rows[i].height = Inches(alt_riga)
        for j in range(nc):
            c = tbl.cell(i, j)
            c.margin_left = c.margin_right = Emu(63500)
            c.margin_top = c.margin_bottom = Emu(22000)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            if i == 0:
                fill, col, b = VERDE, "FFFFFF", True
            elif i in evid:
                fill, col, b = ARANCIO_CH, NERO, i in tot
            elif i in tot:
                fill, col, b = GRIGIO_CH, NERO, True
            else:
                fill, col, b = "FFFFFF", NERO, False
            c.fill.solid()
            c.fill.fore_color.rgb = rgb(fill)
            tf = c.text_frame
            tf.word_wrap = True
            val = righe[i][j]
            runs = val if isinstance(val, list) else [(str(val), {})]
            p = tf.paragraphs[0]
            if allinea and allinea[j] == "r":
                p.alignment = PP_ALIGN.RIGHT
            elif allinea and allinea[j] == "c":
                p.alignment = PP_ALIGN.CENTER
            for t, o in runs:
                r = p.add_run()
                r.text = t
                r.font.name = FONT
                r.font.size = Pt(o.get("size", size))
                r.font.bold = o.get("bold", b)
                r.font.color.rgb = rgb(o.get("color", col))
            tcPr = c._tc.get_or_add_tcPr()
            for lato in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
                ln = etree.SubElement(tcPr, qn(lato), w="9525", cap="flat", cmpd="sng", algn="ctr")
                sf = etree.SubElement(ln, qn("a:solidFill"))
                etree.SubElement(sf, qn("a:srgbClr"), val=BORDO)
            # i bordi devono stare prima del riempimento nello schema
            fill_el = tcPr.find(qn("a:solidFill"))
            if fill_el is not None:
                tcPr.remove(fill_el)
                tcPr.append(fill_el)
    return gf


def decisione(slide, codici, frase, y=5.55, h=0.95):
    box(slide, 0.5, y, 12.33, h, GRIGIO_CH)
    testo(slide, 0.7, y + 0.06, 11.93, h - 0.1,
          [[(f"{codici}. ", {"bold": True}), (frase, {"bold": False})]], size=12.5, anchor=MSO_ANCHOR.MIDDLE)


def messaggio(slide, frase, y=5.55, h=0.95):
    box(slide, 0.5, y, 12.33, h, ARANCIO_CH)
    testo(slide, 0.7, y + 0.06, 11.93, h - 0.1, frase, size=13, bold=True, anchor=MSO_ANCHOR.MIDDLE)


# ----------------------------------------------------------------------------- slide
def slide_06(s):
    titolo = "110 precedence constraints and 8 milestones link the work packages"
    # striscia delle iterazioni
    set_titolo(s, titolo)
    titolo_tabella(s, 0.5, 1.3, 12.3, "Iterations in sequence, each starting when the previous one closes, with the milestones (month of the baseline)")
    seq = [("I1", "1.1.9"), ("E1", None), ("E2", "2.2.9"), ("C1", "3.1.5"), ("C2", "3.2.5"), ("C3", "3.3.9"),
           ("T1", None), ("T2", "4.2.5")]
    x = 0.5
    for nome, ms in seq:
        box(s, x, 1.65, 1.05, 0.4, VERDE if nome[0] in "IT" else (VERDE_MED if nome[0] == "E" else ARANCIO))
        testo(s, x, 1.65, 1.05, 0.4, nome, size=12, color="FFFFFF", bold=True, align=PP_ALIGN.CENTER,
              anchor=MSO_ANCHOR.MIDDLE)
        x += 1.05
        if ms:
            d = s.shapes.add_shape(MSO_SHAPE.DIAMOND, Inches(x + 0.07), Inches(1.7), Inches(0.3), Inches(0.3))
            d.fill.solid()
            d.fill.fore_color.rgb = rgb(NERO)
            d.line.fill.background()
            nomi = {"1.1.9": "LCO", "2.2.9": "LCA", "3.1.5": "Alpha 1", "3.2.5": "Alpha 2", "3.3.9": "IOC", "4.2.5": "PRR"}
            testo(s, x - 0.25, 2.05, 0.95, 0.25, f"{nomi[ms]}  m{mese(MS_G[ms]['leveled_workday'])}",
                  size=9.5, color=GRIGIO, align=PP_ALIGN.CENTER)
            x += 0.45
        else:
            x += 0.12
    # tabella vincoli
    titolo_tabella(s, 0.5, 2.4, 7.0, "Constraint types used in the network, with one example of each")
    righe = [["Type", "Number", "Example from the plan", "Why"],
             ["FS", str(N_DIP["FS"]), "LCA before Module A Configuration and access",
              "Construction starts on the approved architecture"],
             ["  of which with lag", "1", "Booking API credentials requested, then received 10 days later",
              "Waiting for the provider is duration without effort"],
             ["SS", str(N_DIP["SS"]), "Integration of C1 starts 5 days after Module A starts",
              "Testing starts on the first increment"],
             ["FF", str(N_DIP["FF"]), "Candidate architecture ends 2 days after the payment spike",
              "The architecture closes only with the spike results"],
             ["SF", "0", "None", "No shift hand-over in this project"]]
    tabella(s, 0.5, 2.72, 7.0, [0.9, 0.75, 2.9, 2.45], righe, size=10, alt_riga=0.38, allinea="lcll")
    testo(s, 0.5, 5.02, 7.0, 0.45,
          f"{N_LAG} constraints carry a lag. The 7 management work packages span their iteration: FS from its start, FF with its last work package.",
          size=10, color=GRIGIO)
    # tabella milestone
    titolo_tabella(s, 7.8, 2.4, 5.03, "What each milestone closes")
    righe = [["Milestone", "Closes"],
             ["LCO, Life Cycle Objectives", "Objectives, estimate and plan agreed"],
             ["Front-end framework chosen", "Starts the platform volatility review"],
             ["Booking API credentials", "The only wait on a third party"],
             ["LCA, Life Cycle Architecture", "Architecture approved and re-estimated"],
             ["Alpha 1 and Alpha 2", "Modules A and B, then C and E integrated"],
             ["IOC, Initial Operational Capability", "Beta release ready for the pilot"],
             ["PRR, Product Release Review", "Product released and users trained"]]
    tabella(s, 7.8, 2.72, 5.03, [2.35, 2.68], righe, size=10, alt_riga=0.31)
    decisione(s, "Decisions [[DEC-B5]] and [[DEC-B6]]",
              f"We link only work packages that truly depend on each other and leave resources to the leveling step. "
              f"SS and FF with short lags let testing and design overlap the work they check: with FS only the same network "
              f"would last {TUTTO_FS} working days instead of {CON_SS_FF}. The four life cycle milestones are joined by the "
              f"framework choice and the alpha releases promised in Task 2.")


def slide_07(s):
    titolo = "Top-down effort keeps the Task 2 total, and bottom-up agrees within 2%"
    set_titolo(s, titolo)
    titolo_tabella(s, 0.5, 1.3, 7.2, "Effort by module and phase, top-down, in person-hours")
    nomi = {"A": "A Configuration and access", "B": "B Members and certificates", "C": "C Teams and sports activity",
            "D": "D Facilities", "E": "E Fees and payments", "F": "F Public portal",
            "-": "Cross-cutting work", "Totale": "Total"}
    righe = [["Module", "Inception", "Elaboration", "Construction", "Transition", "Total", "PM"]]
    for r in MOD_FASE:
        righe.append([nomi[r["modulo"]]] + [num(float(r[c])) for c in ("Inception", "Elaboration", "Construction",
                                                                        "Transition", "totale_ore")]
                     + [f"{float(r['totale_pm']):.1f}"])
    tabella(s, 0.5, 1.62, 7.2, [2.6, 0.9, 0.95, 1.05, 0.9, 0.8, 0.55], righe, size=10, tot=(len(righe) - 1,),
            alt_riga=0.28, allinea="lrrrrrr")
    # formula
    testo(s, 0.5, 4.4, 7.2, 1.1, [
        [("Effort of a cell = PM", {"bold": True}), ("EC", {"bold": True, "size": 8}),
         (" × q", {"bold": True}), ("phase", {"bold": True, "size": 8}), (" × p", {"bold": True}),
         ("activity", {"bold": True, "size": 8}), (" × u", {"bold": True}), ("module", {"bold": True, "size": 8}),
         (" × 152", {"bold": True})],
        "PMEC = 70.3 PM, the COCOMO II effort of Elaboration and Construction from Task 2. "
        "q = share of the phase (6, 24, 76 and 12%), p = share of the activity in that phase, both from the COCOMO II.2000 "
        "phase and activity distribution. u = UFP of the module ÷ 490, used only for requirements, design, implementation "
        "and assessment. Cross-cutting work = management, environment and deployment. 152 = person-hours in a PM."],
        size=10, color=GRIGIO, spazio=3)
    # bottom-up
    titolo_tabella(s, 8.0, 1.3, 4.83, "Bottom-up check on nine E1 work packages, person-hours")
    corto = {"2.1.3": "Requirements baseline A", "2.1.4": "Requirements baseline B", "2.1.5": "Requirements baseline C",
             "2.1.6": "Requirements baseline D", "2.1.7": "Requirements baseline E", "2.1.8": "Requirements baseline F",
             "2.1.14": "Booking API spike", "2.1.15": "Payment provider spike", "2.1.9": "Front-end framework evaluation"}
    righe = [["Work package", "Top-down", "Bottom-up", "Diff."]]
    for r in BU:
        nome = "Total of the sample" if r["wbs_id"] == "totale" else corto[r["wbs_id"]]
        righe.append([nome, num(float(r["top_down_ore"])), num(float(r["bottom_up_ore"])),
                      f"{float(r['scarto_pct']):+.0f}%"])
    tabella(s, 8.0, 1.62, 4.83, [2.3, 0.85, 0.9, 0.7], righe, size=10, evid=(len(righe) - 1,),
            tot=(len(righe) - 1,), alt_riga=0.25, allinea="lrrr")
    testo(s, 8.0, 4.72, 4.83, 0.8,
          "Bottom-up assumptions: 4 hours per elementary process of Task 1 plus a 10-hour workshop per module, "
          "5 developer days per spike, 3 frameworks prototyped by 2 people for 2 days.",
          size=10, color=GRIGIO)
    decisione(s, "Decision [[DEC-B1]]",
              "Work package effort is the COCOMO II estimate split by phase, activity and module, so the 12,601 person-hours "
              "of Task 2 and their diseconomy of scale stay whole. The bottom-up sample, made where the WBS is detailed, "
              "finds 2% less overall, so we keep the top-down figures and use the gaps by module for the re-estimate at LCA.")


def slide_08(s):
    titolo = "A 7.6-hour day and eight iterations set the durations"
    # equivalenza
    box(s, 0.5, 1.35, 4.9, 1.0, ARANCIO_CH)
    testo(s, 0.6, 1.38, 4.7, 0.95, [
        [("20 working days × 7.6 h = 152 h = 1 PM", {"bold": True, "size": 16, "color": ARANCIO})],
        "Monday to Friday, Italian public holidays, two weeks closed in August and 24 to 31 December: "
        "239 working days in 2027, 1,816 hours per person."], size=10.5, color=NERO, anchor=MSO_ANCHOR.MIDDLE, spazio=2)
    set_titolo(s, titolo)
    titolo_tabella(s, 0.5, 2.5, 4.9, "Calendar options compared, hours per person per year")
    righe = [["Calendar", "Hours", "Effect on the plan"],
             ["8 h, no holidays (tool default)", "2,088", "Shorter by 13%, holidays vanish"],
             ["8 h with holidays and closures", "1,912", "Shorter by 5%, no sick leave or training"],
             ["7.6 h with holidays and closures", "1,816", "Matches 12 × 152 = 1,824 within 0.4%"]]
    tabella(s, 0.5, 2.82, 4.9, [2.15, 0.6, 2.15], righe, size=10, evid=(3,), tot=(3,), alt_riga=0.36, allinea="lrl")
    testo(s, 0.5, 4.32, 4.9, 1.15, [
        [("Duration = effort ÷ (nominal people × 7.6)", {"bold": True, "color": NERO})],
        "Effort in person-hours, duration in working days rounded to whole days. Nominal people = sum of the "
        "availability of the roles on the work package (project manager 0.7, the others 1)."], size=10, color=GRIGIO, spazio=2)
    # iterazioni
    titolo_tabella(s, 5.7, 1.3, 7.13, "Iterations per phase and their length in working days")
    ini = {r["wbs_id"]: r for r in leggi(DATI / "cpm.csv")}
    def fase(n):
        return sum(giorni_iter(LCPM, p) for p in {"1": ["1.1"], "2": ["2.1", "2.2"], "3": ["3.1", "3.2", "3.3"],
                                                  "4": ["4.1", "4.2"]}[n])
    righe = [["Phase", "Iterations", "Why this number", "COCOMO", "Baseline"],
             ["Inception", "1  I1", "New system, no existing one to analyse", f"{FASE_GG['1']:.0f}", str(fase("1"))],
             ["Elaboration", "2  E1, E2", "First the framework and provider spikes, then the architecture built on them",
              f"{FASE_GG['2']:.0f}", str(fase("2"))],
             ["Construction", "3  C1 A+B\nC2 C+E\nC3 D+F",
              "Balanced by UFP (160, 176, 154) and ordered by module dependency. Payments early, optional blocks last",
              f"{FASE_GG['3']:.0f}", str(fase("3"))],
             ["Transition", "2  T1, T2", "The pilot with the secretariat is a beta test", f"{FASE_GG['4']:.0f}", str(fase("4"))],
             ["Whole plan", "8", "", f"{sum(FASE_GG.values()):.0f}", str(BASELINE)]]
    tabella(s, 5.7, 1.62, 7.13, [1.15, 1.05, 3.23, 0.8, 0.9], righe, size=10, tot=(5,), alt_riga=0.36, allinea="lllrr")
    testo(s, 5.7, 4.45, 7.13, 1.0,
          "COCOMO = the Task 2 schedule of the phase (12.5, 37.5, 62.5 and 12.5% of 14.2 months) in working days. "
          "Baseline = the plan after leveling. The complexity conditions of the life cycle set the number of iterations, "
          "not extra duration.",
          size=10, color=GRIGIO)
    decisione(s, "Decisions [[DEC-B2]], [[DEC-B3]] and [[DEC-B4]]",
              "A Task 2 PM already excludes holidays, so the calendar holds them once and the 7.6-hour day keeps a year at "
              "12 PM. We do not add 5% per complex phase: COCOMO II already prices the new domain and platform, and 5% of 17.7 "
              "months is 0.9 months, three times the margin Task 2 left before the season.")


def slide_09(s):
    titolo = "Forward and backward passes give the critical path and the slack"
    set_titolo(s, titolo)
    titolo_tabella(s, 0.5, 1.3, 7.6, "Initial schedule of iteration E1, in working days from the start of the project")
    ids = ["2.1.2", "2.1.5", "2.1.6", "2.1.9", "2.1.10", "2.1.12", "2.1.13", "2.1.14", "2.1.15", "2.1.16", "2.1.17", "2.1.18"]
    corto = {"2.1.2": "Development environment installation", "2.1.5": "Requirements baseline, module C",
             "2.1.6": "Requirements baseline, module D", "2.1.9": "Front-end framework evaluation",
             "2.1.10": "Milestone: framework chosen", "2.1.12": "Booking API credentials request",
             "2.1.13": "Milestone: credentials received", "2.1.14": "Booking API spike",
             "2.1.15": "Payment provider spike", "2.1.16": "Data model of the logical files",
             "2.1.17": "Candidate architecture description", "2.1.18": "Inspection of requirements and architecture"}
    righe = [["WP", "Work package", "d", "ES", "EF", "LS", "LF", "Total slack", "Free slack"]]
    evid = []
    for k, i in enumerate(ids, start=1):
        r = CPM[i]
        d = 0 if WBS[i]["tipo"] == "milestone" else int(STIME[i]["durata_gg"])
        righe.append([i, corto[i], str(d), r["ES"], r["EF"], r["LS"], r["LF"], r["slack_totale"], r["slack_libero"]])
        if r["critico"] == "si":
            evid.append(k)
    tabella(s, 0.5, 1.62, 7.6, [0.55, 2.55, 0.35, 0.45, 0.45, 0.45, 0.45, 0.72, 0.72], righe, size=9.5, evid=evid,
            alt_riga=0.255, allinea="llrrrrrrr")
    testo(s, 0.5, 5.05, 7.6, 0.45,
          "Orange rows are critical. The other four requirements baselines have 1 to 3 days of slack. "
          "The credentials request (lag 10 days) has 2 days of total slack.", size=10, color=GRIGIO)
    # formule
    titolo_tabella(s, 8.4, 1.3, 4.43, "How the passes are computed")
    testo(s, 8.4, 1.62, 4.43, 3.45, [
        [("Forward pass", {"bold": True, "color": VERDE})],
        "ES = 1 for the first work package, then the latest date allowed by all predecessors. EF = ES + d − 1.",
        [("Backward pass", {"bold": True, "color": VERDE})],
        "LF = end of the project for the last work package, then the earliest date required by all successors. "
        "LS = LF − d + 1.",
        [("Slack", {"bold": True, "color": VERDE})],
        "Total slack = LS − ES, the delay that does not move the end. Free slack = the delay that does not move any successor. "
        "Critical when total slack = 0.",
        [("Constraints with lag L", {"bold": True, "color": VERDE})],
        "FS: ES ≥ EF of predecessor + 1 + L. SS: ES ≥ ES of predecessor + L. FF: EF ≥ EF of predecessor + L.",
        "d = duration in working days. A milestone has d = 0, so its EF is the day before its ES."],
        size=10, color=NERO, spazio=3)
    messaggio(s, f"The whole initial schedule ends on day {INIZIALE}. Its critical path runs through Inception, the requirements "
                 f"of module C, the data model and the architecture, the largest module of each Construction iteration "
                 f"(B, C, D) with its integration, then the pilot and the release assessment.")


def slide_10(s):
    titolo = f"The initial schedule lasts {INIZIALE / 20:.1f} months and leveling brings it to {BASELINE / 20:.1f}"
    set_titolo(s, titolo)
    titolo_tabella(s, 0.5, 1.3, 7.5, "Gantt chart by iteration, initial schedule against the baseline")
    s.shapes.add_picture(str(B / "slide" / "img" / "gantt_iterazioni.png"), Inches(0.5), Inches(1.62), width=Inches(7.5))
    titolo_tabella(s, 8.25, 1.3, 4.58, "Work packages with slack and where we place them")
    righe = [["Work package", "TS", "Placed", "Why"],
             ["Booking API credentials request", CPM["2.1.12"]["slack_totale"], "ASAP", "Third-party wait"],
             ["Platform volatility review", CPM["2.1.11"]["slack_totale"], "ASAP", "Promised at the framework choice"],
             ["Module E Fees and payments", CPM["3.2.3"]["slack_totale"], "ASAP", "Riskiest integration"],
             ["Deployment plan, LCA version", CPM["2.2.7"]["slack_totale"], "ALAP", "Frees architects for the baseline"],
             ["Transition preparation", CPM["3.3.7"]["slack_totale"], "ALAP", "Frees developers for the beta"]]
    tabella(s, 8.25, 1.62, 4.58, [1.85, 0.4, 0.6, 1.73], righe, size=9.5, evid=(4, 5), alt_riga=0.37, allinea="lrll")
    # tre numeri
    for k, (v, et) in enumerate([(f"{INIZIALE}", "working days, initial"),
                                 (f"{MET['initial_peak_fte']:.1f}", "people at the peak, in E1"),
                                 (f"{BASELINE}", "working days, baseline")]):
        x = 8.25 + k * 1.55
        testo(s, x, 4.0, 1.45, 0.55, v, size=28, color=ARANCIO if k == 1 else VERDE, bold=True)
        testo(s, x, 4.55, 1.45, 0.5, et, size=10, color=GRIGIO)
    decisione(s, "Decisions [[DEC-B7]] and [[DEC-B8]]",
              "Work packages that carry a risk start as soon as possible, and two with slack and no risk go as late as possible "
              "to free people for critical work. Each work package has the people of its roles: in Construction a pair per "
              "module and one for integration, which is the team of 6.7 FTE. With no resource limits the six E1 baselines run "
              f"in parallel, so the plan is short and over-allocated. Leveling gives back {BASELINE - INIZIALE} days.")


def slide_16(s):
    titolo = f"Task 4 receives eight milestones, the critical path and a €{BAC / 1000:,.0f}k BAC"
    set_titolo(s, titolo)
    titolo_tabella(s, 0.5, 1.3, 5.2, "Baseline milestones after leveling")
    nomi = {"1.1.9": "LCO", "2.1.10": "Framework chosen", "2.1.13": "Credentials received", "2.2.9": "LCA",
            "3.1.5": "Alpha 1", "3.2.5": "Alpha 2", "3.3.9": "IOC", "4.2.5": "PRR"}
    righe = [["Milestone", "Working day", "Month", "Date"]]
    for i, n in nomi.items():
        r = MS_G[i]
        righe.append([n, r["leveled_workday"], mese(r["leveled_workday"]), data(r["leveled_date"])])
    tabella(s, 0.5, 1.62, 5.2, [1.9, 1.1, 0.8, 1.4], righe, size=10, evid=(8,), tot=(8,), alt_riga=0.26, allinea="lrrl")
    testo(s, 0.5, 4.05, 5.2, 0.3, f"PRR falls {MET['season_margin']} working days before the season starts on 1 Sep 2028.",
          size=10, color=GRIGIO)
    box(s, 0.5, 4.45, 5.2, 0.95, ARANCIO_CH)
    for k, (v, et, col) in enumerate([(f"€{num(PERSONALE)}", "personnel, 12,601 h", VERDE),
                                      (f"€{num(NON_PERS)}", "non-personnel", VERDE),
                                      (f"€{num(BAC)}", "BAC", ARANCIO)]):
        x = 0.6 + k * 1.7
        testo(s, x, 4.52, 1.65, 0.45, v, size=17, color=col, bold=True)
        testo(s, x, 4.98, 1.65, 0.35, et, size=10, color=GRIGIO)
    # cosa si controlla
    titolo_tabella(s, 6.0, 1.3, 6.83, "What Task 4 controls, and where the Task 2 risks sit in the baseline")
    righe = [["Item", "In the baseline"],
             ["Critical path", "Inception, E1 architecture chain, E2 baseline and re-estimate, the integration of each "
                               "Construction iteration, installation, pilot and release assessment"],
             ["Near-critical, 1 to 5 days", "Module D and beta integration in C3, booking credentials, module B in C1, "
                                            "corrections and training in T2"],
             ["Reporting period", f"Status meeting every two weeks, about {BASELINE // 10} meetings. The monthly cost "
                                  f"curve is the BCWS for earned value"],
             ["Risk: privacy of health data", "Critical components in E2 and module B in C1, checked at LCA and Alpha 1"],
             ["Risk: late for the season", f"Transition, with {MET['season_margin']} working days of margin after PRR"],
             ["Risk: requirement changes", "Construction iterations, each alpha release shows them to the client"],
             ["Risk: estimate uncertainty", "Post-Architecture re-estimate before LCA, the input for the risk reserve"]]
    tabella(s, 6.0, 1.62, 6.83, [1.95, 4.88], righe, size=9.5, evid=(1,), alt_riga=0.42)
    decisione(s, "Decisions [[DEC-B9]] and [[DEC-B10]]",
              "Task 4 receives the leveled baseline, its control points and the BAC. The BAC adds to the personnel cost only "
              "what the project itself buys until PRR. Hosting and payment fees after the release, about €3.5k a year, are "
              "running costs of the association and are given to the client apart.")


# ----------------------------------------------------------------------------- costruzione
def base_deck():
    """Mazzo con 6 slide copiate dal template: con badge del passo (3a slide) o senza (4a slide)."""
    prs = Presentation(str(TEMPLATE))
    orig = list(prs.slides)
    con_badge, senza = orig[2], orig[3]
    for src in [con_badge, con_badge, senza, con_badge, senza, senza]:
        nuova = prs.slides.add_slide(src.slide_layout)
        for sh in list(nuova.shapes):
            sh._element.getparent().remove(sh._element)
        for el in src.shapes._spTree.iterchildren():
            if el.tag.endswith(("}sp", "}grpSp", "}graphicFrame", "}cxnSp", "}pic")):
                nuova.shapes._spTree.append(copy.deepcopy(el))
    lst = prs.slides._sldIdLst
    for sid in list(lst)[:len(orig)]:
        prs.part.drop_rel(sid.rId)
        lst.remove(sid)
    return prs


def pulisci(slide, passo=None):
    tieni = {"Text 0", "Slide Number Placeholder 1"}
    if passo:
        tieni |= {"Shape 1", "Text 2", "Text 3"}
    for sh in list(slide.shapes):
        if sh.name not in tieni and not sh.name.startswith("Slide Number"):
            sh._element.getparent().remove(sh._element)
    if passo:
        num_, nome = passo
        for sh in slide.shapes:
            if sh.name == "Text 2":
                sh.text_frame.paragraphs[0].runs[0].text = str(num_)
            if sh.name == "Text 3":
                runs = sh.text_frame.paragraphs[0].runs
                runs[0].text = f"{nome}   step {num_} of 6"
                for r in runs[1:]:
                    r.text = ""


def main():
    prs = base_deck()
    passi = [(2, "Dependencies"), (3, "Estimates"), None, (4, "Schedule"), None, None]
    funzioni = [slide_06, slide_07, slide_08, slide_09, slide_10, slide_16]
    for sl, passo, f in zip(prs.slides, passi, funzioni):
        pulisci(sl, passo)
        f(sl)
        if sl.has_notes_slide:
            sl.notes_slide.notes_text_frame.text = ""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT))
    print("Scritto", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
