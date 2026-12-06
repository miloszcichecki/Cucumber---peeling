# RESTORE POINT R3.5 — four Bassman LF capacitors tightened in tolerance test; 1 kHz spread improved

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.4_2026-12-06.md
Validated workflow run: 47711530306 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47711530306
Detailed report: BASSMAN_TARGETED_TOLERANCE_R0.2.md

## New files / preserved baselines
- `run_passive_tolerance_mc_r02.py`: targeted Monte Carlo variant.
- `run_passive_tolerance_mc_r01.py`: restored and preserved original uniform R0.1 test.
- `BASSMAN_TARGETED_TOLERANCE_R0.2.md`: comparison and engineering interpretation.
- CI workflow runs both the original uniform screen and targeted screen.

## Experiment
Same 32-sample deterministic seed 20261206, 92 passive elements, 14 frequencies per cabinet:
- All resistors ±1%.
- General capacitors ±5%.
- C_B1_1, C_B1_3, C_B2_1 and C_B2_3 tightened to ±1%.
- Nominal capacitance values unchanged.

## Results
- Original Bassman 1 kHz gain deviation: −1.149 to +1.075 dB.
- Targeted four-cap test: −0.394 to +0.295 dB.
- Twin 1 kHz gain deviation unchanged: −0.223 to +0.226 dB.
- Bassman overall sampled envelope changed from −1.848/+1.541 dB to −1.296/+1.301 dB.
- Remaining worst Bassman point is 40 Hz, not 6 kHz.

## Engineering decision
- Four targeted capacitors materially control Bassman's passband gain matching.
- Low-frequency response remains outside a comfortable tolerance target; C_B1_2 and C_B2_2 are next OAT-identified contributors and should be tightened in the next controlled experiment.
- Keep nominal capacitances unchanged; do not freeze the final tolerance plan until a larger sample and simultaneous corner tests are complete.
- The generic finite-GBW op-amp model remains exploratory; TLE2074-specific and physical validation remain open.

## Preserved scope
- Twin 2x12 C12N open/semi-open and Bassman 4x10 P10R only, two independent modules on one physical card.
- Shared ±12 V / 0 V, THT passives preferred.
- No buffers/selector, no mic modelling, no extra cabinet families.
- 20 active channels remain the current topology.

Status: targeted Bassman gain spread improvement PASS; LF tolerance robustness OPEN; no final BOM/PCB/hardware release.
