# RESTORE POINT R3.7 — Bassman final LP2 capacitor at ±1%; sampled response spread further reduced

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.6_2026-12-06.md
Validated workflow run: 47711754665 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47711754665
Detailed report: BASSMAN_TARGETED_TOLERANCE_R0.4.md

## New files
- `run_passive_tolerance_mc_r04.py`: seven-capacitor targeted Monte Carlo.
- `BASSMAN_TARGETED_TOLERANCE_R0.4.md`: comparison and conclusions.
- CI workflow includes this seventh-cap test.

## Experiment
- 32 deterministic samples, seed 20261206.
- All resistors ±1%; non-target capacitors ±5%.
- Seven Bassman capacitors at ±1%: C_B1_1, C_B1_2, C_B1_3, C_B2_1, C_B2_2, C_B2_3 and C_B_LP2.
- Nominal values unchanged.

## Results
Bassman:
- Overall sampled envelope: −0.761 to +0.645 dB.
- Worst sampled frequency remains 6 kHz.
- 1 kHz gain deviation: −0.381 to +0.293 dB.

Comparison with R3.6 six-cap LF test:
- Envelope improved from −1.094/+0.806 dB to −0.761/+0.645 dB.
- 1 kHz gain spread changed only slightly.

Twin unchanged:
- Overall envelope: −0.935 to +0.831 dB.
- 1 kHz gain deviation: −0.223 to +0.226 dB.

## Engineering decision
- C_B_LP2 at ±1% improves Bassman upper-band response spread.
- Remaining 6 kHz sensitivity likely requires analysis of upper correction branches, including C_B3_INV from the OAT ranking.
- Keep nominal capacitances unchanged.
- The result is a 32-sample random screen, not an exhaustive simultaneous corner proof.
- Generic finite-GBW amplifier only; no TLE2074-specific or physical validation.

## Preserved scope
- Twin Reverb 2x12 C12N open/semi-open and Tweed Bassman 5F6-A 4x10 P10R only.
- One physical card, two independent modules, shared ±12 V / 0 V, THT passives preferred.
- No selector/buffer design, mic modelling or extra cabinet families.
- No final BOM/PCB/hardware freeze.

Status: targeted Bassman tolerance improvement PASS; upper-band robustness remains OPEN; both cabinet modules unfinished.
