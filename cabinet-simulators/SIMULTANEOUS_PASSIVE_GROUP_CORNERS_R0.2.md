# Precision resistor group corners R0.2 — 0.1% versus 1%

Date: 2026-12-06
Workflow run: 47713674253 — SUCCESS
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47713674253
Runner: run_passive_group_corners_r02.py
Base circuit: CAB_FENDER_PEQ_FINITE_GBW_TEST_R0.1.cir

## Method
The same exhaustive group-corner enumeration as R0.1 was repeated. Only the selected summer/inverter/LF-divider resistors were changed from ±1% to ±0.1%. All nominal values were preserved. The capacitor tolerance map remained unchanged. All unlisted passives were held nominal.

## Results

| Group | Corners | ±1% resistor result | ±0.1% resistor result |
|---|---:|---:|---:|
| Twin summer/inverter + LF divider | 64 | 0.6072 dB at 100 Hz; 0.4108 dB at 1 kHz | **0.0604 dB at 100 Hz; 0.0410 dB at 1 kHz** |
| Bassman summer/inverter | 16 | 0.3474 dB at 40 Hz; 0.3006 dB at 1 kHz | **0.0347 dB at 40 Hz; 0.0300 dB at 1 kHz** |
| Bassman combined LF caps + summer/inverter | 512 | 0.7633 dB at 1 kHz | **0.4944 dB at 1 kHz** |

Bassman LF capacitor-only group is unchanged at 0.4647 dB because its tolerance assignments were not changed in R0.2.

## Engineering decision
- The 0.1% resistor candidate reduces the Twin critical resistor-group worst-case deviation by 10x, from 0.6072 to 0.0604 dB.
- Bassman summer/inverter resistor-group deviation also falls by 10x, from 0.3474 to 0.0347 dB.
- Bassman combined deviation improves from 0.7633 to 0.4944 dB; remaining dominant contribution is the LF capacitor group.
- Keep nominal PEQ values unchanged.
- Provisionally select 0.1% THT metal-film resistors for the identified critical summer/inverter networks, subject to exact part-number, price, availability, power-rating and procurement validation.

## Limitations
- Exhaustive only for the listed groups; all other passives held nominal.
- Generic finite-GBW amplifier approximation only, not an authenticated TLE2074 model.
- AC small-signal only; no nonlinear/device/physical cabinet validation.
