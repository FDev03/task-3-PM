#!/usr/bin/env python3
"""Unisce i deck delle tre parti nel deck unico del Task 3 e rinumera le decisioni da DEC-25.

Uso: python Francesco_A_Scope/script/assembla_deck.py [output.pptx]

Ordine: copertina e slide 1-5 da parte_A, slide 6-10 da parte_B (slide 1-5),
slide 11-15 da parte_C (slide 2-6, senza la sua copertina), slide 16 da parte_B (slide 6).
I tre deck partono dallo stesso template, quindi master, layout e tema sono identici:
si copiano solo le slide con i grafici, le immagini e i fogli incorporati.

Nel deck e nel report le decisioni non hanno numero, come nel Task 2: ogni riquadro
inizia con "Decision." o "Decisions.". MAPPA_DEC (da DEC-25, nell'ordine in cui compaiono
nel deck) serve solo ai decisioni.md interni e ai rimandi del Task 4.
La numerazione delle slide parte da 0 sulla copertina, così le slide di contenuto
vanno da 1 a 16 come nel report.
"""
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DECK = {
    "A": ROOT / "Francesco_A_Scope" / "slide" / "parte_A.pptx",
    "B": ROOT / "Marco_B_Time" / "slide" / "parte_B.pptx",
    "C": ROOT / "Giorgio_C_Risorse_e_costi" / "slide" / "parte_C.pptx",
}
# (deck, numero della slide nel deck di origine), dopo le 6 slide di A
SEQUENZA = [("B", 1), ("B", 2), ("B", 3), ("B", 4), ("B", 5),
            ("C", 2), ("C", 3), ("C", 4), ("C", 5), ("C", 6),
            ("B", 6)]
# Ordine di comparsa nel deck: slide 2 A1; 3 A2 A3; 4 A4 A6 A7; 5 A5 A8; 6 B5 B6; 7 B1;
# 8 B2 B3 B4; 10 B7 B8; 11 C1-C4; 13 C5 C6; 15 C7-C9; 16 B9 B10.
ORDINE = ["A1", "A2", "A3", "A4", "A6", "A7", "A5", "A8",
          "B5", "B6", "B1", "B2", "B3", "B4", "B7", "B8",
          "C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9",
          "B9", "B10"]
MAPPA_DEC = {k: f"DEC-{25 + i}" for i, k in enumerate(ORDINE)}

NS_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
CT = {
    "slide": "application/vnd.openxmlformats-officedocument.presentationml.slide+xml",
    "chart": "application/vnd.openxmlformats-officedocument.drawingml.chart+xml",
}


def sostituisci_dec(testo):
    """Nel deck le decisioni non hanno numero, come nel Task 2: resta l'etichetta
    "Decision." o "Decisions." all'inizio del riquadro. I numeri DEC-25...51 restano
    solo nei decisioni.md, per i rimandi interni e per il Task 4.

    "Decisions [[DEC-B5]] and [[DEC-B6]]. " -> "Decisions. "
    "All 55 packages and 8 milestones. Decision [[DEC-A7]]" -> "All 55 packages and 8 milestones."
    """
    cod = r"\[\[DEC-[ABC]\d+\]\]"
    testo = re.sub(r"\. Decision " + cod + r"(?=</a:t>)", ".", testo)
    testo = re.sub(r"\b(Decisions?) " + cod + r"(?:(?:, | and | to )" + cod + r")*\.", r"\1.", testo)
    resto = re.findall(r"\[\[[^\]]*\]\]", testo)
    if resto:
        raise ValueError(f"segnaposto rimasti: {resto}")
    return testo


def leggi(p):
    return p.read_text(encoding="utf-8")


def scrivi(p, t):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(t, encoding="utf-8")


def main(out):
    tmp = Path(tempfile.mkdtemp())
    src = {}
    for k, f in DECK.items():
        src[k] = tmp / k
        zipfile.ZipFile(f).extractall(src[k])
    base = tmp / "out"
    shutil.copytree(src["A"], base)
    ppt = base / "ppt"

    ct = leggi(base / "[Content_Types].xml")
    for ext, typ in (("png", "image/png"),
                     ("xlsx", "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")):
        if f'Extension="{ext}"' not in ct:
            ct = ct.replace("<Default ", f'<Default Extension="{ext}" ContentType="{typ}"/><Default ', 1)
    pres = leggi(ppt / "presentation.xml")
    prels = leggi(ppt / "_rels" / "presentation.xml.rels")

    n_slide = len(list((ppt / "slides").glob("slide*.xml")))
    n_chart = len(list((ppt / "charts").glob("chart*.xml"))) if (ppt / "charts").exists() else 0
    n_img = len(list((ppt / "media").glob("*"))) if (ppt / "media").exists() else 0
    sld_id = max(int(x) for x in re.findall(r'<p:sldId id="(\d+)"', pres))
    rid = max(int(x) for x in re.findall(r'Id="rId(\d+)"', prels))

    for deck, num in SEQUENZA:
        s = src[deck] / "ppt"
        n_slide += 1
        xml = leggi(s / "slides" / f"slide{num}.xml")
        rels = leggi(s / "slides" / "_rels" / f"slide{num}.xml.rels")
        for m in re.finditer(r'Type="[^"]*/(\w+)" Target="([^"]+)"', rels):
            tipo, target = m.group(1), m.group(2)
            if tipo == "slideLayout":
                continue
            if tipo == "image":
                n_img += 1
                nuovo = f"../media/image{n_img}{Path(target).suffix}"
                (ppt / "media").mkdir(exist_ok=True)
                shutil.copy(s / "slides" / target, ppt / "slides" / nuovo)
            elif tipo == "chart":
                n_chart += 1
                nuovo = f"../charts/chart{n_chart}.xml"
                cpath = (s / "slides" / target).resolve()
                (ppt / "charts" / "_rels").mkdir(parents=True, exist_ok=True)
                shutil.copy(cpath, ppt / "charts" / f"chart{n_chart}.xml")
                crels = leggi(cpath.parent / "_rels" / (cpath.name + ".rels"))
                for e in re.findall(r'Target="(\.\./embeddings/[^"]+)"', crels):
                    enew = f"../embeddings/Microsoft_Excel_Sheet{n_chart}.xlsx"
                    (ppt / "embeddings").mkdir(exist_ok=True)
                    shutil.copy(cpath.parent / e, ppt / "charts" / enew)
                    crels = crels.replace(e, enew)
                scrivi(ppt / "charts" / "_rels" / f"chart{n_chart}.xml.rels", crels)
                ct = ct.replace("</Types>", f'<Override PartName="/ppt/charts/chart{n_chart}.xml" '
                                            f'ContentType="{CT["chart"]}"/></Types>')
            else:
                raise ValueError(f"relazione non gestita in {deck} slide {num}: {tipo}")
            rels = rels.replace(f'Target="{target}"', f'Target="{nuovo}"')
        scrivi(ppt / "slides" / f"slide{n_slide}.xml", xml)
        scrivi(ppt / "slides" / "_rels" / f"slide{n_slide}.xml.rels", rels)
        ct = ct.replace("</Types>", f'<Override PartName="/ppt/slides/slide{n_slide}.xml" '
                                    f'ContentType="{CT["slide"]}"/></Types>')
        sld_id += 1
        rid += 1
        prels = prels.replace("</Relationships>", f'<Relationship Id="rId{rid}" Type="{NS_REL}/slide" '
                                                  f'Target="slides/slide{n_slide}.xml"/></Relationships>')
        pres = pres.replace("</p:sldIdLst>", f'<p:sldId id="{sld_id}" r:id="rId{rid}"/></p:sldIdLst>')

    # copertina = 0, contenuto = 1..16
    if "firstSlideNum=" not in pres:
        pres = pres.replace("<p:presentation ", '<p:presentation firstSlideNum="0" ', 1)
    for f in (ppt / "slides").glob("slide*.xml"):
        scrivi(f, sostituisci_dec(leggi(f)))
    scrivi(ppt / "presentation.xml", pres)
    scrivi(ppt / "_rels" / "presentation.xml.rels", prels)
    scrivi(base / "[Content_Types].xml", ct)
    app = base / "docProps" / "app.xml"
    if app.exists():
        scrivi(app, re.sub(r"<Slides>\d+</Slides>", f"<Slides>{n_slide}</Slides>", leggi(app)))

    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(base / "[Content_Types].xml", "[Content_Types].xml")
        for f in sorted(base.rglob("*")):
            if f.is_file() and f.name != "[Content_Types].xml":
                z.write(f, f.relative_to(base).as_posix())
    shutil.rmtree(tmp)
    print(f"Scritto {out} con {n_slide} slide")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else
         ROOT / "Francesco_A_Scope" / "consegna" / "Task3_WBS_and_planning.pptx")
