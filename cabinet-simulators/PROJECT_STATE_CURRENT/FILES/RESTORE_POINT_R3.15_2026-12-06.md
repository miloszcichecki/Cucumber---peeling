# RESTORE POINT R3.15 — 1 kHz sensitivity passed; tolerance interpretation corrected

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.14_2026-12-06.md
Validated workflow run: 47712809103 — SUCCESS
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712809103
Current validated code commit for run: 575d8fb66d5a249cb4c6b343e373a9ae9e2d9de4

## Completed
- All 92 passives ranked for absolute 1 kHz gain sensitivity.
- 184 one-at-a-time ngspice perturbation runs plus nominal.
- Detailed report: PASSIVE_GAIN_SENSITIVITY_1KHZ_R1.1.md
- Workflow artifact: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712809103/artifacts/16013749451

## Important method clarification
The R1.1 ranking runner applies standardized perturbations of R ±1% and ALL capacitors ±5%. It does not apply the selected ±1% capacitor subset used by the 512-sample R1.0 Monte Carlo candidate. The Bassman capacitor results below are therefore a screening ranking at ±5%, not the actual tolerance impact of the current candidate for the selected caps.

## Sensitivity ranking results at the standardized perturbations
Twin:
- R_TW_SUM_FB 0.0873 dB
- R_TW_DRY 0.0787 dB
- R_TW_INV_IN 0.0778 dB
- R_TW_INV_FB 0.0777 dB
- C_T1_INV 0.0629 dB

Bassman:
- C_B2_3 0.4573 dB
- C_B1_3 0.4465 dB
- C_B1_1 0.4455 dB
- C_B2_1 0.4450 dB
- C_B1_INV 0.1149 dB

All four highest-ranked Bassman capacitors are already in the selected ±1% group in the 512-sample R1.0 candidate. Do not treat their ±5% ranking values as current-candidate tolerance deviations. Re-run OAT with the actual R1.0 grade map before changing procurement.

## Preserved broader validation
512-sample run 47712675170 SUCCESS:
- Twin envelope −0.644 to +0.716 dB; 1 kHz −0.309 to +0.411 dB.
- Bassman envelope −0.910 to +0.960 dB; 1 kHz −0.434 to +0.521 dB.
- Targeted capacitors: Bassman C_B1_1, C_B1_2, C_B1_3, C_B2_1, C_B2_2, C_B2_3, C_B_LP2, C_B3_INV at ±1%; Twin C_TW_HP2_1, C_TW_HP2_2, C_TW_DIPOLE, C_TW_LP2 at ±1%; general capacitors ±5%, resistors ±1%.

## Next concrete work
1. Add OAT ranking runner using the exact R1.0 tolerance map.
2. Run deterministic simultaneous corner cases on Twin summer/inverter resistor ratios and Bassman LF caps plus summer/inverter resistor group.
3. Preserve nominal PEQ values unless loaded-response validation requires a change.
4. Continue resolving the official TLE2074 model; current generic finite-GBW model is exploratory only.

## Scope lock
Only two cabinet response modules on one card:
- Fender Twin Reverb 2x12, Jensen C12N, open/semi-open cabinet.
- Tweed Fender Bassman 5F6-A 4x10, Jensen P10R enclosure response.
No microphone modelling or controls; microphone modelling is a separate future card. No room/ambience/reverb or other cabinet families.
Shared ±12 V / 0 V; THT passives preferred. No selector/buffer design until both cabinet modules are complete.

## Status
Sensitivity execution passed. Neither cabinet is complete or production-signed-off. Device-level TLE2074 validation, speaker/cabinet response validation, final schematic, BOM, PCB and hardware testing remain open.
