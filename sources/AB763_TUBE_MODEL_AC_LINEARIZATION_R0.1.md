# AB763 tube-model DC anchor and AC linearization diagnostic — R0.1

**Date:** 2026-12-03  
**Canonical repository/branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Validation commit:** `993dcb9d3a25b54c539fb0511aff889ae8a7f874`  
**ngspice:** 45.2 (GitHub Actions Ubuntu runner)  
**Deck:** `tests/AB763_TUBE_MODEL_AC_LINEARIZATION_R0.1.cir`  
**Workflow run:** [47027694996](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47027694996) — SUCCESS  
**Raw log artifact:** [15681014201](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47027694996/artifacts/15681014201)

## Purpose and boundary

This is a **device-model diagnostic only**. It checks the imported CC0 12AX7, 12AT7 and 6L6GC behavioral subcircuits at their documented datasheet calibration anchors. It does not replace or alter either canonical R0.6 integrated deck, and it is not evidence that the full amplifier's in-situ AC response is already validated.

The deck uses the exact files included by the canonical R0.6 decks:
- `models/12ax7.inc`
- `models/12at7.inc`
- `models/6l6gc.inc`

The DC operating point is solved first. A 1 V AC grid perturbation is then applied in the linearized AC analysis; the measured plate-supply source current yields the small-signal transconductance at 1 kHz.

## Results

| Model | DC anchor | Measured DC current | Reference gm | AC gm @ 1 kHz | Relative error |
|---|---|---:|---:|---:|---:|
| 12AX7 | Va=250 V, Vgk=−2 V | 1.19999993 mA | 1.600 mS | 1.600001 mS | <0.001% |
| 12AT7 | Va=250 V, Vgk=−2 V | 9.99999397 mA | 5.500 mS | 5.499998 mS | <0.001% |
| 6L6GC | Va=250 V, Vg2=250 V, Vg1=−14 V | 72.0002249 mA | 6.000 mS | 6.000019 mS | <0.001% |

6L6GC screen current: 5.00000913 mA versus the 5 mA calibration anchor (<0.001% error).

## Acceptance

**PASS — model-level anchored DC and 1 kHz AC gm checks.**

The DC currents and AC transconductances agree with the documented calibration anchors to substantially better than the workflow's ±1% numerical acceptance limits. ngspice 45.2 completed the operating-point and AC analyses and uploaded the raw log artifact.

## Limits — still OPEN

1. These are isolated model-anchor fixtures, not the actual loaded DC operating points of V1–V6 or V7–V10 in the complete Twin.
2. The test checks the AC derivative at one frequency (1 kHz) and one calibration point per model. It does not yet compare AC derivatives against finite-difference DC slopes or sweep frequency, bias, temperature, or model corners.
3. The 6L6GC model still has no G1 grid-current conduction; the existing model limitation remains in force.
4. The complete amplifier's AC response and in-situ small-signal linearization around its settled operating condition remain **OPEN**. Do not mark the complete-reference AC gate PASS from this diagnostic.
5. The R0.6 full-system transient, NFB Middlebrook analysis and polarity controls remain the previously recorded validations; this test does not repeat or supersede them.

## Next step

Extract settled DC averages and operating regions for each tube section from the existing R0.6 integrated evidence, then construct a non-invasive in-situ small-signal AC diagnostic that preserves the complete factory-connected loading. Keep any diagnostic fixture separate from the canonical R0.6 decks and explicitly identify any limitations caused by the transient-only PSU/oscillator operating state.
