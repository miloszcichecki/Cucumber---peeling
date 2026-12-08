# Full cabinet output-load sensitivity R0.1 — archival TLE2074 model

Date: 2026-12-06
Workflow run: 47715696084 — SUCCESS
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47715696084
Runner: run_tle2074_output_load_sweep_r01.py
Model: archival PARTS 4.03 TLE2074 single-channel subcircuit, 20 independent instances.

## Method
Repeated the complete Twin and Bassman network AC sweeps with both final output loads changed together to 100 kΩ, 10 kΩ, 2 kΩ and 1 kΩ. Compared each loaded response to the 100 kΩ reference at 14 frequencies per cabinet.

## Results

| Output load | Twin max deviation vs 100 kΩ | Bassman max deviation vs 100 kΩ |
|---:|---:|---:|
| 10 kΩ | 0.0000 dB at 10 kHz | 0.0000 dB at 10 kHz |
| 2 kΩ | 0.0002 dB at 10 kHz | 0.0002 dB at 10 kHz |
| 1 kΩ | 0.0004 dB at 10 kHz | 0.0005 dB at 10 kHz |

All four load cases produced finite positive AC measurements for both cabinet networks.

## Interpretation
- The archival model predicts negligible closed-loop output-load response change down to 1 kΩ.
- This is consistent with the final stages being buffered and having low closed-loop output impedance in the model.
- This is NOT a guarantee that a physical TLE2074 device will maintain this response under 1 kΩ, because the archival model's output-current and nonlinear output-stage behaviour are not validated.
- For intended line-level interconnection to high-impedance equipment (10 kΩ or higher), the simulated load effect is effectively negligible.

## Limitations
- Archival PARTS Release 4.03 single-channel model only, not checksum-verified against TI SLOJ114.ZIP.
- No die-level quad crosstalk/shared rail coupling.
- No nonlinear output-current limit, distortion, noise, slew, overload recovery or thermal modelling.
- No PCB parasitics or hardware measurements.
