# GE 6L6-GC ET-T1515A page-6 screen-current digitization and G2 residual review — R0.1

Date: 2026-12-03  
Branch: main  
Source: General Electric 6L6-GC, ET-T1515A, 3-59, page 6, drawing K-55611-TD58-7  
Source PDF: https://frank.pocnet.net/sheets/093/6/6L6GC.pdf  
Canonical baseline: `models/6l6gc.inc` — unchanged  
Related canonical-grid CI: run 47060484376, 48 model points, ngspice 45.2

## Scope and graph identification

Page 6 contains a lower graph titled **AVERAGE SCREEN CHARACTERISTICS**. This is the relevant graph for screen current versus plate voltage. It is not the upper plate-current graph and not the page-8 transfer graph.

Printed conditions:
- Ef = rated value (heater reference 6.3 V for the 6L6GC family)
- Ec1 = 0 V
- Ec2 curves: 50, 100, 150, 200, 250, 300, 350 and 400 V
- Horizontal axis: plate voltage Va, 0–700 V
- Vertical axis: screen current Ic2, 0–50 mA

This directly exposes the plate-voltage dependence missing from the present canonical G2 equation for a fixed Ec1=0 V family.

## Axis calibration

Calibration was performed independently on the lower page-6 graph using its own printed grid:
- X: Va=0 V at the left plot border and 700 V at the right plot border; major divisions 100 V, minor divisions 25 V.
- Y: Ic2=0 mA at the bottom plot border and 50 mA at the top plot border; major divisions 10 mA, minor divisions 2.5 mA.
- Raster reference in the rendered page image: lower-plot border approximately x=198..895 px and y=720..1276 px (origin is the top-left of the rendered page image). These are calibration landmarks, not a claim of sub-pixel trace extraction.

The CSV contains 48 manually read points at Va=100, 200, 300, 400, 500 and 600 V for all eight Ec2 curves. Values are rounded to 0.1 mA. Estimated graph-reading uncertainty is ±0.75 mA and Va placement uncertainty ±5 V. Because this is a manual read from a rendered scan, the values remain provisional and should be rechecked against a high-resolution source raster before any parameter fitting.

Data: `sources/AB763_6L6GC_GE_ETT1515A_PAGE6_G2_DIGITIZATION_R0.1.csv`  
Validator: `scripts/validate_6l6gc_ge_page6_digitization.py`

## Comparison with the canonical model

The unchanged model equation is:

`Bg2 G2 K I=pow(uramp(V(G2,K)/8+V(G1,K)),1.5)/14328.9`

It contains no plate node P. For fixed Ec1=0 V and fixed Ec2, its prediction is therefore constant across all six Va values. The previously completed ngspice grid captured these eight predictions:

| Ec2 (V) | Canonical Ig2 (mA) |
|---:|---:|
| 50 | 1.090454 |
| 100 | 3.084268 |
| 150 | 5.666163 |
| 200 | 8.723628 |
| 250 | 12.191641 |
| 300 | 16.026329 |
| 350 | 20.195483 |
| 400 | 24.674147 |

Against the provisional GE readings:
- Mean signed residual (model minus graph): −2.308 mA across 48 points.
- RMS residual: 3.731 mA.
- Residual range: −13.526 to +0.584 mA.
- At Ec2=400 V, the graph read falls from about 38.2 mA at Va=100 V to 27.8 mA at Va=600 V, while the canonical prediction remains 24.674 mA.
- At Ec2=300 V, the graph read falls from about 24.3 mA to 17.2 mA over the same Va range, while the canonical prediction remains 16.026 mA.

These results indicate a clear, physically relevant Va dependence in the GE graph and a structural limitation in the present G2 branch. The residual magnitude is provisional because the point readings and uncertainty are not yet independently reviewed.

## Disposition

- GE page-6 source and correct graph identified: COMPLETE.
- Lower-graph axis calibration: PROVISIONAL COMPLETE.
- 48-point manual digitization: COMPLETE, PROVISIONAL.
- CSV grid completeness and monotonicity validation: PASS (data-integrity only).
- Physical 6L6GC G2 equation validation: OPEN.
- Formal uncertainty-weighted residual verdict: OPEN.
- Independent non-GE manufacturer validation: OPEN.
- Canonical `models/6l6gc.inc`: UNCHANGED.
- `KG2`: UNCHANGED.
- No fit, no Va term, and no experimental model promotion performed.

## Required next work

1. Re-read the same 48 points from a locally retained high-resolution PDF raster and preserve raw pixel coordinates per point.
2. Repeat axis calibration separately for GE page 4 (Ec2=250 V) and page 7 lower graph (Ec2=400 V); do not reuse page-6 calibration.
3. Compare the overlapping 250 V and 400 V curves between pages 4/7 and page 6 as a source-internal consistency check.
4. Only after point-level uncertainty review, construct an experimental coupled-current branch in a separate file and test it against all available fixed-Va transfer and multi-Va curves. Do not edit the canonical model or tune KG2 from this provisional extraction.
