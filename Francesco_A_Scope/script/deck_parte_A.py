#!/usr/bin/env python3
"""Costruisce slide/parte_A.pptx. Esempio, dalla cartella principale della repo:
    python Francesco_A_Scope/script/deck_parte_A.py comune/template_task3.pptx Francesco_A_Scope/dati/descrizioni_task.csv Francesco_A_Scope/dati/wbs.csv Francesco_A_Scope/slide/parte_A.pptx

Costruisce slide/parte_A.pptx (parte A, Francesco) da comune/template_task3.pptx.

Uso: python build.py template.pptx descrizioni_task.csv wbs.csv out.pptx
Stili presi dal template: titolo Cambria 26 verde scuro, testo Calibri, tabelle con
intestazione verde scura e bordi C9D3CD, arancio solo per l'elemento scelto.
"""
import copy
import csv
import sys
from datetime import date

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

TPL, DESCR, WBS, OUT = sys.argv[1:5]

DK, MID, LT, OR = "12372A", "4E7D63", "8FB3A0", "C55A11"
PEACH, PALE, BORDER = "FBE5D6", "F3F6F4", "C9D3CD"
TXT, GREY, LGREY, WHITE = "1F1F1F", "595959", "8C8C8C", "FFFFFF"
NEWS = "F4B183"

prs = Presentation(TPL)

# --- tieni la copertina, prendi il numero di pagina dal template, togli le slide di esempio
sldnum = None
for sh in prs.slides[1].shapes:
    if sh.is_placeholder and sh.placeholder_format.type == 13:
        sldnum = copy.deepcopy(sh._element)
sldIdLst = prs.slides._sldIdLst
for sldId in list(sldIdLst)[1:]:
    prs.part.drop_rel(sldId.get(qn("r:id")))
    sldIdLst.remove(sldId)
LAYOUT = [l for l in prs.slide_layouts if l.name == "CONTENT"][0]
for sh in prs.slides[0].shapes:
    if sh.has_text_frame:
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if " · " in r.text:
                    r.text = r.text.replace(" · ", ", ")


try:
    from PIL import ImageFont
    _F = ImageFont.truetype("/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf", 200)
except Exception:          # senza Carlito (stesse metriche di Calibri) si usa una stima
    _F = None


def tw(t, pt):
    """larghezza in pollici di un testo Calibri"""
    if _F is None:
        return len(t) * pt * 0.0068
    return _F.getlength(t) / 200 * pt / 72


def rgb(h):
    return RGBColor.from_string(h)


def style_run(r, size, color=TXT, bold=False, italic=False, font="Calibri"):
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = rgb(color)


def text(slide, x, y, w, h, paras, size=12.5, color=TXT, bold=False, align=None,
         anchor=MSO_ANCHOR.TOP, space_after=0, name=None):
    """paras: str | list of paragraphs, each str or list of (text, dict) runs."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    if isinstance(paras, str):
        paras = [paras]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        if align is not None:
            para.alignment = align
        para.space_after = Pt(space_after)
        runs = [(p, {})] if isinstance(p, str) else p
        for t, st in runs:
            r = para.add_run()
            r.text = t
            style_run(r, st.get("size", size), st.get("color", color), st.get("bold", bold),
                      st.get("italic", False))
    return tb


def box(slide, x, y, w, h, fill, line=None, shape=MSO_SHAPE.RECTANGLE, adj=None, name=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        s.name = name
    s.fill.solid()
    s.fill.fore_color.rgb = rgb(fill)
    if line:
        s.line.color.rgb = rgb(line)
        s.line.width = Pt(1)
    else:
        s.line.color.rgb = rgb(fill)
        s.line.width = Pt(1)
    s.shadow.inherit = False
    if adj is not None:
        s.adjustments[0] = adj
    s.text_frame.text = ""
    return s


def line(slide, x1, y1, x2, y2, color=LGREY, width=1.0, arrow=False):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(width)
    if arrow:
        ln = c.line._get_or_add_ln()
        tail = etree.SubElement(ln, qn("a:tailEnd"))
        tail.set("type", "triangle")
        tail.set("w", "med")
        tail.set("len", "med")
    return c


def new_slide(title):
    s = prs.slides.add_slide(LAYOUT)
    t = [p for p in s.placeholders if p.placeholder_format.idx == 100][0]
    tf = t.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    r = tf.paragraphs[0].add_run()
    r.text = title
    style_run(r, 26, DK, bold=True, font="Cambria")
    s.shapes._spTree.append(copy.deepcopy(sldnum))
    return s


def badge(slide, num, name):
    o = box(slide, 0.5, 0.07, 0.26, 0.26, OR, shape=MSO_SHAPE.OVAL)
    text(slide, 0.5, 0.07, 0.26, 0.26, str(num), size=10.5, color=WHITE, bold=True,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(slide, 0.84, 0.06, 4.0, 0.28, [[(name, {"bold": True, "color": OR}),
                                         (f"   step {num} of 6", {"color": LGREY})]], size=11,
         anchor=MSO_ANCHOR.MIDDLE)


def label(slide, x, y, w, t):
    text(slide, x, y, w, 0.3, t, size=12.5, color=MID, bold=True, anchor=MSO_ANCHOR.MIDDLE)


def keybox(slide, y, h, lead, body, fill=PALE):
    box(slide, 0.5, y, 12.333, h, fill)
    text(slide, 0.7, y + 0.08, 11.93, h - 0.16, [[(lead + " ", {"bold": True}), (body, {})]],
         size=13, anchor=MSO_ANCHOR.MIDDLE)


def set_border(cell, color=BORDER):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        old = tcPr.find(qn(tag))
        if old is not None:
            tcPr.remove(old)
        ln = etree.SubElement(tcPr, qn(tag), w="9525", cap="flat", cmpd="sng", algn="ctr")
        sf = etree.SubElement(ln, qn("a:solidFill"))
        etree.SubElement(sf, qn("a:srgbClr"), val=color)
        etree.SubElement(ln, qn("a:prstDash"), val="solid")
    # i bordi vanno prima del riempimento nello schema
    fill = tcPr.find(qn("a:solidFill"))
    if fill is not None:
        tcPr.remove(fill)
        tcPr.append(fill)


def table(slide, x, y, widths, rows, size=12, header_size=None, row_h=0.3, fills=None,
          bold_cols=(), align_right=(), styles=None, mt=0.028):
    """rows[0] = header. fills: dict riga -> colore. styles: dict (r,c) -> dict di stile run."""
    nr, nc = len(rows), len(widths)
    gs = slide.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(sum(widths)), Inches(row_h * nr))
    tbl = gs.table
    tblPr = tbl._tbl.tblPr
    for ch in list(tblPr):
        tblPr.remove(ch)
    for a in ("firstRow", "bandRow"):
        if a in tblPr.attrib:
            del tblPr.attrib[a]
    for c, w in enumerate(widths):
        tbl.columns[c].width = Inches(w)
    for r in range(nr):
        tbl.rows[r].height = Inches(row_h)
        for c in range(nc):
            cell = tbl.cell(r, c)
            cell.margin_left = cell.margin_right = Emu(63500)
            cell.margin_top = cell.margin_bottom = Inches(mt)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = cell.text_frame
            tf.word_wrap = True
            para = tf.paragraphs[0]
            if c in align_right and r > 0:
                para.alignment = PP_ALIGN.RIGHT
            val = rows[r][c]
            runs = val if isinstance(val, list) else [(str(val), {})]
            for t, st in runs:
                run = para.add_run()
                run.text = t
                st = dict(st)
                if styles and (r, c) in styles:
                    st.update(styles[(r, c)])
                if r == 0:
                    style_run(run, header_size or size, WHITE, True)
                else:
                    style_run(run, st.get("size", size), st.get("color", TXT),
                              st.get("bold", c in bold_cols), st.get("italic", False))
            cell.fill.solid()
            if r == 0:
                cell.fill.fore_color.rgb = rgb(DK)
            elif fills and r in fills:
                cell.fill.fore_color.rgb = rgb(fills[r])
            else:
                cell.fill.fore_color.rgb = rgb(WHITE if r % 2 else PALE)
            if styles and (r, c) in styles and "fill" in styles[(r, c)]:
                cell.fill.fore_color.rgb = rgb(styles[(r, c)]["fill"])
            set_border(cell)
    return gs


# ============================ SLIDE 1: overview ==============================
s = new_slide("The plan delivers the platform in 17.7 months with 55 work packages")
label(s, 0.5, 1.30, 12.333, "The six steps of Task 3 and what each one produces")
steps = [("1  WBS", "55 work packages and 8 milestones in 4 phases"),
         ("2  Dependencies", "[[B: number]] precedence constraints"),
         ("3  Estimates", "82.9 PM in 12,601 hours of work"),
         ("4  Schedule", "critical path of [[B: days]] working days"),
         ("5  Resources", "peak of [[C: people]] people after leveling"),
         ("6  Budget", "BAC of [[C: euro]]")]
for i, (h, d) in enumerate(steps):
    x = 0.5 + i * 2.088
    box(s, x, 1.65, 1.89, 0.48, DK, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.16667)
    text(s, x, 1.65, 1.89, 0.48, h, size=12.5, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x, 2.18, 1.89, 0.5, d, size=11, color=GREY, align=PP_ALIGN.CENTER)
    if i < 5:
        line(s, x + 1.9, 1.89, x + 2.08, 1.89, color=LGREY, width=1, arrow=True)
label(s, 0.5, 2.85, 12.333, "Phases of the plan, their effort and the milestone that closes each one")
rows = [["Phase", "Iterations", "Effort", "Months", "Closing milestone", "Planned date"],
        ["Inception (objectives, requirements, estimate and plan)", "I1", "4.2 PM", "1.8", "LCO, life cycle objectives agreed", "22 Mar 2027"],
        ["Elaboration (requirements baseline and architecture)", "E1, E2", "16.9 PM", "5.3", "LCA, life cycle architecture approved", "2 Sep 2027"],
        ["Construction (modules built in three increments)", "C1, C2, C3", "53.4 PM", "8.8", "IOC, initial operational capability", "24 May 2028"],
        ["Transition (installation, pilot and training)", "T1, T2", "8.4 PM", "1.8", "PRR, product release review", "13 Jul 2028"],
        ["Whole plan, one release", "8", "82.9 PM", "17.7", "Season starts", "1 Sep 2028"]]
table(s, 0.5, 3.15, [4.45, 1.25, 1.05, 0.85, 3.25, 1.483], rows, size=12, row_h=0.3,
      fills={5: PEACH}, align_right=(2, 3, 5), styles={(5, c): {"bold": True} for c in range(6)})
text(s, 0.5, 5.05, 12.333, 0.45,
     "Work starts on 1 February 2027, 19 months before the season. Task 1 and Task 2 already belong to Inception, so all four phases are planned. The dates come from the working calendar and are confirmed by the baseline after leveling.",
     size=12, color=GREY)
keybox(s, 5.68, 0.82, "Key result.",
       "The single release reaches PRR on [[C: date]], [[C: margin]] working days before the season, and August stays free as extra margin.",
       fill=PEACH)

# ============================ SLIDE 2: A1 ====================================
s = new_slide("Policies, standards and tools complete the objectives set by Task 2")
badge(s, 1, "WBS")
label(s, 0.5, 1.30, 12.333, "What the plan fixes before the work is broken down")
cards = [
    ("Objectives, from Task 2",
     "490 UFP in six modules plus two optional blocks. 82.9 PM, 17.7 months and €415k of personnel cost, delivered as one release on the nominal schedule."),
    ("Strategies and policies",
     "MBASE/RUP life cycle with iterations. No external developers, only service providers for payments, bookings, email and hosting. Data stay in the EU because of the medical certificates. The client decides on the optional blocks."),
    ("Working standards",
     "Coding conventions for Java and TypeScript checked by the build pipeline. Every change is reviewed before it is merged and every document is inspected before its milestone. Each milestone leaves a tagged baseline in Git."),
    ("Development environment and tools",
     "Repository, continuous integration and test, staging and production servers on an EU cloud. The planning tool and the working calendar (7.6 effective hours a day, so 20 working days make 1 PM) are presented with the schedule."),
]
for i, (h, b) in enumerate(cards):
    x = 0.5 + (i % 2) * 6.333
    y = 1.62 + (i // 2) * 1.57
    box(s, x, y, 6.0, 1.47, PALE)
    text(s, x + 0.2, y + 0.1, 5.6, 1.3, [[(h, {"bold": True, "color": DK, "size": 13.5})], b],
         size=13, space_after=4)
# linea del tempo
d0, d1 = date(2027, 2, 1), date(2028, 9, 1)
X0, X1, YL = 1.0, 12.3, 5.12
line(s, X0, YL, X1, YL, color=LT, width=2)
pts = [("Start", date(2027, 2, 1)), ("LCO", date(2027, 3, 22)), ("LCA", date(2027, 9, 2)),
       ("IOC", date(2028, 5, 24)), ("PRR", date(2028, 7, 13)), ("Season", date(2028, 9, 1))]
for nm, d in pts:
    x = X0 + (X1 - X0) * (d - d0).days / (d1 - d0).days
    col = OR if nm == "Season" else DK
    box(s, x - 0.07, YL - 0.07, 0.14, 0.14, col, shape=MSO_SHAPE.OVAL)
    text(s, x - 0.6, YL - 0.33, 1.2, 0.22, nm, size=11, color=col, bold=True, align=PP_ALIGN.CENTER)
    text(s, x - 0.6, YL + 0.11, 1.2, 0.22, f"{d.day} {d.strftime('%b')} {d.year}", size=10.5,
         color=GREY, align=PP_ALIGN.CENTER)
keybox(s, 5.68, 0.85, "Decision [[DEC-A1]].",
       "We keep the objectives exactly as delivered in Task 2. We use no external developers, so the WBS has no work package for buying components, only the wait for a provider's test credentials.")

# ============================ SLIDE 3: A2, A3 ================================
s = new_slide("The WBS adapts a template and splits by phase, iteration and module")
label(s, 0.5, 1.30, 6.9, "Decomposition criteria considered and where each one is used")
rows = [["Criterion", "Used at", "Why"],
        ["Phases", "Level 1", "Each phase ends with a Task 2 milestone and keeps its effort exactly"],
        ["Releases", "Level 2", "Iterations end with internal releases, alpha 1, alpha 2 and beta"],
        ["Functions", "Level 3", "Modules A to F come from the Task 1 measurement"],
        ["Parts", "Not used", "Components are known only after the architecture, at LCA"],
        ["Objectives", "Not used", "No performance target drives this project"],
        ["Geographic", "Not used", "The whole team works in one building"]]
table(s, 0.5, 1.62, [1.25, 1.1, 4.55], rows, size=12, row_h=0.42,
      fills={1: PEACH, 2: PEACH, 3: PEACH}, bold_cols=(0,),
      styles={(r, 1): {"bold": True} for r in (1, 2, 3)})
label(s, 7.75, 1.30, 5.08, "How the COCOMO II MBASE/RUP template was adapted")
adapt = [("Kept", DK, WHITE, "Its seven activities, the milestone packages, the versions of the life cycle plan and the alpha and beta releases"),
         ("Reordered", MID, WHITE, "Phase first and activity second, so the milestones lead the WBS. The work packages stay the same"),
         ("Removed", LT, TXT, "Items for bought components and for the next product generation, which this project does not have"),
         ("Added", OR, WHITE, "Framework choice and PVOL review, Post-Architecture re-estimate, provider spikes, data model, data migration, pilot, training and the optional blocks")]
for i, (h, f, tc, b) in enumerate(adapt):
    y = 1.68 + i * 0.78
    box(s, 7.75, y, 1.2, 0.62, f, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.09412)
    text(s, 7.75, y, 1.2, 0.62, h, size=12.5, color=tc, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 9.1, y, 3.733, 0.62, b, size=11.5, color=OR if h == "Added" else TXT,
         bold=(h == "Added"), anchor=MSO_ANCHOR.MIDDLE)
keybox(s, 5.1, 1.25, "Decisions [[DEC-A2]] and [[DEC-A3]].",
       "We have no similar past project, so we start from the template of the estimation method we already use. Taken unchanged it would plan work we do not have and miss work we do. Environment set-up and data migration, two activities that plans often forget, get work packages of their own. Every work package maps onto cells of the COCOMO II activity table, and all 12,601 hours are covered exactly once.")

# ============================ SLIDE 4: WBS grafica ===========================
s = new_slide("The WBS has four phases, eight iterations and 55 work packages")
W8 = (12.333 - 7 * 0.06) / 8
cols = ["1.1", "2.1", "2.2", "3.1", "3.2", "3.3", "4.1", "4.2"]
heads = {"1.1": ("I1", "Objectives"), "2.1": ("E1", "Technology and requirements"),
         "2.2": ("E2", "Architecture"), "3.1": ("C1", "Modules A and B"),
         "3.2": ("C2", "Modules C and E"), "3.3": ("C3", "Modules D and F"),
         "4.1": ("T1", "Installation and pilot"), "4.2": ("T2", "Training and release")}
MG, TECH, MS = "mg", "tech", "ms"
leaves = {
    "1.1": [("1.1.1", "Operational concept", TECH), ("1.1.2", "Requirements, size", TECH),
            ("1.1.3", "Architecture sketch", TECH), ("1.1.4", "Screen prototype", TECH),
            ("1.1.5", "Effort estimate", TECH), ("1.1.6", "Environment plan", TECH),
            ("1.1.7", "Plan and risk plan", MG), ("1.1.8", "LCO package", MG), ("1.1.9", "LCO", MS)],
    "2.1": [("2.1.1", "E1 management", MG), ("2.1.2", "Environment set-up", TECH),
            ("2.1.3-8", "Requirements A-F", TECH), ("2.1.9", "Framework choice", TECH),
            ("2.1.10", "Framework chosen", MS), ("2.1.11", "PVOL review", TECH),
            ("2.1.12", "API credentials", "booking"), ("2.1.13", "Credentials in", "booking_ms"),
            ("2.1.14", "Booking API spike", "booking"), ("2.1.15", "Payment spike", TECH),
            ("2.1.16", "Data model", TECH), ("2.1.17", "Draft architecture", TECH),
            ("2.1.18", "Inspections", TECH)],
    "2.2": [("2.2.1", "E2 management", MG), ("2.2.2", "Environment, CM", TECH),
            ("2.2.3", "Final architecture", TECH), ("2.2.4", "Critical components", TECH),
            ("2.2.5", "Architecture tests", TECH), ("2.2.6", "Re-estimate", TECH),
            ("2.2.7", "Deployment plan", TECH), ("2.2.8", "Construction plan", MG), ("2.2.9", "LCA", MS)],
    "3.1": [("3.1.1", "C1 management", MG), ("3.1.2", "Module A", TECH), ("3.1.3", "Module B", TECH),
            ("3.1.4", "Alpha 1 integration", MG), ("3.1.5", "Alpha 1", MS)],
    "3.2": [("3.2.1", "C2 management", MG), ("3.2.2", "Module C", TECH), ("3.2.3", "Module E", TECH),
            ("3.2.4", "Alpha 2 integration", MG), ("3.2.5", "Alpha 2", MS)],
    "3.3": [("3.3.1", "C3 management", MG), ("3.3.2", "Module D core", TECH),
            ("3.3.3", "Booking integration", "booking"), ("3.3.4", "Module F core", TECH),
            ("3.3.5", "News and sponsors", "news"), ("3.3.6", "Beta integration", MG),
            ("3.3.7", "Transition material", TECH), ("3.3.8", "Transition plan", MG), ("3.3.9", "IOC", MS)],
    "4.1": [("4.1.1", "T1 management", MG), ("4.1.2", "Install and migrate", TECH),
            ("4.1.3", "Pilot", TECH)],
    "4.2": [("4.2.1", "Corrections", TECH), ("4.2.2", "Training", TECH),
            ("4.2.3", "Release assessment", TECH), ("4.2.4", "T2 management", MG), ("4.2.5", "PRR", MS)],
}
MARK = {MG: MID, TECH: BORDER, "booking": OR, "news": NEWS}
xs = {c: 0.5 + i * (W8 + 0.06) for i, c in enumerate(cols)}
# radice
box(s, 4.67, 1.28, 4.0, 0.36, DK, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.16667)
text(s, 4.67, 1.28, 4.0, 0.36, "Multi-sport association platform, 82.9 PM", size=12, color=WHITE,
     bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
phases = [("1  Inception, 4.2 PM", ["1.1"]), ("2  Elaboration, 16.9 PM", ["2.1", "2.2"]),
          ("3  Construction, 53.4 PM", ["3.1", "3.2", "3.3"]), ("4  Transition, 8.4 PM", ["4.1", "4.2"])]
YP, YI = 1.86, 2.36
line(s, 6.67, 1.64, 6.67, 1.75, color=LGREY)
centers = []
for nm, its in phases:
    x0 = xs[its[0]]
    x1 = xs[its[-1]] + W8
    centers.append((x0 + x1) / 2)
    box(s, x0, YP, x1 - x0, 0.34, MID, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.16667)
    text(s, x0, YP, x1 - x0, 0.34, nm, size=11.5, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
         anchor=MSO_ANCHOR.MIDDLE)
line(s, centers[0], 1.75, centers[-1], 1.75, color=LGREY)
for c in centers:
    line(s, c, 1.75, c, YP, color=LGREY)
YL0, DY = 2.97, 0.205
for c in cols:
    x = xs[c]
    det = c in ("1.1", "2.1")
    f, tc = (DK, WHITE) if det else (LT, TXT)
    line(s, x + W8 / 2, YP + 0.34, x + W8 / 2, YI, color=LGREY)
    box(s, x, YI, W8, 0.5, f, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.12)
    code, sub = heads[c]
    text(s, x + 0.03, YI + 0.02, W8 - 0.06, 0.46, [[(f"{c}  {code}", {"bold": True, "size": 11})], sub],
         size=9.5, color=tc, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    for k, (wid, nm, kind) in enumerate(leaves[c]):
        y = YL0 + k * DY
        if kind in (MS, "booking_ms"):
            col = OR if kind == "booking_ms" else DK
            box(s, x + 0.01, y + 0.05, 0.11, 0.11, col, shape=MSO_SHAPE.DIAMOND)
            text(s, x + 0.15, y, W8 - 0.15, DY, [[(nm, {"bold": True, "italic": True})]], size=9,
                 color=TXT, anchor=MSO_ANCHOR.MIDDLE)
        else:
            box(s, x + 0.02, y + 0.06, 0.09, 0.09, MARK[kind])
            assert tw(wid + " ", 8) + tw(nm, 9) < W8 - 0.19, (wid, nm, tw(wid + " ", 8) + tw(nm, 9))
            text(s, x + 0.15, y, W8 - 0.15, DY, [[(wid + " ", {"color": LGREY, "size": 8}), (nm, {})]],
                 size=9, color=TXT, anchor=MSO_ANCHOR.MIDDLE)
# legenda
YLEG = 5.72
leg = [("box", DK, "Planned in detail now"), ("box", LT, "Planning packages, detailed later"),
       ("sq", MID, "Management and integration"), ("sq", BORDER, "Technical work"),
       ("sq", OR, "Booking block"), ("sq", NEWS, "News and sponsors block"),
       ("dia", DK, "Milestone")]
x = 0.5
for kind, col, t in leg:
    if kind == "box":
        box(s, x, YLEG + 0.03, 0.26, 0.16, col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.2)
        x += 0.32
    elif kind == "sq":
        box(s, x, YLEG + 0.06, 0.1, 0.1, col)
        x += 0.16
    else:
        box(s, x, YLEG + 0.05, 0.12, 0.12, col, shape=MSO_SHAPE.DIAMOND)
        x += 0.18
    w = tw(t, 10) + 0.08
    text(s, x, YLEG, w, 0.22, t, size=10, color=GREY, anchor=MSO_ANCHOR.MIDDLE)
    x += w + 0.12
# due riquadri
for x0, lead, body in [
    (0.5, "Decision [[DEC-A4]].",
     "We give management and integration their own work packages: 11 for management with 1,408 hours (11% of the effort) and one integration package per release with 15.5 PM, more than the 11.1 PM of diseconomy of scale in Task 2. We add no hours."),
    (6.667, "Decision [[DEC-A6]].",
     "We keep the optional blocks in separate packages of E1 and C3. Booking takes 175 hours and news and sponsors 394. We still quote €10k and €32k to the client, because the block costs of Task 2 also cover management, tests and integration.")]:
    box(s, x0, 6.05, 6.166, 0.9, PALE)
    text(s, x0 + 0.15, 6.1, 5.87, 0.8, [[(lead + " ", {"bold": True}), (body, {})]], size=10.5,
         anchor=MSO_ANCHOR.MIDDLE)

# ============================ SLIDE 5: A5, A8 ================================
s = new_slide("Work packages are planned in detail only when they are about to start")
for i, (num, cap, col) in enumerate([
        ("158", "work packages at least, if all 12,601 hours were cut into pieces of 80 hours today", LGREY),
        ("55", "work packages in our WBS, 24 planned in detail and 31 planning packages", DK)]):
    x = 0.5 + i * 3.45
    box(s, x, 1.35, 3.25, 1.35, PALE if i == 0 else PEACH)
    text(s, x + 0.2, 1.42, 2.85, 0.62, num, size=34, color=col if i == 0 else OR, bold=True)
    text(s, x + 0.2, 2.02, 2.85, 0.62, cap, size=11.5, color=TXT)
label(s, 0.5, 2.92, 6.7, "Reporting period options compared over the 17.7 months")
rows = [["Status meeting", "Meetings", "Hours", "Share of management", "Longest package", "Detailed packages"],
        ["Every week", "71", "332", "24%", "5 days", "40"],
        ["Every two weeks", "35", "166", "12%", "10 days", "22"],
        ["Every month", "18", "83", "6%", "20 days", "22"]]
table(s, 0.5, 3.24, [1.5, 0.9, 0.75, 1.3, 1.15, 1.1], rows, size=11.5, header_size=10.5, row_h=0.33,
      fills={2: PEACH}, align_right=(1, 2, 3, 4, 5), styles={(2, c): {"bold": True} for c in range(6)})
text(s, 0.5, 4.62, 6.7, 0.75,
     "Each meeting lasts one hour with the 4.7 people of the average team. The detailed packages exclude management. With monthly meetings a late package could stay unnoticed for four weeks.",
     size=11, color=GREY)
label(s, 7.6, 1.30, 5.23, "When each part of the plan is detailed")
flow = [("Now", "Inception and E1", DK, WHITE, "24 work packages from 8 to 135 hours, none longer than 10 working days", TXT, False),
        ("End of E1", "E2", MID, WHITE, "Detailed once the front-end framework is chosen", TXT, False),
        ("LCA", "Construction", OR, WHITE, "Detailed with the architecture and the Post-Architecture re-estimate", OR, True),
        ("IOC", "Transition", LT, TXT, "Detailed once the beta release is known", TXT, False)]
for i, (when, what, f, tc, expl, ec, eb) in enumerate(flow):
    y = 1.68 + i * 0.95
    box(s, 7.6, y, 1.95, 0.72, f, shape=MSO_SHAPE.ROUNDED_RECTANGLE, adj=0.09412)
    text(s, 7.6, y, 1.95, 0.72, [[(when, {"bold": True})], what], size=12, color=tc,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, 9.72, y, 3.11, 0.72, expl, size=11.5, color=ec, bold=eb, anchor=MSO_ANCHOR.MIDDLE)
    if i < 3:
        line(s, 8.575, y + 0.73, 8.575, y + 0.94, color=LGREY, arrow=True)
keybox(s, 5.55, 0.95, "Decisions [[DEC-A5]] and [[DEC-A8]].",
       "We hold status meetings every two weeks, so a one-person package lasts at most 10 days × 7.6 hours = 76 hours, within the 80 of the 8/80 rule. A planning package never runs as it is. Until we detail it, it carries estimate, resources and budget. In Construction we measure progress as the share of Task 1 processes completed.")

# ============================ APPENDICE ======================================
with open(WBS, encoding="utf-8") as f:
    opz = {r["wbs_id"]: r["opzionale"] for r in csv.DictReader(f)}
with open(DESCR, encoding="utf-8") as f:
    descr = list(csv.DictReader(f))
idx = {r["wbs_id"]: i for i, r in enumerate(descr)}
app = [("1.1.1", "2.1.2", "Inception agrees the objectives and E1 sets up the environment",
        "Iteration I1 and the start of E1, planned in detail"),
       ("2.1.3", "2.1.13", "E1 baselines the requirements and chooses the front-end framework",
        "Iteration E1, planned in detail"),
       ("2.1.14", "2.2.6", "E1 tests the provider interfaces and E2 builds the architecture",
        "End of E1 in detail and start of E2 as planning packages"),
       ("2.2.7", "3.2.3", "LCA approves the architecture and C1 builds the base modules",
        "End of E2, iteration C1 and start of C2, planning packages"),
       ("3.2.4", "3.3.9", "C2 and C3 complete the modules and keep the optional blocks apart",
        "End of C2 and iteration C3, planning packages"),
       ("4.1.1", "4.2.5", "The Transition installs the product, runs the pilot and releases it",
        "Iterations T1 and T2, planning packages")]
NAPP = len(app)
for n, (a, b, title, ttl) in enumerate(app, 1):
    s = new_slide(title)
    text(s, 0.5, 0.06, 5.0, 0.28, [[("Appendix", {"bold": True, "color": OR}),
                                    (f"   task descriptions {n} of {NAPP}", {"color": LGREY})]], size=11,
         anchor=MSO_ANCHOR.MIDDLE)
    sel = descr[idx[a]: idx[b] + 1]
    label(s, 0.5, 1.22, 8.5, ttl)
    presenti = {opz[r["wbs_id"]] for r in sel}
    if presenti - {"core"}:
        x = 9.2
        for col, t in [(c, t) for k, c, t in (("booking", OR, "Booking block"), ("news", NEWS, "News and sponsors block")) if k in presenti]:
            box(s, x, 1.31, 0.12, 0.12, col)
            text(s, x + 0.18, 1.22, tw(t, 10) + 0.1, 0.3, t, size=10, color=GREY,
                 anchor=MSO_ANCHOR.MIDDLE)
            x += tw(t, 10) + 0.5
    rows = [["ID", "Work package", "Deliverable", "Completion criterion", "Effort PM", "Days",
             "Predecessors", "Resources"]]
    styles = {}
    for k, r in enumerate(sel, 1):
        ms = r["effort_pm"] == "0" and r["durata_gg"] == "0"
        rows.append([r["wbs_id"], r["nome"], r["deliverable"], r["criterio_completamento"],
                     r["effort_pm"], r["durata_gg"], r["predecessori"], r["risorse"]])
        o = opz[r["wbs_id"]]
        if o != "core":
            styles[(k, 0)] = {"fill": OR if o == "booking" else NEWS, "bold": True,
                              "color": WHITE if o == "booking" else TXT}
        if ms:
            for c in range(1, 8):
                styles[(k, c)] = {"italic": True}
    table(s, 0.5, 1.55, [0.66, 2.4, 3.15, 2.55, 0.62, 0.55, 1.25, 1.153], rows, size=10, row_h=0.36,
          align_right=(4, 5), styles=styles, mt=0.02)

prs.save(OUT)
print("salvato", OUT, len(prs.slides), "slide")
