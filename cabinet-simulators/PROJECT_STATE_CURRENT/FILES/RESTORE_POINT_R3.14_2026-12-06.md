# RESTORE POINT R3.14 — 1 kHz gain sensitivity ranking passed

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.13_2026-12-06.md
Current branch HEAD before this checkpoint: c9645ed0718cf88265a82dc73e0909cb46b0c450

## Validation completed
- GitHub Actions run 47712809103 — SUCCESS.
- Job 146282186692 — all steps completed successfully.
- Dedicated step "Rank all passive components by 1 kHz gain sensitivity" — SUCCESS.
- Full output retained in workflow artifact: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712809103/artifacts/16013749451
- Detailed report: PASSIVE_GAIN_SENSITIVITY_1KHZ_R1.1.md
- Runner: run_passive_gain_sensitivity_r11.py
- 92 passives, 184 perturbation simulations plus nominal; 14 frequency points per cabinet.

## Key findings
Twin Reverb:
- Largest 1 kHz gain contributions per current tolerance excursion: R_TW_SUM_FB 0.0873 dB; R_TW_DRY 0.0787 dB; R_TW_INV_IN 0.0778 dB; R_TW_INV_FB 0.0777 dB; C_T1_INV 0.0629 dB.
- First priority is ratio/matching control of the summer and inverter resistor groups, not blanket capacitor tightening.

Bassman:
- Largest 1 kHz gain contributions: C_B2_3 0.4573 dB; C_B1_3 0.4465 dB; C_B1_1 0.4455 dB; C_B2_1 0.4450 dB; C_B1_INV 0.1149 dB.
- These are currently ±5% capacitor perturbations. Run targeted ±5% versus ±1% and simultaneous corners before selecting procurement grades.

## Preserved baseline
- 512-sample Monte Carlo run 47712675170 SUCCESS.
- Twin envelope −0.644 to +0.716 dB; 1 kHz −0.309 to +0.411 dB.
- Bassman envelope −0.910 to +0.960 dB; 1 kHz −0.434 to +0.521 dB.
- Generic finite-GBW amplifier approximation only.

## Next engineering action
Build simultaneous deterministic corner tests for:
1. Twin summer/inverter resistor ratios and interactions.
2. Bassman LF capacitor group C_B2_3/C_B1_3/C_B1_1/C_B2_1, with ±1% candidate comparison.
3. Bassman summer/inverter resistor group.
Preserve nominal PEQ values unless complete loaded response demonstrates a need to change them.

## Scope lock
Only two cabinet response modules on one card:
- Fender Twin Reverb 2x12, Jensen C12N, open/semi-open cabinet.
- Tweed Fender Bassman 5F6-A 4x10, Jensen P10R enclosure response.
No microphone modelling, microphone controls, room/ambience/reverb, or other cabinet families. Microphone modelling is a separate future card.
Shared ±12 V / 0 V; THT passives preferred. No selector/buffer design until both cabinet modules are complete.

## Status
Sensitivity ranking has passed, but this is not final sign-off. The actual TLE2074 model, device-level validation, physical speaker/cabinet response validation, final schematic, BOM, PCB and hardware testing remain open. No claim that either cabinet module is complete.
