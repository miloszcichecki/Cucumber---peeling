# RESTORE POINT R3.10 — Twin LF capacitor tolerance refinement improves 128-sample envelope

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.9_2026-12-06.md
Validated workflow run: 47712398783 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712398783
Detailed report: TWIN_TARGETED_TOLERANCE_R0.8.md

## New file
- `run_passive_tolerance_mc_r08.py`: corrected 128-sample Twin LF tolerance test.
- `TWIN_TARGETED_TOLERANCE_R0.8.md`: result and comparison.
- CI workflow runs the corrected R0.8 variant.

## Important implementation note
The earlier R0.7 script-generation attempt did not actually include the three Twin capacitors in its tolerance list. Its run is not accepted as a Twin tolerance experiment. R0.8 explicitly includes and logs all three Twin capacitors at ±1%.

## Experiment
- 128 deterministic samples, seed 20261206.
- All resistors ±1%, general capacitors ±5%.
- Bassman eight selected capacitors at ±1%.
- Twin C_TW_HP2_1, C_TW_HP2_2 and C_TW_DIPOLE at ±1%.
- 92 passives, 14 frequencies per cabinet, 3,584 comparisons.
- Nominal values unchanged.

## Results
Twin:
- Before: −1.230 to +1.189 dB.
- After: −0.758 to +0.857 dB.
- 1 kHz gain: −0.227 to +0.249 dB.
- Worst sampled point now 6 kHz.

Bassman unchanged:
- Envelope −0.701 to +0.683 dB.
- 1 kHz gain −0.428 to +0.454 dB.

## Engineering decision
- Twin LF tolerance refinement materially improves sampled robustness.
- C_TW_LP2 is the next OAT-identified Twin upper-band tolerance candidate; test it at ±1% without changing nominal capacitance.
- Random Monte Carlo is not an exhaustive simultaneous corner proof.
- Generic finite-GBW op-amp model only; no TLE2074-specific or physical validation.

## Scope preserved
- Only Twin Reverb 2x12 C12N and Tweed Bassman 5F6-A 4x10 P10R, two independent modules on one card.
- Shared ±12 V / 0 V; THT passives preferred.
- No selector/buffer design, mic modelling or extra cabinet families.
- No final BOM/PCB/hardware freeze.

Status: Twin LF tolerance candidate PASS; Twin upper-band and simultaneous corners OPEN; both cabinet modules unfinished.
