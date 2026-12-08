# RESTORE POINT R3.16 — actual candidate-grade gain sensitivity runner added; CI pending

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Base checkpoint: RESTORE_POINT_R3.15_2026-12-06.md
Current code/workflow HEAD: 31c9aa22905db34983fb1e63687eadec242b4bdc

## Passed work retained
- Run 47712809103 SUCCESS: 92-component one-at-a-time 1 kHz gain sensitivity ranking.
- Report: PASSIVE_GAIN_SENSITIVITY_1KHZ_R1.1.md
- Important interpretation: R1.1 standardized screen perturbs every resistor ±1% and every capacitor ±5%; it does not reflect the selected ±1% capacitor subset in the R1.0 production candidate.

## New candidate-accurate test added
- Runner: run_passive_gain_sensitivity_r12.py
- Uses the exact selected capacitor tolerance map from run_passive_tolerance_mc_r10.py:
  - Resistors ±1%.
  - General capacitors ±5%.
  - Selected Twin caps C_TW_HP2_1, C_TW_HP2_2, C_TW_DIPOLE, C_TW_LP2 at ±1%.
  - Selected Bassman caps C_B1_1, C_B1_2, C_B1_3, C_B2_1, C_B2_2, C_B2_3, C_B_LP2, C_B3_INV at ±1%.
- Workflow updated to run this R1.2 step after the standardized R1.1 ranking.

## CI state at checkpoint
- Run 47713173134 (workflow commit 31c9aa22905db34983fb1e63687eadec242b4bdc): IN_PROGRESS; job 146283357653.
- Run 47713163216 (script-only push, before workflow step insertion): IN_PROGRESS; job 146283325737. This run does not include the new R1.2 step and is not the acceptance run.
- Do not claim R1.2 passed until run 47713173134 completes and its job logs are inspected.

## Scope lock
Only two cabinet response modules on one card:
- Fender Twin Reverb 2x12, Jensen C12N, open/semi-open cabinet.
- Tweed Fender Bassman 5F6-A 4x10, Jensen P10R enclosure response.
No microphone modelling or controls; microphone modelling is a separate future card. No room/ambience/reverb or other cabinet families.
Shared ±12 V / 0 V; THT passives preferred. No selector/buffer design until both cabinet modules are complete.

## Status
The sensitivity ranking R1.1 passed, but the candidate-grade R1.2 test is pending. Neither cabinet is complete or production-signed-off. TLE2074 manufacturer model resolution, device-level validation, physical speaker/cabinet response validation, final schematic, BOM, PCB and hardware testing remain open.
