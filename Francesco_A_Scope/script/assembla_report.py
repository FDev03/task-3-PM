#!/usr/bin/env python3
"""Monta il report del Task 3 (.docx) dai paragrafi delle tre parti.

Uso: python Francesco_A_Scope/script/assembla_report.py [output.docx]

- Parte dal report consegnato del Task 2, così stili, pagina, intestazione e piè di pagina
  sono gli stessi: si svuota il corpo e si riscrive.
- Slide 1-16: titolo e paragrafi da */report/slide_NN.md.
- Decisioni: come nel deck, senza numero. "(decision [[DEC-A4]])" diventa un "Decision."
  in grassetto all'inizio della frase che la contiene.
- Appendice A: descrizioni dei task da Francesco_A_Scope/dati/descrizioni_task.csv
  (generato da `python comune/controlli.py --genera-descrizioni`), a gruppi come nel testo.
- Appendice B: i due Gantt esportati da ProjectLibre.
Prima: python comune/controlli.py --genera-descrizioni
"""
import copy
import csv
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Emu, Pt, RGBColor, Twips

ROOT = Path(__file__).resolve().parents[2]
TPL = ROOT / "00_consegnati" / "Task2" / "Task2_Effort_estimation_report.docx"
PARTI = [ROOT / "Francesco_A_Scope", ROOT / "Marco_B_Time", ROOT / "Giorgio_C_Risorse_e_costi"]
DESCR = ROOT / "Francesco_A_Scope" / "dati" / "descrizioni_task.csv"
WBS = ROOT / "Francesco_A_Scope" / "dati" / "wbs.csv"
APP_A = ROOT / "Francesco_A_Scope" / "report" / "appendice_descrizioni.md"
GANTT_INI = ROOT / "Marco_B_Time" / "figure" / "gantt_initial_projectlibre.png"
GANTT_BAS = ROOT / "Giorgio_C_Risorse_e_costi" / "figure" / "gantt_baseline_projectlibre.png"

DK, MID, OR, NEWS, GREY, PALE, BORDER = "12372A", "4E7D63", "C55A11", "F4B183", "595959", "F3F6F4", "C9D3CD"
# Gruppi dell'appendice A, nello stesso ordine dei titoli di appendice_descrizioni.md
GRUPPI = [("1.1.1", "2.1.2"), ("2.1.3", "2.1.13"), ("2.1.14", "2.2.6"),
          ("2.2.7", "3.2.3"), ("3.2.4", "3.3.9"), ("4.1.1", "4.2.5")]

APP_B_TITOLO = "Appendix B. The initial plan and the baseline in the planning tool"
APP_B_TESTO = [
    "We loaded both plans into ProjectLibre, an open-source alternative to MS Project, from the same files "
    "used for the slides. Figure B1 is the initial plan, with the dependencies and durations of slides 6 to 9 "
    "and no resource limits. Figure B2 is the baseline after resource allocation and leveling, the plan of "
    "slides 13 and 14. In both, Inception, Elaboration and Transition are closed and Construction is open by "
    "work package. Red bars are critical work packages, blue bars have slack and diamonds are milestones.",
    "The tool accepts only one link between two work packages, so the four pairs that our network links with "
    "both start-to-start and finish-to-finish (3.1.2 and 3.1.4, 3.2.2 and 3.2.4, 3.3.2 and 3.3.6, 4.1.2 and "
    "4.1.3) keep one of the two links. The dates do not change and are the same as in the slides. In the "
    "baseline the tool marks almost every Construction package as critical: after leveling a package starts "
    "when its people are free, not only when its predecessors end, so no package can slip without pushing "
    "another. The critical path of the dependency network is the one given in slide 16.",
]
FIGURE = [(GANTT_INI, "Figure B1. Initial plan, before resource allocation: PRR on 17 May 2028, after 314 working days."),
          (GANTT_BAS, "Figure B2. Baseline after leveling: PRR on 23 June 2028, after 340 working days.")]


# ---------------------------------------------------------------- testo
def decisioni(par):
    """'Frase (decision [[DEC-A4]]). Altra.' -> [('Decision. ', bold), ('Frase. Altra.', normale)]."""
    pezzi, pos = [], 0
    for m in re.finditer(r" ?\(decision \[\[DEC-[ABC]\d+\]\]\)", par):
        # inizio della frase che contiene il rimando
        inizio = par.rfind(". ", pos, m.start())
        inizio = pos if inizio < pos else inizio + 2
        if inizio > pos:
            pezzi.append((par[pos:inizio], False))
        pezzi.append(("Decision. ", True))
        pezzi.append((par[inizio:m.start()], False))
        pos = m.end()
    pezzi.append((par[pos:], False))
    out = [(t, b) for t, b in pezzi if t]
    testo = "".join(t for t, _ in out)
    if "[[" in testo:
        raise ValueError(f"segnaposto rimasto: {testo[:80]}")
    return out


def leggi_md(p):
    righe = p.read_text(encoding="utf-8").split("\n")
    titolo = righe[0].lstrip("# ").strip()
    blocchi, cur = [], []
    for r in righe[1:]:
        if r.strip():
            cur.append(r.strip())
        elif cur:
            blocchi.append(" ".join(cur))
            cur = []
    if cur:
        blocchi.append(" ".join(cur))
    return titolo, blocchi


# ---------------------------------------------------------------- docx
def svuota(doc):
    body = doc.element.body
    for el in list(body):
        if el.tag != qn("w:sectPr"):
            body.remove(el)


def run(p, testo, bold=False, italic=False, size=None, color=None, font=None):
    r = p.add_run(testo)
    r.bold, r.italic = bold or None, italic or None
    if size:
        r.font.size = Pt(size)
    if color:
        r.font.color.rgb = RGBColor.from_string(color)
    if font:
        r.font.name = font
        r._element.rPr.rFonts.set(qn("w:eastAsia"), font)
        r._element.rPr.rFonts.set(qn("w:cs"), font)
    return r


def corpo(doc, pezzi):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after, pf.line_spacing, pf.alignment = Twips(140), 1.15, WD_ALIGN_PARAGRAPH.JUSTIFY
    for t, b in pezzi:
        run(p, t, bold=b)
    return p


def stile(doc, sid):
    return next(s for s in doc.styles if s.style_id == sid)


def titolo_slide(doc, n, titolo):
    p = doc.add_paragraph(style=stile(doc, "Heading1"))
    p.add_run(f"Slide {n}. ")
    p.add_run(titolo)


def h2(doc, testo):
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before, p.paragraph_format.space_after = Twips(200), Twips(80)
    run(p, testo, bold=True, size=12, color=MID, font="Cambria")


def nuova_sezione_orizzontale(doc):
    s = doc.add_section()
    s.orientation = WD_ORIENT.LANDSCAPE
    s.page_width, s.page_height = Twips(16838), Twips(11906)
    s.left_margin = s.right_margin = Twips(1000)
    s.top_margin, s.bottom_margin = Twips(1100), Twips(1000)
    return s


def ombra(cell, colore):
    tcPr = cell._element.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), colore)
    tcPr.append(sh)


def bordi(tab):
    tblPr = tab._element.tblPr
    b = OxmlElement("w:tblBorders")
    for lato in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{lato}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), "4")
        e.set(qn("w:color"), BORDER)
        b.append(e)
    look = tblPr.find(qn("w:tblLook"))
    lay = tblPr.find(qn("w:tblLayout"))  # messo da autofit = False
    (lay if lay is not None else look).addprevious(b)
    mar = OxmlElement("w:tblCellMar")
    for lato, v in (("top", 25), ("left", 60), ("bottom", 25), ("right", 60)):
        e = OxmlElement(f"w:{lato}")
        e.set(qn("w:w"), str(v))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    look.addprevious(mar)


def riga_flag(row, intestazione=False):
    trPr = row._tr.get_or_add_trPr()
    e = OxmlElement("w:cantSplit")
    trPr.append(e)
    if intestazione:
        trPr.append(OxmlElement("w:tblHeader"))


def cella(c, pezzi, size=8, align=None):
    p = c.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    if align:
        p.alignment = align
    for t, kw in pezzi:
        if t == "\n":
            p = c.add_paragraph()
            p.paragraph_format.space_after = Pt(0)
            continue
        run(p, t, size=kw.pop("size", size), **kw)


LARGHEZZE = [560, 3700, 2560, 2560, 820, 560, 1700, 1378]  # twips, totale 13838
INTEST = ["ID", "Work package and description", "Deliverable", "Completion criterion",
          "Effort (person-months)", "Days", "Predecessors", "Resources"]


def tabella(doc, righe, opz):
    tab = doc.add_table(rows=1, cols=len(INTEST))
    tab.alignment = WD_TABLE_ALIGNMENT.CENTER
    tab.autofit = False
    bordi(tab)
    riga_flag(tab.rows[0], intestazione=True)
    for i, t in enumerate(INTEST):
        c = tab.rows[0].cells[i]
        ombra(c, DK)
        cella(c, [(t, {"bold": True, "color": "FFFFFF"})],
              align=WD_ALIGN_PARAGRAPH.RIGHT if i in (4, 5) else None)
    for r in righe:
        ms = r["effort_pm"] == "0" and r["durata_gg"] == "0"
        row = tab.add_row()
        riga_flag(row)
        cs = row.cells
        o = opz[r["wbs_id"]]
        kid = {"bold": True}
        if o == "booking":
            ombra(cs[0], OR)
            kid["color"] = "FFFFFF"
        elif o == "news":
            ombra(cs[0], NEWS)
        cella(cs[0], [(r["wbs_id"], kid)])
        it = {"italic": ms}
        nome = [(r["nome"], {"bold": True, "italic": ms})]
        if r["descrizione"]:
            nome += [("\n", {}), (r["descrizione"], {"color": GREY, "italic": ms})]
        cella(cs[1], nome)
        cella(cs[2], [(r["deliverable"], dict(it))])
        cella(cs[3], [(r["criterio_completamento"], dict(it))])
        cella(cs[4], [("" if ms else r["effort_pm"], dict(it))], align=WD_ALIGN_PARAGRAPH.RIGHT)
        cella(cs[5], [("" if ms else r["durata_gg"], dict(it))], align=WD_ALIGN_PARAGRAPH.RIGHT)
        cella(cs[6], [(r["predecessori"], dict(it))])
        cella(cs[7], [("" if r["risorse"] == "-" else r["risorse"], dict(it))])
    for row in tab.rows:
        for c, w in zip(row.cells, LARGHEZZE):
            c.width = Twips(w)
    # nel tcPr la larghezza va prima dell'ombreggiatura
    for tc in tab._element.iter(qn("w:tc")):
        tcPr = tc.tcPr
        w = tcPr.find(qn("w:tcW"))
        if w is not None:
            tcPr.remove(w)
            tcPr.insert(0, w)
    # griglia esplicita, come vuole Word
    grid = tab._element.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), LARGHEZZE):
        gc.set(qn("w:w"), str(w))


def main(out):
    doc = Document(TPL)
    svuota(doc)
    # intestazione con il nome del Task 3
    for p in doc.sections[0].header.paragraphs:
        for r in p.runs:
            if "Task 2" in r.text:
                r.text = r.text.replace("Task 2 – Effort estimation", "Task 3 – WBS and planning")

    # frontespizio come nel Task 2
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Twips(60)
    run(p, "Multi-sport association management platform", size=12, color=GREY)
    doc.add_paragraph("Task 3 – WBS and planning", style=stile(doc, "Title"))
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Twips(160)
    run(p, "Description of the slides", size=14, color=DK, font="Cambria")
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Twips(40)
    run(p, "Buglione Marco, Orsini Francesco Pio, Rossi Giorgio", bold=True)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Twips(240)
    run(p, "Software Project Management, Università degli Studi dell'Insubria")

    # slide 1-16
    for n in range(1, 17):
        f = [d / "report" / f"slide_{n:02d}.md" for d in PARTI if (d / "report" / f"slide_{n:02d}.md").exists()]
        if len(f) != 1:
            raise FileNotFoundError(f"slide {n}: trovati {f}")
        titolo, blocchi = leggi_md(f[0])
        titolo = re.sub(r"^Slide \d+\.\s*", "", titolo)
        titolo_slide(doc, n, titolo)
        for b in blocchi:
            corpo(doc, decisioni(b))

    # appendice A
    with WBS.open(encoding="utf-8") as fh:
        opz = {r["wbs_id"]: r["opzionale"] for r in csv.DictReader(fh)}
    with DESCR.open(encoding="utf-8") as fh:
        descr = list(csv.DictReader(fh))
    if any("[[" in v for r in descr for v in r.values()):
        raise ValueError("descrizioni_task.csv ha ancora segnaposto: rilanciare controlli.py --genera-descrizioni")
    idx = {r["wbs_id"]: i for i, r in enumerate(descr)}
    titolo, blocchi = leggi_md(APP_A)
    nuova_sezione_orizzontale(doc)
    doc.add_paragraph("Appendix A. Task descriptions", style=stile(doc, "Heading1"))
    # nell'appendice il rimando alla decisione si toglie: la decisione è già nella slide 4
    corpo(doc, [(re.sub(r" ?\(decision \[\[DEC-[ABC]\d+\]\]\)", "", blocchi[0]), False)])
    testo_md = APP_A.read_text(encoding="utf-8")
    sezioni = re.split(r"^## ", testo_md, flags=re.M)[1:]
    if len(sezioni) != len(GRUPPI):
        raise ValueError("gruppi dell'appendice diversi dai titoli del testo")
    usati = 0
    for (a, b), sez in zip(GRUPPI, sezioni):
        righe_sez = sez.split("\n")
        h2(doc, righe_sez[0].strip())
        par = " ".join(x.strip() for x in righe_sez[1:] if x.strip() and not x.startswith("[[Table"))
        corpo(doc, decisioni(par))
        sel = descr[idx[a]: idx[b] + 1]
        usati += len(sel)
        tabella(doc, sel, opz)
    if usati != len(descr):
        raise ValueError(f"l'appendice copre {usati} righe su {len(descr)}")

    # appendice B
    s = nuova_sezione_orizzontale(doc)
    doc.add_paragraph(APP_B_TITOLO, style=stile(doc, "Heading1"))
    for t in APP_B_TESTO:
        corpo(doc, [(t, False)])
    larg = s.page_width - s.left_margin - s.right_margin
    for k, (img, didascalia) in enumerate(FIGURE):
        p = doc.add_paragraph()
        if k:
            p.add_run().add_break(WD_BREAK.PAGE)
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(str(img), width=Emu(larg))
        c = doc.add_paragraph()
        c.paragraph_format.space_after = Twips(200)
        run(c, didascalia, italic=True, size=9, color=GREY)

    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    doc.core_properties.title = "Task 3 – WBS and planning"
    doc.save(out)
    print(f"Scritto {out}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else
         ROOT / "Francesco_A_Scope" / "consegna" / "Task3_WBS_and_planning_report.docx")
