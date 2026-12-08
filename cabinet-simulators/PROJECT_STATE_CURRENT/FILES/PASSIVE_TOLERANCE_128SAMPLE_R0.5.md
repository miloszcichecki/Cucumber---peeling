# 128-sample tolerance screen R0.5 — Bassman upper-band capacitor C_B3_INV

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Validated GitHub Actions run: 47712037032 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712037032

## Method
- 128 deterministic Monte Carlo samples; seed 20261206.
- 92 passive components; 14 frequency checkpoints per cabinet; 3,584 sample/checkpoint comparisons.
- All resistors ±1%; general capacitors ±5%.
- Eight Bassman capacitors at ±1%: C_B1_1, C_B1_2, C_B1_3, C_B2_1, C_B2_2, C_B2_3, C_B_LP2 and C_B3_INV.
- Generic finite-GBW amplifier model only; nominal component values unchanged.

## Results
| Metric | Twin Reverb | Bassman |
|---|---:|---:|
| Overall sampled envelope | −1.230 to +1.189 dB | −0.701 to +0.683 dB |
| Worst sampled frequency | 40 Hz | 6 kHz |
| 1 kHz gain deviation | −0.230 to +0.248 dB | −0.428 to +0.454 dB |

## Interpretation
- Bassman remains within approximately ±0.7 dB in this 128-sample screen with C_B3_INV at ±1%, while its worst sampled point remains 6 kHz.
- The previous 32-sample seven-cap result (−0.761/+0.645 dB) is broadly similar but is not a like-for-like comparison because the sample count differs.
- Twin's 128-sample envelope (−1.230/+1.189 dB) is wider than its earlier 32-sample envelope (−0.935/+0.831 dB). This demonstrates that 32 samples understated the tail spread; Twin now requires its own tolerance refinement.
- A matched 128-sample comparison against the seven-cap Bassman baseline is required to isolate the actual contribution of C_B3_INV.
- This remains a random independent tolerance screen, not an exhaustive simultaneous corner proof.

Status: 128-sample run PASS; Bassman upper-band tolerance candidate screened; Twin tolerance robustness OPEN; matched control run required.
