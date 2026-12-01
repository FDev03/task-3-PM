#!/usr/bin/env python3
"""Report Word della parte B (slide 6-10 e 16), con lo stile del report del Task 2.

Prende il report consegnato del Task 2 come modello (stili, copertina, intestazione), toglie il
testo e mette i paragrafi di ../report/slide_NN.md. Scrive ../report/Task3_parte_B_report.docx.
"""
import copy
import re
from pathlib import Path

import docx

ROOT = Path(__file__).resolve().parents[2]
MODELLO = ROOT / "00_consegnati" / "Task2" / "Task2_Effort_estimation_report.docx"
REPORT = ROOT / "Marco_B_Time" / "report"
OUT = REPORT / "Task3_parte_B_report.docx"
SLIDE = ["06", "07", "08", "09", "10", "16"]


def imposta(par, testi):
    """Mette i testi nei run esistenti del paragrafo, svuotando quelli in più."""
    runs = par.runs
    for k, r in enumerate(runs):
        r.text = testi[k] if k < len(testi) else ""


def main():
    d = docx.Document(str(MODELLO))
    pars = d.paragraphs
    proto_titolo = copy.deepcopy(pars[5]._p)
    proto_testo = copy.deepcopy(pars[6]._p)
    imposta(pars[1], ["Task 3 – WBS and planning"])
    imposta(pars[2], ["Description of the slides – Part B, slides 6 to 10 and 16"])
    imposta(pars[3], ["Buglione Marco"])
    body = d.element.body
    for p in pars[5:]:
        body.remove(p._p)
    for t in d.tables:
        body.remove(t._tbl)
    sect = body[-1]
    for n in SLIDE:
        righe = (REPORT / f"slide_{n}.md").read_text(encoding="utf-8").strip().split("\n")
        titolo = righe[0].lstrip("# ").strip()
        m = re.match(r"(Slide \d+\. )(.*)", titolo)
        h = copy.deepcopy(proto_titolo)
        sect.addprevious(h)
        imposta(docx.text.paragraph.Paragraph(h, d._body), [m.group(1), m.group(2)])
        for para in [x.strip() for x in "\n".join(righe[1:]).split("\n\n") if x.strip()]:
            p = copy.deepcopy(proto_testo)
            sect.addprevious(p)
            imposta(docx.text.paragraph.Paragraph(p, d._body), [para.replace("\n", " ")])
    for sez in d.sections:
        for p in sez.header.paragraphs:
            if p.runs:
                imposta(p, [p.text.replace("Task 2 – Effort estimation", "Task 3 – WBS and planning")])
    d.core_properties.title = "Task 3 – WBS and planning, Part B"
    d.core_properties.author = "Buglione Marco"
    d.save(str(OUT))
    print("Scritto", OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
