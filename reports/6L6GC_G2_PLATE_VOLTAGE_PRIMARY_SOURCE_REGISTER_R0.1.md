# 6L6GC G2 plate-voltage evidence register — R0.1

Date: 2026-12-03
Branch: main
Scope: primary-source discovery and model-form comparison only
Canonical baseline: `models/6l6gc.inc` — unchanged

## Purpose

Continue the documented DATA 6 work by locating original manufacturer curves that actually vary plate voltage while exposing screen current. This closes the source-discovery step, not the digitization or model-validation step.

## Primary-source evidence located

General Electric (GE), 6L6-GC, ET-T1515A, dated 3-59 (February 10, 1959):
- PDF scan: https://frank.pocnet.net/sheets/093/6/6L6GC.pdf
- Page 4, drawing K-55611-TD58-2: AVERAGE PLATE CHARACTERISTICS, Ef rated, Ec2=250 V. Plate voltage spans 0–700 V. Plate current is on the left axis; screen current Ic2 is on the right axis (0–50 mA). The dashed Ic2 family is indexed by control-grid voltage. This is a direct screen-current-versus-plate-voltage source at fixed screen voltage.
- Page 7, drawing K-55611-TD58-9: AVERAGE PLATE CHARACTERISTICS, Ef rated, Ec2=400 V. Plate voltage spans 0–700 V. Plate current is on the left axis; screen current Ic2 is on the right axis (0–100 mA). Dashed screen-current curves are indexed by control-grid voltage. This is a second direct screen-current-versus-plate-voltage source at a different fixed screen voltage.
- Page 8, drawing K-55611-TD58-10 and -11: AVERAGE TRANSFER CHARACTERISTICS at Eb=400 V. Separate plate-current and screen-current transfer curves are given for Ec2=250, 300, 350 and 400 V. This is useful for cross-checking the G2 transfer surface against screen-voltage variation, but it is not itself a plate-voltage sweep.

These are original General Electric manufacturer graphs. They are separate from the RCA 8-60 / 92CS-10126 DATA 6 graph used for the current preliminary nine-point comparison, but are not an independent manufacturer source. Do not describe them as independent-vendor validation.

## Existing canonical G2 equation and structural implication

The unchanged baseline is:

`Bg2 G2 K I=pow(uramp(V(G2,K)/8+V(G1,K)),1.5)/14328.9`

The expression contains no plate node P or plate-to-cathode voltage. Therefore, with V(G2,K) and V(G1,K) held fixed, the canonical model predicts exactly the same Ig2 for every Va. This is a model-form limitation, not a statement that every complete circuit operating point has identical terminal biases when Va changes.

The GE ET-T1515A page 4 and page 7 dashed Ic2 families explicitly provide the appropriate primary-source evidence to quantify the omitted Va dependence. The current DATA 6 comparison at Va=300 V, Vg2=300 V cannot do that.

## Digitization protocol required next

1. Preserve the source PDF and record its retrieval URL, page, drawing number, and checksum in the digitization artifact.
2. Calibrate each graph independently from the printed major/minor grid intersections. Do not reuse pixel transforms between page 4 and page 7.
3. Digitize dashed Ic2 curves only; do not mistake solid plate-current curves for screen current. Use the printed curve labels to identify Vg1.
4. Extract matched points at common Va values (target 100, 200, 300, 400, 500 and 600 V where the trace is readable) for at least three Vg1 curves per graph. Record raw pixel coordinates, calibrated Va/Ic2, line-width/reading uncertainty, and any occluded/ambiguous points.
5. Compare the resulting RCA Ic2(Va | Vg1, Vg2) data with the exact canonical-model prediction at the same fixed Vg1 and Vg2. Report absolute residuals in mA and curve slope versus Va; do not use percentage error near zero.
6. Treat the 250 V and 400 V screen-voltage datasets separately. Use the page 8 transfer curves only as an additional Vg2 cross-check.
7. Do not fit or change KG2, add a Va term, or replace the canonical model until calibrated points and uncertainty bounds have been reviewed. Any candidate coupled-current expression must live in a separate experimental file and be evaluated against all available fixed-Vg2 and multi-Va data.

## Status

- RCA DATA 6 nine-point hand-read comparison: COMPLETE, preliminary only.
- Original RCA multi-Va screen-current sources located: COMPLETE.
- GE ET-T1515A calibrated Ic2 digitization: OPEN.
- Formal uncertainty-based Va-dependence residual report: OPEN.
- Independent non-RCA manufacturer multi-Va evidence: OPEN.
- Experimental coupled-current candidate: NOT STARTED.
- Canonical `models/6l6gc.inc`: UNCHANGED.
