# Bassman final LP2 capacitor tolerance experiment R0.4

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Validated workflow run: 47711754665 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47711754665
Previous LF experiment: BASSMAN_TARGETED_TOLERANCE_R0.3.md

## Experiment
Repeat the same deterministic 32-sample Monte Carlo (seed 20261206), all resistors ±1%, other capacitors ±5%, while holding seven Bassman capacitors at ±1%:
- LF chain: C_B1_1, C_B1_2, C_B1_3, C_B2_1, C_B2_2, C_B2_3
- Final LP2: C_B_LP2

Nominal capacitances are unchanged.

## Results
| Metric | Six LF capacitors at ±1% (R0.3) | Six LF + final LP2 at ±1% (R0.4) |
|---|---:|---:|
| Bassman overall sampled envelope | -1.094 to +0.806 dB | -0.761 to +0.645 dB |
| Worst sampled frequency | 6 kHz | 6 kHz |
| Bassman 1 kHz gain deviation | -0.396 to +0.302 dB | -0.381 to +0.293 dB |

Twin is unchanged:
- Overall envelope: -0.935 to +0.831 dB.
- 1 kHz gain deviation: -0.223 to +0.226 dB.

## Interpretation
- Tightening C_B_LP2 to ±1% reduces Bassman's sampled upper-band response spread.
- The worst sampled point remains 6 kHz, but its deviation magnitude falls from 1.094 dB to 0.761 dB on the negative side and from 0.806 dB to 0.645 dB on the positive side.
- The 1 kHz gain spread changes only slightly; the gain-matching issue is distinct from this final LP2 tolerance issue.
- Next work should examine the 6 kHz contributors in the upper correction branches (notably C_B3_INV from the OAT ranking), then validate the selected tolerance set with larger sampling and simultaneous corners.
- This remains a 32-sample random screen, not an exhaustive worst-case/corner proof. Generic finite-GBW amplifier only.

Status: targeted final LP2 tolerance experiment PASS; Bassman sampled response spread improved; upper-band robustness remains OPEN.
