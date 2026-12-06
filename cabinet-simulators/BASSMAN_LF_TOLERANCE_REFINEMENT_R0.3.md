# Bassman LF C_B1_INV tolerance refinement R0.3

Date: 2026-12-06
Workflow run: 47713840678 — SUCCESS
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47713840678
Evidence artifact: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47713840678/artifacts/16014741706
Runner: run_passive_group_corners_r03.py

## Method
Repeated the exhaustive simultaneous group-corner analysis with:
- Critical Twin and Bassman summer/inverter/LF-divider resistors at ±0.1%.
- Four previously selected Bassman LF capacitors C_B2_3, C_B1_3, C_B1_1, C_B2_1 at ±1%.
- C_B1_INV tightened from ±5% to ±1%.
- Other selected and general capacitor tolerances retained as before.
- All nominal values unchanged; all unlisted passives held nominal.

## Results

| Group | Corners | Prior R0.2 | New R0.3 |
|---|---:|---:|---:|
| Twin summer/inverter | 64 | 0.0604 dB at 100 Hz; 0.0410 dB at 1 kHz | 0.0604 dB at 100 Hz; 0.0410 dB at 1 kHz |
| Bassman LF capacitors | 32 | 0.4647 dB at 1 kHz | **0.4147 dB at 200 Hz; 0.3725 dB at 1 kHz** |
| Bassman summer/inverter | 16 | 0.0347 dB at 40 Hz; 0.0300 dB at 1 kHz | 0.0347 dB at 40 Hz; 0.0300 dB at 1 kHz |
| Bassman combined LF caps + summer/inverter | 512 | 0.4944 dB at 1 kHz | **0.4493 dB at 200 Hz; 0.4024 dB at 1 kHz** |

## Interpretation
- Tightening C_B1_INV to ±1% reduces the Bassman LF-capacitor group worst-case from 0.4647 to 0.4147 dB and the combined group from 0.4944 to 0.4493 dB.
- The gain benefit is real but modest. This part is a candidate for ±1% procurement if a suitable THT film capacitor and acceptable price are available.
- The combined remaining Bassman corner is now 0.4493 dB, with its worst point at 200 Hz. This indicates the LF cap group, not the summer/inverter resistor tolerance, is now the dominant remaining source in the tested group.
- Keep nominal capacitances and PEQ topology unchanged.

## Limitations
- Exhaustive only for the listed groups; all other passives held nominal.
- Generic finite-GBW amplifier approximation only, not an authenticated TLE2074 model.
- AC small-signal only; no nonlinear/device/physical cabinet validation.
