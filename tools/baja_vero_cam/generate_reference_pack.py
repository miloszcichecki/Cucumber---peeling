#!/usr/bin/env python3
"""Generate a dimensioned Vero stripboard reference pack from the source-checked cut CSV.

This is documentation for the original 19 x 26 hole stripboard, NOT a routed PCB.
The 2.54 mm pitch is the standard grid shown by the source drawing; board edge,
hole diameter and copper width are deliberately not asserted as manufacturing specs.
"""
from pathlib import Path
import csv, math, os

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "hardware/BAJA_CV30M1960A/R043_VERO_CUT_COORDINATES_SOURCE_RECHECK.csv"
OUT = Path("CAM/BAJA_CV30M1960A_R043_VERO_REFERENCE")
ROWS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
COLS = 19
PITCH = 2.54
MARGIN = PITCH / 2
W = COLS * PITCH
H = 26 * PITCH
CUTS = set()

with SRC.open(newline="", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        CUTS.add((row["Row"].strip().upper(), int(row["Column"])))
assert len(CUTS) == 31, f"Expected 31 source-checked cuts, got {len(CUTS)}"

OUT.mkdir(parents=True, exist_ok=True)
def xy(row, col):
    return MARGIN + (col - 1) * PITCH, MARGIN + ROWS.index(row) * PITCH

def svg(mirror=False):
    # SVG units are millimetres. Mirror mode is for toner transfer of the copper-side view.
    flip = f'transform="translate({W},0) scale(-1,1)"' if mirror else ""
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">',
         '<rect width="100%" height="100%" fill="white"/>', f'<g {flip}>']
    # Copper strips: nominal visual width only; not a Gerber or etch mask.
    for ri, row in enumerate(ROWS):
        y = MARGIN + ri * PITCH
        s.append(f'<rect x="0" y="{y-0.82:.3f}" width="{W}" height="1.64" fill="#c87522"/>')
    for ri, row in enumerate(ROWS):
        for col in range(1, COLS + 1):
            x, y = xy(row, col)
            s.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="0.48" fill="white" stroke="#333" stroke-width="0.10"/>')
            if (row, col) in CUTS:
                s.append(f'<circle cx="{x:.3f}" cy="{y:.3f}" r="0.95" fill="none" stroke="#d00000" stroke-width="0.22"/>')
                s.append(f'<path d="M{x-0.65:.3f},{y-0.65:.3f} L{x+0.65:.3f},{y+0.65:.3f} M{x-0.65:.3f},{y+0.65:.3f} L{x+0.65:.3f},{y-0.65:.3f}" stroke="#d00000" stroke-width="0.18"/>')
    s.append('</g></svg>')
    return "\n".join(s)

(OUT / "R043_VERO_COPPER_SIDE_REFERENCE.svg").write_text(svg(False), encoding="utf-8")
(OUT / "R043_VERO_COPPER_SIDE_TONER_MIRROR.svg").write_text(svg(True), encoding="utf-8")

# Excellon coordinate reference for the 19 x 26 standard hole grid.
# This is NOT a fabrication drill file: the holes already exist in Vero stripboard.
lines = ["M48", "METRIC,TZ", "T01C0.90"]
for row in ROWS:
    for col in range(1, COLS + 1):
        x, y = xy(row, col)
        lines.append(f"X{x:.3f}Y{y:.3f}")
lines += ["M30"]
(OUT / "R043_VERO_EXISTING_HOLE_GRID_REFERENCE.drl").write_text("\n".join(lines)+"\n", encoding="ascii")

with (OUT / "R043_VERO_CUT_COORDINATES.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["Row","Column","X_mm","Y_mm","Cut_ID"])
    for row, col in sorted(CUTS, key=lambda p:(ROWS.index(p[0]),p[1])):
        x,y=xy(row,col); w.writerow([row,col,f"{x:.3f}",f"{y:.3f}",f"{row}{col}"])

# 1:1 PDFs (ReportLab is installed in the Actions workflow).
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, black, white, red
from reportlab.lib.pagesizes import A4

def make_pdf(path, mirror=False, drill=False):
    c = canvas.Canvas(str(path), pagesize=(W*mm, H*mm), pageCompression=1)
    c.setTitle(path.stem)
    c.setFont("Helvetica", 5.5)
    for ri,row in enumerate(ROWS):
        y = H - (MARGIN + ri*PITCH)
        c.setFillColor(HexColor("#c87522") if not drill else HexColor("#e8e8e8"))
        c.rect(0, (y-0.82)*mm, W*mm, 1.64*mm, fill=1, stroke=0)
        for col in range(1,COLS+1):
            x,_=xy(row,col)
            xx = (W-x) if mirror else x
            c.setFillColor(white); c.setStrokeColor(black)
            c.circle(xx*mm, y*mm, 0.48*mm, fill=1, stroke=1)
            if (row,col) in CUTS:
                c.setStrokeColor(red); c.setLineWidth(0.20*mm)
                c.circle(xx*mm,y*mm,0.95*mm,fill=0,stroke=1)
                c.line((xx-0.6)*mm,(y-0.6)*mm,(xx+0.6)*mm,(y+0.6)*mm)
                c.line((xx-0.6)*mm,(y+0.6)*mm,(xx+0.6)*mm,(y-0.6)*mm)
    c.setFillColor(black); c.setFont("Helvetica",4.5)
    c.drawString(1*mm,1*mm,"BAJA CV30M1960A Rev.1 Vero reference | 2.54 mm grid | print 100%, no fit-to-page")
    c.showPage(); c.save()

make_pdf(OUT/"R043_VERO_COPPER_CUT_TEMPLATE_1TO1.pdf",False,False)
make_pdf(OUT/"R043_VERO_COPPER_CUT_TEMPLATE_TONER_MIRROR_1TO1.pdf",True,False)
make_pdf(OUT/"R043_VERO_EXISTING_HOLE_GRID_REFERENCE_1TO1.pdf",False,True)

(OUT/"README_CAM_SCOPE.txt").write_text(
"""BAJA CV30M1960A Rev.1 — Vero reference pack

Generated from the source-rechecked 31-cut CSV on a 19 x 26, 2.54 mm grid.
Files include copper-side reference SVGs, 1:1 PDF cut templates, cut-coordinate
CSV and a reference-only Excellon hole-grid file.

IMPORTANT:
- This is NOT a routed PCB, NOT a validated electrical layout, and NOT a Gerber set.
- The Vero copper strip width, exact board outline and drill diameter have not
  been established from a dimensioned mechanical drawing. Copper bars and 0.90 mm
  drill notation are visualization/reference assumptions only.
- The DRL file describes existing grid-hole centres for reference; it is NOT an
  instruction to drill an assembled stripboard.
- Verify printer scaling with a ruler: the hole pitch must measure 2.54 mm.
- Do not use this pack as a substitute for component-lead mapping, jumper mapping,
  schematic connectivity verification or PCB DRC.
""", encoding="utf-8")
print(f"Generated {len(list(OUT.iterdir()))} reference outputs in {OUT}")
