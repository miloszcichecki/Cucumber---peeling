# Simultaneous passive group corners R0.1 — Twin and Bassman

Date: 2026-12-06
Workflow run: 47713507775 — SUCCESS
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47713507775
Evidence artifact: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47713507775/artifacts/16014626398
Runner: run_passive_group_corners_r01.py
Circuit: CAB_FENDER_PEQ_FINITE_GBW_TEST_R0.1.cir

## 1. Candidate-grade OAT sensitivity (R1.2)
The candidate-accurate OAT runner completed 92 passive components using the R1.0 tolerance map:
- Resistors ±1%.
- General capacitors ±5%.
- Selected Twin caps C_TW_HP2_1, C_TW_HP2_2, C_TW_DIPOLE, C_TW_LP2 at ±1%.
- Selected Bassman caps C_B1_1, C_B1_2, C_B1_3, C_B2_1, C_B2_2, C_B2_3, C_B_LP2, C_B3_INV at ±1%.
- 184 perturbation simulations plus nominal.

Largest 1 kHz single-part deviations:
Twin:
- R_TW_SUM_FB: 0.0873 dB
- R_TW_DRY: 0.0787 dB
- R_TW_INV_IN: 0.0778 dB
- R_TW_INV_FB: 0.0777 dB
- C_T1_INV: 0.0629 dB (general ±5%)

Bassman:
- C_B1_INV: 0.1149 dB (general ±5%)
- C_B2_3: 0.0896 dB (selected ±1%)
- C_B1_3: 0.0875 dB (selected ±1%)
- C_B1_1: 0.0873 dB (selected ±1%)
- R_B_SUM_FB: 0.0873 dB
- C_B2_1: 0.0872 dB (selected ±1%)
- R_B_DRY: 0.0720 dB
- R_B_INV_IN: 0.0712 dB
- R_B_INV_FB: 0.0710 dB

## 2. Exhaustive simultaneous corners R0.1
All corners below were enumerated exhaustively for the named group, with all other passives held nominal. Each run compared the full 14-point response against the nominal response.

| Group | Corners | Worst full-response deviation | Worst 1 kHz deviation |
|---|---:|---:|---:|
| Twin summer/inverter + LF divider ratios | 64 | 0.6072 dB at 100 Hz | 0.4108 dB |
| Bassman LF capacitors | 32 | 0.4647 dB at 1 kHz | 0.4647 dB |
| Bassman summer/inverter resistors | 16 | 0.3474 dB at 40 Hz | 0.3006 dB |
| Bassman combined LF capacitors + summer/inverter | 512 | 0.7633 dB at 1 kHz | 0.7633 dB |

### Worst corners
Twin 64-corner worst:
- R_TW_SUM_FB high, R_TW_DRY low, R_TW_INV_IN low, R_TW_INV_FB high, R_TW_GND low, R_TW_FB high.

Bassman LF 32-corner worst:
- C_B2_3 low, C_B1_3 low, C_B1_1 high, C_B2_1 high, C_B1_INV high.

Bassman summer/inverter 16-corner worst:
- R_B_SUM_FB high, R_B_DRY low, R_B_INV_IN low, R_B_INV_FB high.

Bassman combined 512-corner worst:
- C_B2_3 high, C_B1_3 high, C_B1_1 low, C_B2_1 low, C_B1_INV low, R_B_SUM_FB low, R_B_DRY high, R_B_INV_IN high, R_B_INV_FB low.

## 3. Interpretation
- The current selected capacitor grade map improves individual Bassman LF capacitor sensitivity, but the simultaneous worst case of the listed groups reaches 0.7633 dB at 1 kHz.
- Twin's six-resistor summer/inverter/LF-divider group reaches 0.6072 dB at 100 Hz and 0.4108 dB at 1 kHz.
- These results support testing tighter resistor matching specifically in the summer/inverter networks, rather than changing PEQ nominal values.
- The corners are exhaustive only for the listed groups; all other passives are held nominal. They are not a full-network all-component worst-case proof.

## 4. Model and validation limitations
- Generic finite-GBW amplifier approximation (10 MHz GBW class), not an authenticated TLE2074 manufacturer model.
- AC small-signal response only.
- No nonlinear distortion, noise, slew, overload recovery, output current, capacitive-load stability, crosstalk, temperature, PCB parasitics, real speaker measurement or physical cabinet validation.
- This is not final production sign-off.

## 5. Next test
Compare the same exhaustive groups using ±0.1% THT metal-film resistors for the identified summer/inverter resistor networks, while preserving all nominal resistor/capacitor values and the current capacitor tolerance map. Do not select the precision grade until the simulation comparison passes and cost/availability are checked.
