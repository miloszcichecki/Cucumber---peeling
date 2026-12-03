# RCA 6L6-GC DATA 6 transfer-curve cross-check — R0.1

Date: 2026-12-03  
Branch: main  
Scope: independent graphical check of the existing 6L6GC plate- and screen-current branches. Diagnostic only; no model parameters changed.

## Source identification

Primary source: RCA 6L6-GC, DATA 6, 8-60, graph reference 92CS-10126.  
Scan: https://tube-data.com/sheets/049/6/6L6GC.pdf#page=10

The DATA 6 graph is titled **AVERAGE CHARACTERISTICS** and specifies:
- Heater: Ef = 6.3 V
- Plate voltage: 300 V
- Grid No. 2 voltage: 300 V
- Horizontal axis: grid No. 1 voltage, -40 V to 0 V
- Left vertical axis: grid No. 2 current (Ic2), mA
- Right vertical axis: plate current (Ia), mA

This is an independent transfer-curve check at a fixed (Va, Vg2) condition. It is not the DATA 1 fitted anchor and does not by itself establish the dependence on plate voltage.

DATA 5 in this RCA sheet is a triode-connection plate-characteristics graph (grid No. 2 tied to plate); it is not an independent screen-current surface for the pentode-connected 6L6GC. DATA 6 is the relevant graph for the present G2 check.

## Preliminary visual digitization

The following values are preliminary manual readings from the scanned DATA 6 graph, sampled at 5 V G1 increments. They are graph estimates, not tabulated RCA values or measurements on a physical tube. Approximate reading uncertainty is ±5–10 mA for Ia and ±0.7–1.0 mA for Ic2; relative error is not meaningful near zero current.

| Vg1 (V) | RCA Ia estimate (mA) | RCA Ic2 estimate (mA) |
|---:|---:|---:|
| -40 | 0–5 | 0–0.3 |
| -35 | 10 | 0.5 |
| -30 | 25 | 1.5 |
| -25 | 43 | 3.0 |
| -20 | 68 | 5.0 |
| -15 | 100 | 7.5 |
| -10 | 140 | 10.0 |
| -5 | 190 | 13.0 |
| 0 | 250 | 16.0 |

## Existing Koren-model predictions

Using the unchanged `models/6l6gc.inc` equations at Va=300 V and Vg2=300 V:

| Vg1 (V) | Model Ia (mA) | Model Ic2 (mA) |
|---:|---:|---:|
| -40 | 5.482 | 0.000 |
| -35 | 13.308 | 0.276 |
| -30 | 27.385 | 1.433 |
| -25 | 48.352 | 3.084 |
| -20 | 75.625 | 5.109 |
| -15 | 108.228 | 7.448 |
| -10 | 145.316 | 10.064 |
| -5 | 186.275 | 12.930 |
| 0 | 230.682 | 16.026 |

The G2 branch is visually consistent with the RCA DATA 6 transfer curve over the useful midrange, within the present manual-reading uncertainty. The plate-current branch is also broadly consistent, although its low-G1 and high-current endpoints need a more careful calibrated digitization before any numerical fit claim is made.

This is a **provisional graphical consistency finding**, not a formal PASS against the 10% criterion. The hand-read values and uncertainty are not yet sufficiently precise for that classification.

## Engineering interpretation

1. RCA DATA 6 supplies an independent screen-current transfer curve at Va=300 V, Vg2=300 V.
2. The current Koren G2 expression appears to reproduce this one transfer slice reasonably well. The large discrepancies at RCA DATA 1 and DATA 2/3 operating points therefore cannot be dismissed as a universal scale error.
3. This graph has only one plate-voltage condition. It cannot validate or refute the G2 branch's structural independence from Va.
4. The earlier Va sweep remains a valid finding: the present equation contains no Va term. A model-form limitation can coexist with a good fit to this single transfer slice.
5. Do not retune KG2 from this graph alone and do not alter the canonical model.

## Next required work

1. Obtain a higher-resolution scan of RCA DATA 6 and calibrate the graph axes from grid intersections.
2. Digitize Ia and Ic2 as separate curves with point-level uncertainty; retain the raw pixel/axis calibration and source provenance.
3. Re-run the exact same 9-point comparison using the calibrated digitization and report absolute as well as relative error.
4. Locate an independent multi-Va screen-current characteristic (RCA DATA 5 is triode-connected and is not suitable for this purpose; investigate the relevant RCA average plate/screen curves and the Tung-Sol/GE fixed-screen curves separately).
5. Keep baseline Koren and any candidate coupled-current model in separate files. No promotion or parameter changes until independent multi-condition validation is complete.

## Status

- RCA DATA 6 source identity and graph conditions: CONFIRMED
- Preliminary G2 transfer-curve consistency at Va=300 V, Vg2=300 V: PROVISIONAL
- Calibrated point digitization / formal tolerance verdict: OPEN
- G2 plate-voltage dependence: OPEN as a model-form issue; prior plate-independent result remains confirmed
- Canonical model changes: NONE
