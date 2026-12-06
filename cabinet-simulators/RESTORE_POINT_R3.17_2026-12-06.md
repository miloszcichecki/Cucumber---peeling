# RESTORE POINT R3.17 — candidate-grade OAT and simultaneous corner groups passed

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.16_2026-12-06.md
Workflow run: 47713507775 — SUCCESS
Workflow commit: 9c050be441248ab8eaa65d3ae3253d5ecbe28eda
Current branch HEAD at checkpoint creation: 67a67e75ddef7c6141b397e93e0139de7015b4c4

## Completed and validated
- Full workflow run 47713507775 completed SUCCESS.
- Candidate-grade OAT sensitivity R1.2 passed for 92 passives, 184 perturbation runs plus nominal.
- Exhaustive simultaneous corner runner R0.1 passed:
  - Twin summer/inverter/LF-divider group: 64 corners, max 0.6072 dB at 100 Hz, 0.4108 dB at 1 kHz.
  - Bassman LF capacitor group: 32 corners, max 0.4647 dB at 1 kHz.
  - Bassman summer/inverter group: 16 corners, max 0.3474 dB at 40 Hz, 0.3006 dB at 1 kHz.
  - Bassman combined LF capacitor + summer/inverter group: 512 corners, max 0.7633 dB at 1 kHz.
- Detailed report: SIMULTANEOUS_PASSIVE_GROUP_CORNERS_R0.1.md
- Runner: run_passive_group_corners_r01.py
- Workflow evidence artifact: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47713507775/artifacts/16014626398

## Interpretation
- Candidate-grade OAT results confirm the selected ±1% capacitor subset materially reduces single-component sensitivity.
- Simultaneous group corners reveal a remaining gain/level tolerance contribution from the summing/inverter resistor networks.
- Do not change nominal PEQ values based on these results alone.
- Next compare ±0.1% THT metal-film resistors in the critical summing/inverter resistor groups against the current ±1% candidate.
- Corner proof is exhaustive only for the listed groups; all other passives held nominal.

## Preserved baseline
- 512-sample Monte Carlo run 47712675170 SUCCESS.
- Twin full envelope −0.644 to +0.716 dB; 1 kHz −0.309 to +0.411 dB.
- Bassman full envelope −0.910 to +0.960 dB; 1 kHz −0.434 to +0.521 dB.
- Generic finite-GBW model only; not TLE2074 manufacturer model.

## Scope lock
Only two cabinet response modules on one card:
- Fender Twin Reverb 2x12, Jensen C12N, open/semi-open cabinet.
- Tweed Fender Bassman 5F6-A 4x10, Jensen P10R enclosure response.
No microphone modelling or controls; microphone modelling is a separate future card. No room/ambience/reverb or other cabinet families.
Shared ±12 V / 0 V; THT passives preferred. No selector/buffer design until both cabinet modules are complete.

## Status
Tolerance analysis is progressing but neither cabinet is complete or production-signed-off. TLE2074 model authentication, device-level validation, physical speaker/cabinet response validation, final schematic, full priced BOM, PCB and hardware testing remain open.
