# RCA 6L6-GC DATA 6 preliminary comparison and uncertainty review — R0.1

Date: 2026-12-03  
Branch: main  
Baseline model: `models/6l6gc.inc` (unchanged)  
Input evidence: `reports/6L6GC_RCA_DATA6_TRANSFER_CROSSCHECK_R0.1.md`  
Structured values: `sources/AB763_6L6GC_RCA_DATA6_PRELIMINARY_COMPARISON_R0.1.csv`

## Purpose

Convert the existing nine-point manual DATA 6 reading and the unchanged Koren predictions into a machine-readable residual record. This is a continuation of the preliminary visual check, not a new tube measurement and not a calibrated digitization.

RCA DATA 6 conditions are Ef=6.3 V, Va=300 V and Vg2=300 V. The graph provides Ia and Ic2 versus Vg1. The source scan is the RCA 6L6-GC 8-60 sheet, graph 92CS-10126:
https://frank.pocnet.net/sheets/049/6/6L6GC.pdf#page=10

## Quantitative observations

### Screen current

For Vg1=-30 V through 0 V, the unchanged model's Ig2 predictions differ from the manual graph readings by approximately -4.47%, +2.80%, +2.18%, -0.69%, +0.64%, -0.54% and +0.16%, respectively.

At Vg1=-35 V, the absolute residual is only -0.224 mA, but the percentage error is about -44.8% because the graph current is close to zero. At -40 V the graph reading is an interval near zero, so a relative error is not meaningful.

This is strong *preliminary graphical consistency* for this one transfer slice. It is not a formal PASS: the manual graph-reading uncertainty is estimated at ±0.7–1.0 mA and no calibrated pixel/axis extraction has yet been performed.

### Plate current

The Ia residual versus the midpoint of the manual graph reading is:
- +2.385 mA at Vg1=-30 V
- +5.352 mA at -25 V
- +7.625 mA at -20 V
- +8.228 mA at -15 V
- +5.316 mA at -10 V
- -3.725 mA at -5 V
- -19.318 mA at 0 V

The model is therefore not uniformly high or low. The largest visible mismatch is at the upper end of this graph, where the model is about 7.7% below the nominal 250 mA visual reading. The estimated ±5–10 mA graph-reading uncertainty means this endpoint deserves calibrated re-reading before a fit verdict.

## Interpretation

1. DATA 6 supports the observation that the present G2 branch can track one fixed-(Va,Vg2) transfer slice reasonably well.
2. That does not repair the already documented DATA 1 and DATA 2/3 fixed-bias/AB1 mismatches.
3. It does not test the dependence of screen current on plate voltage, because Va is fixed at 300 V throughout this graph.
4. The earlier Va-independence diagnostic remains a structural model-form finding: the present `Bg2` equation has no Va term.
5. The plate-current branch has a separate upper-end residual and must not be used to justify changing KG2.
6. No parameter fitting, model replacement, or canonical model edit is authorized by this preliminary comparison.

## Independent multi-condition model lead

A secondary source, Swell Amplification's 6L6GC power-stage reference, explicitly describes a separate beam-tube model fitted to Tung-Sol 1960 plate curves at 250 V and 400 V screen, three screen-current charts, and two grid-current charts; it also describes fitting GE 400 V and RCA 300 V plate curves. The publisher reports its own expected screen-current curve error and identifies extrapolation outside 50–400 V screen voltage.

Reference: https://bench.swellamps.com/power-load-line/6l6gc/

This is a useful *source-discovery lead*, not primary evidence and not a model to copy. Its underlying proprietary model and derived curves are not imported. The next investigation should obtain the cited original manufacturer charts (Tung-Sol and GE), independently digitize the screen-current curves, and compare them with the current Koren branch at matched conditions.

## Status

- Structured nine-point DATA 6 comparison: COMPLETE (preliminary values only)
- G2 transfer-slice graphical consistency, Va=300 V / Vg2=300 V: PROVISIONAL
- Calibrated graph extraction and formal uncertainty-based verdict: OPEN
- Independent multi-Va screen-current evidence: OPEN
- Candidate coupled-current model: NOT STARTED
- Canonical model parameters: UNCHANGED
