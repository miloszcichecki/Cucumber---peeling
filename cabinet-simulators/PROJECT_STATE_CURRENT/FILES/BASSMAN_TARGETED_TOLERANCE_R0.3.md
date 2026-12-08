# Bassman six-capacitor LF tolerance experiment R0.3

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Validated workflow run: 47711628442 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47711628442
Previous targeted experiment: BASSMAN_TARGETED_TOLERANCE_R0.2.md

## Experiment
Same 32 deterministic samples (seed 20261206), 92 passive components, 14 frequencies per cabinet. All resistor tolerances remain ±1%; all non-target capacitors remain ±5%. Six Bassman LF-network capacitors are tested at ±1%:
- C_B1_1, C_B1_2, C_B1_3
- C_B2_1, C_B2_2, C_B2_3

Nominal capacitances are unchanged.

## Results
| Metric | Four-cap experiment R0.2 | Six-cap experiment R0.3 |
|---|---:|---:|
| Bassman 1 kHz gain deviation | -0.394 to +0.295 dB | -0.396 to +0.302 dB |
| Bassman overall sampled envelope | -1.296 to +1.301 dB | -1.094 to +0.806 dB |
| Worst sampled frequency | 40 Hz | 6 kHz |

Twin remains unchanged:
- 1 kHz gain deviation: -0.223 to +0.226 dB.
- Envelope: -0.935 to +0.831 dB.

## Interpretation
- Tightening C_B1_2 and C_B2_2 further improves Bassman's low-frequency response envelope, although the sampled worst point has moved to 6 kHz.
- Passband gain spread at 1 kHz is essentially unchanged versus the four-cap test; the first four capacitors remain the primary OAT-identified gain-matching contributors.
- The remaining 6 kHz spread now points toward the Bassman upper-band correction and final low-pass network. C_B_LP2 was a top OAT sensitivity contributor at ±5%.
- Next test: tighten C_B_LP2 to ±1% only, compare against this six-cap baseline, and do not alter nominal capacitance.

Status: six Bassman LF capacitor tolerance experiment PASS; Bassman upper-band tolerance remains OPEN.
