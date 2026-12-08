# Twin low-frequency tolerance refinement R0.8 — 128-sample matched Monte Carlo

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Validated workflow run: 47712398783 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712398783

## Method
- 128 deterministic samples, seed 20261206.
- 92 passive elements, 14 frequencies per cabinet; 3,584 comparisons.
- All resistors ±1%; general capacitors ±5%.
- Bassman retains its eight selected ±1% capacitors: C_B1_1, C_B1_2, C_B1_3, C_B2_1, C_B2_2, C_B2_3, C_B3_INV and C_B_LP2.
- Twin test tightens C_TW_HP2_1, C_TW_HP2_2 and C_TW_DIPOLE to ±1%.
- Nominal capacitances unchanged; generic finite-GBW amplifier model only.

## Results
| Metric | Twin Reverb | Bassman |
|---|---:|---:|
| Overall sampled envelope | −0.758 to +0.857 dB | −0.701 to +0.683 dB |
| Worst sampled frequency | 6 kHz | 6 kHz |
| 1 kHz gain deviation | −0.227 to +0.249 dB | −0.428 to +0.454 dB |

Twin comparison, same 128-sample seed:
- Before tightening the three Twin LF capacitors: −1.230 to +1.189 dB.
- After tightening: −0.758 to +0.857 dB.

## Interpretation
- Tightening the three Twin LF capacitors materially reduces its sampled response spread, including the low-frequency tail.
- The remaining Twin worst point is now 6 kHz. OAT ranking identifies C_TW_LP2 as a strong upper-band sensitivity (0.6712 dB at 10 kHz for ±5%).
- Bassman results are unchanged from the eight-cap candidate.
- Next controlled test: add C_TW_LP2 at ±1%, keep all other tolerances unchanged, and compare with this matched 128-sample baseline.
- This remains a random tolerance screen, not an exhaustive simultaneous corner proof.

Status: Twin LF targeted tolerance experiment PASS; Twin upper-band tolerance OPEN; Bassman candidate unchanged.
