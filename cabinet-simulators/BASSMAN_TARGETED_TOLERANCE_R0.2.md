# Targeted Bassman capacitor tolerance experiment R0.2

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Validated workflow run: 47711530306 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47711530306
Baseline: PASSIVE_TOLERANCE_MONTE_CARLO_R0.1.md
Sensitivity ranking: PASSIVE_COMPONENT_SENSITIVITY_R0.1.md

## Experiment
Repeat the same deterministic 32-sample Monte Carlo (seed 20261206), same nominal capacitances and same 14 response points per cabinet, but tighten only four Bassman LF-network capacitors:
- C_B1_1: ±5% -> ±1%
- C_B1_3: ±5% -> ±1%
- C_B2_1: ±5% -> ±1%
- C_B2_3: ±5% -> ±1%

All other capacitors remain ±5%; all resistors remain ±1%. No nominal component value was changed.

## Results
| Metric | Original uniform capacitor tolerance | Four targeted capacitors at ±1% |
|---|---:|---:|
| Twin 1 kHz gain deviation | -0.223 to +0.226 dB | -0.223 to +0.226 dB |
| Bassman 1 kHz gain deviation | -1.149 to +1.075 dB | -0.394 to +0.295 dB |
| Bassman worst sampled deviation | -1.848 to +1.541 dB envelope | -1.296 to +1.301 dB envelope |
| Bassman worst sampled point | 6 kHz | 40 Hz |

The 1 kHz Bassman gain spread is materially reduced: from approximately ±1.1 dB to approximately -0.39/+0.30 dB. Twin is unchanged because no Twin values were altered.

## Interpretation and next action
- The four LF capacitors are confirmed contributors to Bassman's gain matching spread.
- Tightening them alone does not close the low-frequency response sensitivity: Bassman's worst remaining sample is at 40 Hz, consistent with the separate OAT sensitivity ranking for C_B1_2 and C_B2_2.
- Next test should tighten C_B1_2 and C_B2_2 as well (without changing nominal capacitances), then repeat the same Monte Carlo.
- Do not declare the tolerance plan final: this remains a 32-sample random screen, not an exhaustive simultaneous corner test.
- The generic finite-GBW op-amp model remains exploratory; no TLE2074-specific or hardware validation is implied.

Status: targeted gain-tolerance experiment PASS; Bassman 1 kHz gain spread improved; LF response tolerance remains OPEN.
