# Passive tolerance Monte Carlo R1.1 — precision resistor and Bassman cap candidate

Date: 2026-12-06
Workflow run: 47714103410 — SUCCESS
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47714103410
Runner: run_passive_tolerance_mc_r11.py
Samples: 512 deterministic; seed 20261206
Inventory: 92 passives; 14 frequency points per cabinet; 14,336 sample checkpoints.

## Candidate tolerance map
- General resistors: ±1%.
- Critical Twin and Bassman summer/inverter/LF-divider resistors at ±0.1%:
  R_TW_SUM_FB, R_TW_DRY, R_TW_INV_IN, R_TW_INV_FB, R_TW_GND, R_TW_FB,
  R_B_SUM_FB, R_B_DRY, R_B_INV_IN, R_B_INV_FB.
- General capacitors: ±5%.
- Selected Twin caps at ±1%: C_TW_HP2_1, C_TW_HP2_2, C_TW_DIPOLE, C_TW_LP2.
- Selected Bassman caps at ±1%: C_B1_1, C_B1_2, C_B1_3, C_B1_INV, C_B2_1, C_B2_2, C_B2_3, C_B3_INV, C_B_LP2.

## Results

| Metric | Previous R1.0 candidate | R1.1 precision candidate |
|---|---:|---:|
| Twin full response envelope | −0.644 to +0.716 dB | **−0.640 to +0.633 dB** |
| Twin 1 kHz gain range | −0.309 to +0.411 dB | **−0.155 to +0.189 dB** |
| Bassman full response envelope | −0.910 to +0.960 dB | −0.885 to +0.972 dB |
| Bassman 1 kHz gain range | −0.434 to +0.521 dB | **−0.308 to +0.337 dB** |

Worst sampled points:
- Twin: −0.640 dB at 3 kHz (sample 407); upper envelope +0.633 dB.
- Bassman: +0.972 dB at 4 kHz (sample 380); lower envelope −0.885 dB.

## Interpretation
- The precision resistor map materially improves the 1 kHz gain spread in both cabinets: Twin max absolute 1 kHz deviation falls from 0.411 to 0.189 dB; Bassman from 0.521 to 0.337 dB.
- Twin's full sampled envelope is modestly improved.
- Bassman's full envelope does not materially improve and its positive 4 kHz tail is slightly wider than R1.0. This indicates the remaining Bassman response spread is dominated by other frequency-shaping capacitors/branches, not the summer/inverter resistors.
- Do not claim a global improvement to the entire Bassman response from this change. The improvement is specific to gain/level stability.
- These are 512 random independent uniform samples, not an exhaustive simultaneous corner proof or a guarantee of production yield.

## Limitations
- Generic finite-GBW amplifier approximation only, not an authenticated TLE2074 manufacturer model.
- No correlated component lots, temperature coefficients, aging, nonlinear behaviour or speaker/cabinet production spread.
- No physical speaker/cabinet measurement, final PCB parasitic model or hardware test.
