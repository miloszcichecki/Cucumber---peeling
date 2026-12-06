# Bassman upper-band capacitor tolerance refinement R1.2

Date: 2026-12-06
Workflow run: 47714330523 — SUCCESS
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47714330523
Runner: run_passive_tolerance_mc_r12.py
OAT runner: run_passive_gain_sensitivity_r13.py
Monte Carlo: 512 deterministic samples, seed 20261206, 92 passives, 14 frequencies/cabinet, 14,336 checkpoints.

## Added Bassman precision capacitors
In addition to the prior candidate map, these Bassman upper-band capacitors were tightened from ±5% to ±1%:
- C_B1_OUT
- C_B2_INV
- C_B2_OUT
- C_B3_OUT
- C_B4_OUT

The prior precision resistor map remains:
- Selected Twin/Bassman summer/inverter/LF-divider resistors ±0.1%.
- General resistors ±1%.
- Previously selected Twin/Bassman LF caps and C_B1_INV ±1%.
- General capacitors ±5%.

All nominal component values and PEQ topology remain unchanged.

## 512-sample comparison

| Metric | R1.1 precision candidate | R1.2 expanded Bassman cap candidate |
|---|---:|---:|
| Twin full response envelope | −0.640 to +0.633 dB | −0.640 to +0.633 dB |
| Twin 1 kHz gain | −0.155 to +0.189 dB | −0.155 to +0.189 dB |
| Bassman full response envelope | −0.885 to +0.972 dB | **−0.651 to +0.636 dB** |
| Bassman 1 kHz gain | −0.308 to +0.337 dB | **−0.279 to +0.302 dB** |

Worst sampled Bassman point in R1.2: −0.651 dB at 40 Hz (sample 133); upper envelope +0.636 dB. The prior positive 4 kHz tail of +0.972 dB is reduced to +0.636 dB.

## OAT check with expanded cap map
- 92 passives, 184 perturbation simulations plus nominal.
- The selected expanded precision capacitors are reported at ±1%.
- 1 kHz sensitivity of C_B1_OUT falls from 0.0503 dB at ±5% to 0.0100 dB at ±1%.
- 1 kHz sensitivity of C_B2_INV falls from 0.0213 dB at ±5% to 0.0042 dB at ±1%.
- Full response sensitivities are reduced proportionally for the added capacitors; no nominal PEQ value was changed.

## Engineering decision
- The expanded Bassman ±1% capacitor subset materially improves the 512-sample full response envelope.
- Provisionally retain these five additional capacitors at ±1%, subject to exact THT film-capacitor procurement, dielectric/voltage rating, mechanical pitch and price.
- Twin tolerance map remains unchanged.
- Do not tighten all remaining capacitors indiscriminately; review whether any remaining Bassman component has a meaningful contribution before procurement freeze.

## Limitations
- Monte Carlo is deterministic random independent uniform sampling, not exhaustive all-component simultaneous worst-case proof.
- Generic finite-GBW amplifier approximation only, not authenticated TLE2074 manufacturer model.
- No correlated lots, temperature coefficients, aging, nonlinear behaviour or speaker/cabinet production spread.
- No physical cabinet response measurement, final PCB parasitic model or hardware test.
