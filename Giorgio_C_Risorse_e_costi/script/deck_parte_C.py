#!/usr/bin/env python3
"""Costruisce slide/parte_C.pptx (parte C, slide 11-15) dal template comune.
Uso, dalla cartella principale della repo:
    python Giorgio_C_Risorse_e_costi/script/deck_parte_C.py comune/template_task3.pptx Giorgio_C_Risorse_e_costi/dati Giorgio_C_Risorse_e_costi/slide/parte_C.pptx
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

TPL, DATI, OUT = sys.argv[1:4]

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



import collections
from datetime import date as _date
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION
from pptx.enum.dml import MSO_LINE_DASH_STYLE


def rd(name):
    with open(f"{DATI}/{name}", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def fmt(x, d=0):
    return f"{x:,.{d}f}"


CAP = 50.92 / 7.6          # 6.7 persone equivalenti
liv = rd("piano_livellato.csv")
mil = rd("milestones.csv")
bud = rd("budget_mensile.csv")
npd = rd("non_personnel_monthly_detail.csv")


def weekly(rows):
    """carico medio settimanale in persone equivalenti, settimane dal lunedi'"""
    day = collections.defaultdict(float)
    dates = {}
    for r in rows:
        d = int(r["workday"])
        day[d] += float(r["hours"])
        dates[d] = r["date"]
    wk = collections.OrderedDict()
    for d in sorted(day):
        y, m, dd = map(int, dates[d].split("-"))
        iso = _date(y, m, dd).isocalendar()
        k = (iso[0], iso[1])
        wk.setdefault(k, [_date(y, m, dd), 0.0, 0])
        wk[k][1] += day[d]
        wk[k][2] += 1
    return [(v[0], v[1] / (7.6 * v[2])) for v in wk.values()], day


ini_rows = rd("initial_daily_resource_load.csv")
base_rows = rd("daily_resource_load.csv")
w_ini, d_ini = weekly(ini_rows)
w_base, d_base = weekly(base_rows)
peak_ini = max(d_ini.values()) / 7.6
peak_base = max(d_base.values()) / 7.6
excess = collections.defaultdict(float)
overdays = collections.defaultdict(int)
for r in ini_rows:
    e = float(r["excess_hours"])
    excess[r["id_risorsa"]] += e
    if e > 1e-9:
        overdays[r["id_risorsa"]] += 1
EXC = sum(excess.values())
assert abs(EXC - 2419.33) < 0.5 and abs(peak_ini - 17.26) < 0.05 and abs(peak_base - 6.7) < 0.01

# profilo per fase della baseline
PH = {"Inception": (1, 38), "Elaboration": (39, 121), "Construction": (122, 300), "Transition": (301, 340)}
prof_base = {k: sum(d_base[d] for d in range(a, b + 1)) / (7.6 * (b - a + 1)) for k, (a, b) in PH.items()}
prof_t2 = {"Inception": 2.4, "Elaboration": 3.2, "Construction": 6.0, "Transition": 4.8}

pers = sum(float(r["personale_eur"]) for r in bud)
altri = sum(float(r["altri_costi_eur"]) for r in bud)
BAC = float(bud[-1]["cumulato_eur"])
assert abs(pers + altri - BAC) < 1 and abs(BAC - 418770.17) < 1

TYPE = {"Test/staging server": "U", "Test/staging database": "U", "Production server": "U",
        "Production database": "U", "Object storage": "U", "Transactional email": "U",
        "Payment provider fees": "E", "Domain name": "E", "Existing development tools": "E",
        "Team training subscriptions": "E", "Elaboration travel": "E", "Construction travel": "E",
        "Transition travel": "E"}
by_item = collections.defaultdict(float)
for r in npd:
    if r["amount_eur"]:
        by_item[r["item"]] += float(r["amount_eur"])
unl = sum(v for k, v in by_item.items() if TYPE[k] == "U")
eco = sum(v for k, v in by_item.items() if TYPE[k] == "E")
assert abs(unl + eco - altri) < 0.5


def mon(d):
    return d.strftime("%b %y")


def style_chart(ch, size=10):
    ch.font.size = Pt(size)
    ch.font.name = "Calibri"
    ch.font.color.rgb = rgb(GREY)


def tick_skip(axis, n):
    """tickLblSkip e tickMarkSkip vanno prima di noMultiLvlLbl, altrimenti PowerPoint li ignora"""
    ax = axis._element
    nm = ax.find(qn("c:noMultiLvlLbl"))
    for tag in ("c:tickLblSkip", "c:tickMarkSkip"):
        el = ax.find(qn(tag))
        if el is not None:
            ax.remove(el)
        el = etree.Element(qn(tag))
        el.set("val", str(n))
        if nm is not None:
            nm.addprevious(el)
        else:
            ax.append(el)


def load_chart(slide, x, y, w, h, series, ymax=18):
    """series: lista (nome, [(data, valore)], colore, larghezza, tratteggio)"""
    n = max(len(s[1]) for s in series)
    longest = max(series, key=lambda s: len(s[1]))[1]
    cd = CategoryChartData()
    cd.categories = [mon(d) for d, _ in longest]
    for nm, pts, *_ in series:
        vals = [round(v, 2) for _, v in pts] + [None] * (n - len(pts))
        cd.add_series(nm, vals)
    gf = slide.shapes.add_chart(XL_CHART_TYPE.LINE, Inches(x), Inches(y), Inches(w), Inches(h), cd)
    ch = gf.chart
    style_chart(ch)
    ch.has_legend = True
    ch.legend.position = XL_LEGEND_POSITION.TOP
    ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(10.5)
    va = ch.value_axis
    va.maximum_scale = ymax
    va.minimum_scale = 0
    va.major_unit = 2 if ymax <= 10 else 4
    va.has_major_gridlines = True
    va.major_gridlines.format.line.color.rgb = rgb("E3E8E5")
    va.format.line.color.rgb = rgb("FFFFFF")
    va.tick_labels.font.size = Pt(10)
    ca = ch.category_axis
    ca.tick_labels.font.size = Pt(10)
    ca.format.line.color.rgb = rgb(BORDER)
    tick_skip(ca, 13)
    ca.tick_labels.offset = 50
    for s, (nm, pts, col, wd, dash) in zip(ch.plots[0].series, series):
        s.smooth = False
        s.marker.style = None
        from pptx.enum.chart import XL_MARKER_STYLE
        s.marker.style = XL_MARKER_STYLE.NONE
        s.format.line.color.rgb = rgb(col)
        s.format.line.width = Pt(wd)
        if dash:
            s.format.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    return ch


# ============================ SLIDE 11: risorse ===============================
s = new_slide("Seven people stay from start to finish, all at €32.89 an hour")
badge(s, 5, "Resources")
label(s, 0.5, 1.30, 7.3, "Limited resources: the team, its availability and what each person can do")
rows = [["Role", "People", "Availability", "Hours a day", "Main work", "Can also do"],
        ["Project manager", "1", "70%", "5.32", "Management and control", "Nothing else"],
        ["Architect / analyst", "2", "100%", "7.6 each", "Requirements, architecture", "Development"],
        ["Developer", "3", "100%", "7.6 each", "Development", "Analysis, tests"],
        ["Tester", "1", "100%", "7.6", "Tests, acceptance", "Nothing else"],
        ["Team", "7", "6.7 FTE", "50.92", "Rate for all: €5,000 / 152 h = €32.89 an hour", ""]]
st = {(5, c): {"bold": True} for c in range(6)}
table(s, 0.5, 1.62, [1.55, 0.65, 0.95, 0.95, 1.95, 1.25], rows, size=11, header_size=11, row_h=0.32,
      fills={5: PEACH}, align_right=(1, 2, 3), styles=st)
tbl = s.shapes[-1].table
c = tbl.cell(5, 4)
c.merge(tbl.cell(5, 5))
label(s, 0.5, 3.95, 7.3, "The other two resource types, which never cause allocation conflicts")
for i, (h, b) in enumerate([
        ("Unlimited availability, €" + fmt(unl), "Test, staging and production servers and databases, document storage, email. Bought in the quantity needed, month by month."),
        ("Economic resources, €" + fmt(eco), "Trips to the association, framework training, payment fees, the domain. Each one is just a cost on a date.")]):
    x = 0.5 + i * 3.7
    box(s, x, 4.27, 3.55, 1.08, PALE)
    text(s, x + 0.15, 4.32, 3.25, 1.02, [[(h, {"bold": True, "color": DK})], b], size=11.5, space_after=3)
label(s, 8.15, 1.30, 4.68, "Average people at work per phase")
cd = CategoryChartData()
cd.categories = list(PH)
cd.add_series("Task 2 profile", [prof_t2[k] for k in PH])
cd.add_series("Baseline plan", [round(prof_base[k], 1) for k in PH])
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(8.1), Inches(1.6), Inches(4.75), Inches(3.4), cd)
ch = gf.chart
style_chart(ch)
ch.has_legend = True
ch.legend.position = XL_LEGEND_POSITION.TOP
ch.legend.include_in_layout = False
ch.legend.font.size = Pt(10.5)
va = ch.value_axis
va.maximum_scale, va.minimum_scale, va.major_unit = 7, 0, 1
va.major_gridlines.format.line.color.rgb = rgb("E3E8E5")
va.format.line.color.rgb = rgb("FFFFFF")
ch.category_axis.format.line.color.rgb = rgb(BORDER)
ch.category_axis.tick_labels.font.size = Pt(10)
pl = ch.plots[0]
pl.gap_width = 60
pl.has_data_labels = True
pl.data_labels.number_format = "0.0"
pl.data_labels.number_format_is_linked = False
pl.data_labels.font.size = Pt(10)
for srs, col in zip(pl.series, [LT, DK]):
    srs.format.fill.solid()
    srs.format.fill.fore_color.rgb = rgb(col)
text(s, 8.15, 5.02, 4.68, 0.3, "The team has 6.7 FTE in every phase. Only Construction uses nearly all of it.",
     size=10.5, color=GREY)
keybox(s, 5.5, 1.42, "Decisions [[DEC-C1]] to [[DEC-C4]].",
       "We keep one rate, the Task 2 cost per person-month, so personnel costs €414,510 as in Task 2. "
       "We allocate hours per role and per person with a daily share that can change over time, the most flexible criterion. "
       "Nobody joins or leaves halfway: the people who write the requirements in Inception build them in Construction, so no learning curve hits the busiest phase. "
       "The price is low use in the light phases, 33% in Inception and 63% in Transition.")

# ============================ SLIDE 12: sovraccarico ==========================
s = new_slide("The initial plan would need 17 people at its peak, against 6.7 available")
for i, (num, cap) in enumerate([(f"{peak_ini:.1f}", "people needed on the busiest day, with a team of 6.7"),
                                (fmt(EXC), "hours of work above what the seven people can give"),
                                (fmt(sum(overdays.values())), "person-days overloaded, and all seven people are hit")]):
    x = 0.5 + i * 2.55
    box(s, x, 1.35, 2.4, 1.2, PEACH if i == 0 else PALE)
    text(s, x + 0.15, 1.4, 2.1, 0.55, num, size=28, color=OR if i == 0 else DK, bold=True)
    text(s, x + 0.15, 1.95, 2.1, 0.55, cap, size=11, color=TXT)
label(s, 0.5, 2.75, 7.6, "Average daily load of the initial plan per week, against the team")
load_chart(s, 0.45, 3.0, 7.75, 3.0,
           [("Initial plan, 314 days", w_ini, OR, 2.25, False),
            ("Team available, 6.7 FTE", [(d, CAP) for d, _ in w_ini], DK, 1.75, True)], ymax=16)
label(s, 8.5, 1.30, 4.33, "Where the overload falls, person by person")
names = {"PM01": "Project manager", "ARC01": "Architect 1", "ARC02": "Architect 2", "DEV01": "Developer 1",
         "DEV02": "Developer 2", "DEV03": "Developer 3", "TST01": "Tester"}
rows = [["Person", "Days over", "Hours over"]]
for p in names:
    rows.append([names[p], str(overdays[p]), fmt(excess[p])])
rows.append(["Team", fmt(sum(overdays.values())), fmt(EXC)])
table(s, 8.5, 1.62, [2.03, 1.1, 1.2], rows, size=11.5, header_size=11, row_h=0.33, fills={8: PEACH},
      align_right=(1, 2), styles={(8, c): {"bold": True} for c in range(3)})
text(s, 8.5, 4.7, 4.33, 1.3,
     "Each work package spreads its hours evenly over its dates in the initial plan, on the people of its roles. "
     "We count the load per person and per day: a weekly or phase average would hide days at 200% next to idle days.",
     size=11, color=GREY)
keybox(s, 6.2, 0.75, "Result.",
       "The initial plan cannot run with the team of the kickoff. The overload is not a single peak but spreads over the whole plan, so it needs leveling, not one fix.")

# ============================ SLIDE 13: livellamento ==========================
s = new_slide("Reassigning and splitting the work removes every overload in 340 days")
label(s, 0.5, 1.30, 6.6, "Leveling methods, in the order we considered them")
OK, NO = [("Used", {"bold": True, "color": DK})], [("Not used", {"color": GREY})]
rows = [["Method", "", "Why, and what it gives"],
        ["Add people", NO, "With specialist roles, 8 people take 423 days (€472k), 9 people 410 days (€481k)"],
        ["Overtime", NO, "A plan that starts in overtime has no margin left"],
        ["Each person in own role", NO, "With specialist roles and 7 people, leveling takes 471 days and misses the season"],
        ["Reassign work", OK, "To a second skill: architects develop, developers analyse and test, 3,148 h"],
        ["Split work", OK, "Up to 4 people on one package, with no new codes and no pauses"],
        ["Non-uniform allocation", OK, "A person's daily hours on a package change over time"],
        ["Delay within the slack", OK, "16 packages start later than their earliest date"],
        ["Postpone an optional block", NO, "Not needed, the season is met"]]
table(s, 0.5, 1.62, [2.0, 0.8, 4.0], rows, size=10.5, header_size=10.5, row_h=0.33, bold_cols=(0,),
      fills={4: PEACH, 5: PEACH, 6: PEACH, 7: PEACH})
label(s, 7.4, 1.30, 5.43, "Average daily load per week, before and after leveling")
load_chart(s, 7.35, 1.55, 5.55, 3.25,
           [("Initial plan", w_ini, LGREY, 1.5, False),
            ("Baseline", w_base, OR, 2.25, False),
            ("Team, 6.7 FTE", [(d, CAP) for d, _ in w_base], DK, 1.5, True)], ymax=16)
text(s, 7.4, 4.9, 5.43, 0.5,
     "After leveling nobody works more than 7.6 hours a day and the project manager stays within 5.32.",
     size=11, color=GREY)
keybox(s, 5.68, 1.27, "Decisions [[DEC-C5]] and [[DEC-C6]].",
       "We keep all 110 dependencies. Construction needs about 6 people and we have 3 developers, so the architects develop too, 58% of their hours. "
       "At least 60% of design, 65% of development and 40% of tests stay with the specialists, and acceptance stays with the tester. "
       "We assume equal productivity on delegated tasks and no extra coordination cost up to 4 people. With higher specialist shares the plan takes 364 days, still in time.")

# ============================ SLIDE 14: baseline ==============================
s = new_slide("The baseline reaches PRR on 23 June 2028, 39 days before the season")
label(s, 0.5, 1.30, 7.35, "The baseline in the planning tool: Construction by work package, other phases closed")
import os as _os
_img = _os.path.join(_os.path.dirname(DATI.rstrip("/")), "figure", "gantt_baseline_projectlibre.png")
from PIL import Image as _Im
_iw, _ih = _Im.open(_img).size
pic = s.shapes.add_picture(_img, Inches(0.5), Inches(1.6), width=Inches(7.35))
pic.line.color.rgb = rgb(BORDER)
pic.line.width = Pt(0.75)
text(s, 0.5, 1.6 + 7.35 * _ih / _iw + 0.02, 7.35, 0.25,
     "Exported from ProjectLibre, an open-source alternative to MS Project. Red: critical work packages. Diamonds: milestones.",
     size=10, color=GREY)
label(s, 8.15, 1.30, 4.68, "What changed after resource allocation")
rows = [["", "Initial plan", "Baseline"],
        ["Duration", "314 days", "340 days"],
        ["PRR", "17 May 2028", "23 Jun 2028"],
        ["Overload", fmt(EXC) + " h", "0 h"],
        ["Busiest day", f"{peak_ini:.1f} FTE needed", "6.7 FTE, whole team"]]
table(s, 8.15, 1.62, [1.3, 1.69, 1.69], rows, size=11.5, header_size=11, row_h=0.31, bold_cols=(0,),
      styles={(r, 2): {"bold": True, "color": OR} for r in range(1, 5)})
label(s, 8.15, 3.27, 4.68, "Milestones before and after leveling")


def dmy(t):
    y, m, d = map(int, t.split("-"))
    return _date(y, m, d).strftime("%-d %b %Y")


short = {"1.1.9": "LCO", "2.1.10": "Framework chosen", "2.1.13": "Booking credentials", "2.2.9": "LCA",
         "3.1.5": "Alpha 1", "3.2.5": "Alpha 2", "3.3.9": "IOC", "4.2.5": "PRR"}
rows = [["Milestone", "Initial", "Baseline", "Days later"]]
for m in mil:
    rows.append([short[m["wbs_id"]], dmy(m["initial_date"]), dmy(m["leveled_date"]), m["difference_days"]])
table(s, 8.15, 3.57, [1.6, 1.12, 1.12, 0.84], rows, size=10.5, header_size=10.5, row_h=0.205,
      align_right=(3,), styles={(r, 0): {"bold": True} for r in (1, 4, 7, 8)}, mt=0.01)
keybox(s, 5.9, 1.05, "Decision [[DEC-C5]].",
       "This plan is the baseline for measuring progress and cost. The Task 2 start date holds, and the 39 days before the season go to the risk plan of Task 4. "
       "Elaboration and Construction take 92% of the COCOMO II nominal schedule, which rounds to a Nominal SCED, so the Task 2 effort holds. "
       "In the tool almost every Construction package is critical: after leveling the people fix the dates as much as the dependencies, so no package can slip without pushing another.")

# ============================ SLIDE 15: budget ================================
s = new_slide("The budget at completion is €418,770, 99% of it for the team")
badge(s, 6, "Budget")
label(s, 0.5, 1.30, 7.3, "Planned cost per month, cumulated: the cost baseline")
cd = CategoryChartData()
months = [_date(int(r["mese"][:4]), int(r["mese"][5:]), 1) for r in bud]
cd.categories = [d.strftime("%b %y") if d.month % 3 == 2 else " " * (i % 7 + 1) for i, d in enumerate(months)]
cd.add_series("Cumulated planned cost, € thousand", [round(float(r["cumulato_eur"]) / 1000, 1) for r in bud])
gf = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, Inches(0.45), Inches(1.6), Inches(7.45), Inches(3.6), cd)
ch = gf.chart
style_chart(ch)
ch.has_legend = False
ch.has_title = False
va = ch.value_axis
va.maximum_scale, va.minimum_scale, va.major_unit = 450, 0, 50
va.major_gridlines.format.line.color.rgb = rgb("E3E8E5")
va.format.line.color.rgb = rgb("FFFFFF")
va.has_title = True
va.axis_title.text_frame.text = "€ thousand"
va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(10)
va.axis_title.text_frame.paragraphs[0].runs[0].font.bold = False
ch.category_axis.format.line.color.rgb = rgb(BORDER)
ch.category_axis.tick_labels.font.size = Pt(10)
tick_skip(ch.category_axis, 1)
srs = ch.plots[0].series[0]
srs.smooth = False
srs.format.line.color.rgb = rgb(DK)
srs.format.line.width = Pt(2.25)
from pptx.enum.chart import XL_MARKER_STYLE, XL_LABEL_POSITION
srs.marker.style = XL_MARKER_STYLE.CIRCLE
srs.marker.size = 5
srs.marker.format.fill.solid()
srs.marker.format.fill.fore_color.rgb = rgb(DK)
srs.marker.format.line.color.rgb = rgb(DK)
pt = srs.points[len(bud) - 1]
pt.data_label.has_text_frame = True
pt.data_label.text_frame.text = "BAC €418.8k"
pt.data_label.position = XL_LABEL_POSITION.ABOVE
pt.data_label.text_frame.paragraphs[0].runs[0].font.size = Pt(11)
pt.data_label.text_frame.paragraphs[0].runs[0].font.bold = True
pt.data_label.text_frame.paragraphs[0].runs[0].font.color.rgb = rgb(OR)
peak = max(bud, key=lambda r: float(r["totale_eur"]))
text(s, 0.5, 5.2, 7.3, 0.3,
     f"The costliest month is {_date(int(peak['mese'][:4]), int(peak['mese'][5:]), 1).strftime('%B %Y')}, with €{float(peak['totale_eur'])/1000:.1f}k, in the middle of Construction.",
     size=10.5, color=GREY)
label(s, 8.15, 1.30, 4.68, "What the budget at completion contains")
rows = [["Item", "€"],
        ["Team, 12,601 h × €32.89", fmt(pers)],
        ["Unlimited resources", fmt(unl)],
        ["Economic resources", fmt(eco)],
        ["Budget at completion", fmt(BAC)],
        ["Overhead and tools", "in the rate"],
        ["Risk reserve", "Task 4"],
        ["Booking service fee", "excluded"]]
table(s, 8.15, 1.62, [3.1, 1.58], rows, size=11.5, header_size=11, row_h=0.34, fills={4: PEACH},
      align_right=(1,), styles={**{(4, c): {"bold": True} for c in range(2)},
                                **{(r, c): {"color": GREY} for r in (5, 6, 7) for c in range(2)}})
text(s, 8.15, 4.45, 4.68, 0.8,
     f"Personnel is €{pers:,.0f}, as in Task 2 within the rounding of the WBS. The servers follow the baseline dates, so they cost €85 less than in the initial plan.",
     size=10.5, color=GREY)
keybox(s, 5.68, 1.27, "Decisions [[DEC-C7]] to [[DEC-C9]].",
       "Every non-personnel item keeps its source and is placed in the months of the baseline. Overhead and the tools we already own are inside the factor 1.7 of the Task 2 rate, so we do not count them twice. "
       "The risk reserve stays out of this baseline: Task 4 sizes it from the risk analysis. A price we do not know yet, such as the booking service fee, is shown as excluded, not as free.")

prs.save(OUT)
print("salvato", OUT, len(prs.slides), "slide")
