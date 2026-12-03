# GE ET-T1515A page-6 screen-current comparison plan — R0.2

Date: 2026-12-03
Branch: main
Canonical baseline: `models/6l6gc.inc` — unchanged

## Source correction and priority

The best single source page for the next G2 investigation is **page 6**, not merely the page-4/page-7 fixed-screen plate-characteristic graphs.

Primary source: GE 6L6-GC, ET-T1515A, 3-59, scan:
https://frank.pocnet.net/sheets/093/6/6L6GC.pdf

Page 6 contains two distinct graphs:
- K-55611-TD58-6, AVERAGE PLATE CHARACTERISTICS: plate current versus Va for Ec2=50, 100, 150, 200, 250, 300, 350 and 400 V.
- K-55611-TD58-7, AVERAGE SCREEN CHARACTERISTICS: screen current versus Va for the same eight Ec2 settings.
- Both state Ef=rated and Ec1=0 V. The screen graph has Va=0..700 V and Ig2=0..50 mA.

This is a direct manufacturer-published family for (I_{g2}(V_a\mid V_{g1}=0,V_{g2})), spanning eight screen-voltage settings. It directly exercises both the Va and Vg2 dependencies missing from a single fixed-condition transfer slice. The scan image of page 6 was visually inspected; no numeric graph samples are claimed in this report.

The page-4 K-55611-TD58-2 graph remains useful at Ec2=250 V, with separate plate-current and dashed screen-current families indexed by Vg1. Page 7 lower graph K-55611-TD58-9 similarly supplies a screen-current family at Ec2=400 V. Page 7 upper graph is a different plate/grid-current plot and must not be mistaken for the G2 graph.

Important provenance qualification: ET-T1515A is a GE manufacturer manufacturer sheet and is not an independent-vendor validation source relative to the RCA 8-60 DATA 6 sheet.

## Canonical model prediction grid

Unchanged branch:
`Bg2 G2 K I=pow(uramp(V(G2,K)/8+V(G1,K)),1.5)/14328.9`

At fixed Ec1=0 V, the present equation reduces to:
`Ig2 = (Ec2/8)^1.5 / 14328.9 A`

It predicts one constant Ig2 value for all Va at a given Ec2. The new ngspice fixture evaluates 48 points: six Va values (100, 200, 300, 400, 500, 600 V) across all eight Ec2 curves (50..400 V). It is explicitly a model-output fixture, not a graph digitization or a physical validation result.

Expected model values (identical at every Va for each Ec2):

| Ec2 (V) | Canonical Ig2 (mA) |
|---:|---:|
| 50 | 1.090 |
| 100 | 3.084 |
| 150 | 5.666 |
| 200 | 8.724 |
| 250 | 12.192 |
| 300 | 16.026 |
| 350 | 20.195 |
| 400 | 24.674 |

Correction: the values in this table are computed from the actual expression above; the earlier DATA 6 values at Vg2=300 V and varying Vg1 are not interchangeable with this Ec1=0 V page-6 condition.

## Required physical digitization

1. Preserve the exact source PDF and record SHA-256, retrieval URL, page index, drawing number, and image dimensions.
2. Calibrate x and y independently from page-6 graph grid intersections. Axes are linear: Va=0..700 V; Ig2=0..50 mA.
3. Trace each of the eight labelled Ec2 curves separately. Record raw pixel coordinates, calibrated values, line-width uncertainty, and any ambiguous intersections.
4. Use common Va samples at 100, 200, 300, 400, 500 and 600 V only where the trace is unobscured. Keep source pixel points in the CSV; do not report rounded visual guesses as exact data.
5. Compare model and digitized data at exactly matched Ec1=0, Ec2, Va. Report absolute error in mA, signed residual, and per-curve RMS/max residual. Do not use relative error near zero.
6. Include the page-4 Ec2=250 V and page-7 Ec2=400 V dashed Ic2 families as cross-checks at negative Vg1, but keep their separate conditions and curve labels.
7. Only after calibrated extraction assess whether a coupled G2 branch is warranted. Keep any candidate in a separate experimental model file; do not edit the canonical model.

## Status

- Original manufacturer page-6 G2-versus-Va family identified and visually inspected: COMPLETE.
- 48-point canonical ngspice output grid: PASS in GitHub Actions run 47060484376 (ngspice 45.2); 48 model operating points captured.
- Physical page-6 curve digitization with pixel provenance: OPEN.
- Residual/error assessment against GE graph: OPEN.
- Independent non-GE/RCA multi-condition source: OPEN.
- Canonical model parameters: UNCHANGED.
