# RESTORE POINT R3.6 — six Bassman LF capacitors at ±1%; sampled response envelope improved

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.5_2026-12-06.md
Validated workflow run: 47711628442 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47711628442
Detailed report: BASSMAN_TARGETED_TOLERANCE_R0.3.md

## New files
- `run_passive_tolerance_mc_r03.py`: six-capacitor targeted Monte Carlo.
- `BASSMAN_TARGETED_TOLERANCE_R0.3.md`: comparison and conclusions.
- CI workflow includes the six-cap test.

## Experiment
- 32 deterministic samples, seed 20261206.
- All resistors ±1%; non-target capacitors ±5%.
- C_B1_1, C_B1_2, C_B1_3, C_B2_1, C_B2_2, C_B2_3 each ±1%.
- Nominal capacitances unchanged.
- 14 response points per cabinet; same reference network.

## Results
Bassman:
- 1 kHz gain deviation: −0.396 to +0.302 dB (similar to four-cap experiment).
- Overall sampled envelope: −1.094 to +0.806 dB, improved from −1.296 to +1.301 dB in R0.2.
- Worst sampled point now 6 kHz.

Twin unchanged:
- 1 kHz gain deviation: −0.223 to +0.226 dB.
- Envelope: −0.935 to +0.831 dB.

## Engineering decision
- Six Bassman LF capacitors at ±1% improve LF robustness.
- 1 kHz gain matching is still controlled mainly by the original four-cap group.
- The remaining 6 kHz spread points to the Bassman upper-band correction/final LP2 network; C_B_LP2 was a top sensitivity at ±5%.
- Next controlled test: C_B_LP2 at ±1%, other component tolerances held as in R0.3. No nominal value change.
- This remains a 32-sample random screen, not an exhaustive simultaneous corner proof.
- Generic finite-GBW amplifier only; no TLE2074-specific or hardware validation.

## Preserved scope
- Twin Reverb 2x12 C12N open/semi-open and Tweed Bassman 5F6-A 4x10 P10R only.
- One physical card, two independent modules, shared ±12 V / 0 V, THT passives preferred.
- No selector/buffer design, mic modelling or additional cabinet families.
- No final BOM/PCB/hardware freeze.

Status: six-cap LF tolerance experiment PASS; Bassman upper-band tolerance OPEN; both cabinet modules unfinished.
