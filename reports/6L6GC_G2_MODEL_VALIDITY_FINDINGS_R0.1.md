# 6L6GC G2 model-validity findings — R0.1

Date: 2026-12-03  
Branch: main  
Scope: diagnostic only; no model parameters changed.

## Executive disposition

The imported CC0/Koren 6L6GC model is numerically stable in ngspice 45.2 and reproduces its fitted RCA Class A1 anchor. It does **not** reproduce all independent RCA fixed-bias and Class AB1 screen-current points within the project's 10% diagnostic tolerance.

The new plate-voltage sweep confirms that the present Koren screen-current equation is structurally independent of plate voltage. This is a known property of the classical Koren screen-current equation, not a parser/solver defect. It is also a material limitation for reproducing the observed tube's screen-current partition over the AB763 operating range.

No retuning or replacement model is approved by these results.

## Reproducible CI evidence

### A. RCA DATA 1 single-tube fixed-bias points

Source: RCA 6L6-GC DATA 1 (8-60), fixed-bias table. These values are for one tube.

| Point | Va (V) | Vg2 (V) | Vg1 (V) | Ia ref (mA) | Ia model (mA) | Ia error | Ig2 ref (mA) | Ig2 model (mA) | Ig2 error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| P1 | 200 | 200 | -11.5 | 52 | 48.906250 | -5.950% | 3.5 | 3.461687 | -1.095% |
| P2 (fit anchor) | 250 | 250 | -14 | 72 | 72.000225 | 0.000% | 5.0 | 5.000009 | 0.000% |
| P3 | 300 | 200 | -12.5 | 48 | 45.349839 | -5.521% | 2.5 | 3.084268 | +23.371% |
| P4 | 350 | 250 | -18 | 54 | 50.899360 | -5.742% | 2.5 | 3.365976 | +34.639% |

Result: multi_point_fit_status=FAIL, out of tolerance P3 and P4. Solver completed normally. The existing fitted anchor is not independent validation.

### B. RCA DATA 2/3 Class AB1 points

RCA explicitly labels these typical-operation currents as values for two tubes. The comparison below divides both published currents by two to compare with the single-tube subcircuit.

| Point | Va (V) | Vg2 (V) | Vg1 (V) | Ia ref/tube (mA) | Ia model (mA) | Ia error | Ig2 ref/tube (mA) | Ig2 model (mA) | Ig2 error |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| AB1 P1 | 360 | 270 | -22.5 | 44.0 | 41.747769 | -5.119% | 2.5 | 2.633395 | +5.336% |
| AB1 P2 | 450 | 350 | -30 | 47.5 | 57.917232 | +21.931% | 1.7 | 3.558289 | +109.311% |
| AB1 P3 | 450 | 400 | -37 | 58.0 | 56.647334 | -2.332% | 2.8 | 3.271163 | +16.827% |

Result: multi_point_fit_status=FAIL, out of tolerance P2 and P3. ngspice 45.2 completed normally. The model's plate-current error is also >10% at AB1 P2, so the G2 discrepancy must not be treated as an isolated screen-branch scaling issue.

### C. Plate-voltage independence diagnostic

Test: hold Vg2=250 V and Vg1=-14 V, vary Va from 100 V to 500 V.

| Va (V) | Model Ig2 (mA) |
|---:|---:|
| 100 | 5.000009130 |
| 200 | 5.000009130 |
| 300 | 5.000009130 |
| 400 | 5.000009130 |
| 500 | 5.000009130 |

Spread: 0.000000000%. Structural result: PLATE_INDEPENDENT.

This result follows directly from the present branch:

Ig2 = max(Vg2/8 + Vg1, 0)^1.5 / 14328.9

There is no Va term. Norman Koren's classical pentode screen-current expression has the same structural independence from plate voltage. Therefore the test is a model-form limitation finding, not a solver failure.

## Engineering interpretation

1. The anchor fit is good by construction and cannot validate the screen-current surface.
2. Across RCA DATA 1 points, plate current remains within about 6%, while G2 current departs by up to 34.6%.
3. Across RCA Class AB1 points, G2 current departs by up to 109.3%; plate current also departs by 21.9% at AB1 P2.
4. A single global adjustment to KG2 is not justified: the relative error changes substantially by operating point, including a near-correct point and a >100% error point.
5. The classic Koren model is useful as a compact static approximation, but this implementation's independent G2-current branch cannot express plate/screen current partition changing with Va.
6. Do not add an arbitrary Va multiplier or refit the anchor to hide the discrepancy.

## Next required investigation

1. Digitize RCA DATA 5/6 average-characteristic plots, especially the G2-current-versus-G1 curve at Va=300 V and Vg2=300 V.
2. Locate a trustworthy 6L6GC screen-current-versus-plate-voltage curve or a published beam-tetrode current-partition model.
3. Build a candidate coupled screen-current formulation with explicit provenance and parameters, keeping the present Koren model unchanged as baseline.
4. Validate candidate and baseline against the same RCA DATA 1 and DATA 2/3 points, then against digitized curves.
5. Only after a documented fit and corner review consider promoting a new model revision.

## Source references

- RCA 6L6-GC DATA 1/2/3 (8-60): https://www.robkalmeijer.nl/techniek/electronica/datasheets/6/6l6gc.pdf
- Koren model equations and screen-current expression: https://www.normankoren.com/Audio/Tube_params.html
- Circuit Codex source model and provenance: https://circuitcodex.com/reference/tubes/6l6gc/

## Status

- ngspice solver: PASS
- RCA DATA 1 multi-point current validity: FAIL
- RCA DATA 2/3 AB1 current validity: FAIL
- G2 plate-voltage response in present model: PLATE_INDEPENDENT (confirmed limitation)
- Model promotion / retuning: NOT AUTHORIZED
- Next task: source-curve digitization and candidate coupled-current model research
