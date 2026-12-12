#!/usr/bin/env python3
"""Draw the teaching figures of the manual as SVG (+ PNG for the PDF build).

Figures drawn here, not by hand, so that a correction is one edit and a rerun:

* ``img/connectors/is_after.svg``          — the arrow goes down, read "is after"
* ``img/connectors/paradata_chain.svg``    — the chain, right and wrong
* ``img/reading/templu_mare_excerpt.svg``  — the excerpt of the Great Temple graph

Colours and shapes follow the glyphs of s3Dgraphy (``em_visual_rules.json``):
SU = rectangle with border #9B3333, USV/s = black parallelogram with border
#248FE7. Run from the root of ExtendedMatrix-doc:

    python3 docs/_tools/draw_figures.py

Needs ``cairosvg`` for the PNG.
"""
from __future__ import annotations

from pathlib import Path

DOCS = Path(__file__).resolve().parents[1]
FONT = "DejaVu Sans, Helvetica, Arial, sans-serif"
INK = "#222222"
RED = "#C0392B"


class Svg:
    def __init__(self, w: int, h: int):
        self.w, self.h, self.items = w, h, []
        self.items.append(
            '<defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" '
            'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
            '<marker id="arrR" viewBox="0 0 10 10" refX="9" refY="5" '
            'markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" fill="{RED}"/></marker></defs>')

    def text(self, x, y, s, size=13, anchor="middle", fill=INK, weight="normal", italic=False):
        st = ' font-style="italic"' if italic else ""
        self.items.append(
            f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" '
            f'text-anchor="{anchor}" fill="{fill}" font-weight="{weight}"{st}>{s}</text>')

    def su(self, cx, cy, label, w=84, h=34):
        self.items.append(
            f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" '
            f'fill="#F0F0F0" stroke="#9B3333" stroke-width="3"/>')
        self.text(cx, cy + 5, label, 13)

    def usvs(self, cx, cy, label, w=84, h=34):
        k = 9
        pts = (f"{cx-w/2+k},{cy-h/2} {cx+w/2},{cy-h/2} {cx+w/2-k},{cy+h/2} "
               f"{cx-w/2},{cy+h/2}")
        self.items.append(f'<polygon points="{pts}" fill="#000" stroke="#248FE7" stroke-width="3"/>')
        self.text(cx, cy + 5, label, 13, fill="#FFFFFF")

    def box(self, cx, cy, label, w=120, h=32, stroke="#555", fill="#FFFFFF", dash=False, r=6):
        d = ' stroke-dasharray="5,3"' if dash else ""
        self.items.append(
            f'<rect x="{cx-w/2}" y="{cy-h/2}" width="{w}" height="{h}" rx="{r}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="2"{d}/>')
        self.text(cx, cy + 5, label, 12)

    def arrow(self, x1, y1, x2, y2, label=None, color=INK, lx=None, ly=None, anchor="start"):
        m = "arrR" if color == RED else "arr"
        self.items.append(
            f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
            f'stroke-width="2" marker-end="url(#{m})"/>')
        if label:
            self.text(lx if lx is not None else (x1 + x2) / 2 + 6,
                      ly if ly is not None else (y1 + y2) / 2 + 4,
                      label, 11, anchor=anchor, fill=color, italic=True)

    def band(self, y, h, label, shade):
        self.items.append(f'<rect x="0" y="{y}" width="{self.w}" height="{h}" fill="{shade}"/>')
        self.items.append(f'<line x1="0" y1="{y}" x2="{self.w}" y2="{y}" stroke="#BBBBBB"/>')
        self.text(10, y + 18, label, 12, anchor="start", fill="#555555", weight="bold")

    def cross(self, cx, cy, s=16):
        self.items.append(
            f'<path d="M{cx-s},{cy-s} L{cx+s},{cy+s} M{cx+s},{cy-s} L{cx-s},{cy+s}" '
            f'stroke="{RED}" stroke-width="4"/>')

    def save(self, rel: str):
        out = DOCS / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        body = "\n".join(self.items)
        out.write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}">\n<rect width="100%" height="100%" fill="#FFFFFF"/>\n'
            f"{body}\n</svg>\n", encoding="utf-8")
        import cairosvg
        cairosvg.svg2png(url=str(out), write_to=str(out.with_suffix(".png")), scale=2)
        print("drew", rel)


def is_after():
    s = Svg(560, 300)
    # right
    s.text(140, 26, "Right", 15, weight="bold")
    s.su(140, 80, "SU2")
    s.su(140, 230, "SU1")
    s.arrow(140, 97, 140, 211, "is after", lx=150, ly=158)
    s.text(140, 282, "SU2 is after SU1", 13, italic=True)
    # time axis
    s.arrow(30, 250, 30, 60, None)
    s.text(22, 50, "more recent", 11, anchor="start")
    s.text(22, 272, "older", 11, anchor="start")
    # wrong
    s.text(420, 26, "Wrong", 15, weight="bold", fill=RED)
    s.su(420, 80, "SU2")
    s.su(420, 230, "SU1")
    s.arrow(420, 211, 420, 99, None, color=RED)
    s.cross(420, 155)
    s.text(420, 282, "the arrow never climbs", 13, italic=True, fill=RED)
    s.save("img/connectors/is_after.svg")


def chain():
    s = Svg(720, 470)
    # right
    s.text(190, 26, "Right", 15, weight="bold")
    s.usvs(190, 70, "USV100")
    s.box(190, 150, "building_type", w=130, stroke="#000", dash=True, fill="#FFFFFF")
    s.box(190, 230, "C.01  combiner", w=130, stroke="#C9A400", dash=True)
    s.box(100, 320, "D.35.01  extractor", w=150, stroke="#0033CC")
    s.box(280, 320, "D.35.02  extractor", w=150, stroke="#0033CC")
    s.box(190, 420, "D.35  document", w=140, stroke="#000", fill="#E0E0E0")
    s.arrow(190, 87, 190, 133, "has_property")
    s.arrow(190, 167, 190, 213, "has_data_provenance")
    s.arrow(170, 247, 115, 303, "combines", lx=86, ly=280, anchor="start")
    s.arrow(210, 247, 265, 303, "combines", lx=246, ly=280, anchor="start")
    s.arrow(110, 337, 170, 403, "extracted_from", lx=40, ly=378, anchor="start")
    s.arrow(270, 337, 210, 403, "extracted_from", lx=246, ly=378, anchor="start")
    # wrong
    s.text(560, 26, "Wrong", 15, weight="bold", fill=RED)
    s.usvs(560, 70, "USV100")
    s.box(560, 150, "building_type", w=130, stroke="#000", dash=True)
    s.box(560, 230, "C.01  combiner", w=130, stroke="#C9A400", dash=True)
    s.box(560, 420, "D.35  document", w=140, stroke="#000", fill="#E0E0E0")
    s.arrow(560, 87, 560, 133, None)
    s.arrow(560, 167, 560, 213, None)
    s.arrow(560, 247, 560, 403, "combiner → document", color=RED, lx=570, ly=330)
    s.cross(560, 300)
    s.text(560, 460, "no extractor: no one read the document", 12, italic=True, fill=RED)
    s.save("img/connectors/paradata_chain.svg")


def templu_mare():
    s = Svg(820, 470)
    s.band(0, 90, "Late 20th c. (1975–2012)", "#F7F7F7")
    s.band(90, 90, "Post antiquity (200–1800)", "#FFFFFF")
    s.band(180, 290, "2nd c. AD (100–199)", "#F7F7F7")
    c = 440
    s.su(c, 45, "SU020")
    s.su(c, 135, "SU019")
    s.arrow(c, 62, c, 116, "is after", lx=c + 8, ly=95)
    cols = [("SU001", "USV100", 180, -1), ("SU002", "USV101", 340, -1),
            ("SU003", "USV102", 540, 1), ("SU004", "USV108", 700, 1)]
    for su, usv, x, side in cols:
        ux = x + side * 62
        s.usvs(ux, 225, usv)
        s.su(x, 330, su)
        s.arrow(ux, 242, x + side * 22, 311)          # the USV/s is after the SU it completes
        s.arrow(x, 195, x, 311)                       # SU019 is after each foundation
    # one line out of SU019 that splits towards the four foundations
    s.items.append(f'<polyline points="{c},152 {c},195" stroke="{INK}" stroke-width="2" fill="none"/>')
    s.items.append(f'<polyline points="{cols[0][2]},195 {cols[-1][2]},195" stroke="{INK}" stroke-width="2" fill="none"/>')
    s.su(c, 430, "SU050")
    for _, _, x, _ in cols:
        s.arrow(x, 347, c + (x - c) * 0.18, 411)
    s.save("img/reading/templu_mare_excerpt.svg")


if __name__ == "__main__":
    is_after()
    chain()
    templu_mare()
