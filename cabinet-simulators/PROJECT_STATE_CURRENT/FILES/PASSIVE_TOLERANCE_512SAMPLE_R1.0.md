# 512-sample tolerance validation R1.0 — current Twin and Bassman candidate capacitor grades

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Validated GitHub Actions run: 47712675170 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712675170

## Method
- 512 deterministic Monte Carlo samples; seed 20261206.
- 92 passive components; 14 frequency points per cabinet; 14,336 sample/checkpoint comparisons.
- All resistors ±1%; general capacitors ±5%.
- Bassman eight selected capacitors at ±1%: C_B1_1, C_B1_2, C_B1_3, C_B2_1, C_B2_2, C_B2_3, C_B3_INV and C_B_LP2.
- Twin four selected capacitors at ±1%: C_TW_HP2_1, C_TW_HP2_2, C_TW_DIPOLE and C_TW_LP2.
- Nominal values unchanged; generic finite-GBW amplifier model only.

## Results
| Metric | Twin Reverb | Bassman |
|---|---:|---:|
| Overall sampled envelope | −0.644 to +0.716 dB | −0.910 to +0.960 dB |
| Worst sampled frequency | 3 kHz | 4 kHz |
| 1 kHz gain deviation | −0.309 to +0.411 dB | −0.434 to +0.521 dB |

## Interpretation
- Increasing the sample count from 128 to 512 exposes broader tails for both cabinets. The 128-sample envelopes should not be used as final tolerance guarantees.
- Twin's candidate capacitor grades keep the sampled envelope within approximately ±0.72 dB.
- Bassman's candidate grades keep the sampled envelope within approximately ±0.96 dB, with the largest deviation in the upper-midrange.
- The 1 kHz gain spread remains roughly ±0.4 dB for Twin and ±0.5 dB for Bassman. This is a separate gain-matching issue and needs analysis of the complete gain-setting resistor/capacitor groups, not a blanket tightening of every capacitor.
- Random independent sampling is not an exhaustive simultaneous corner analysis. This does not constitute a guaranteed production limit.
- Model is generic finite-GBW, not the actual TLE2074 manufacturer model; no nonlinear, noise, crosstalk or hardware validation.

## Next required work
1. Rank every passive component by absolute 1 kHz gain sensitivity and identify all contributors, including resistor ratios and summer weights.
2. Run simultaneous worst-case corners for the gain-setting network and frequency-shaping groups.
3. Consider matched resistor networks or tighter tolerance only where measured sensitivity supports it; price impact must be checked.
4. Preserve nominal PEQ values unless the complete loaded response proves a necessary redesign.

Status: 512-sample screen PASS as a test execution; current tolerance candidates are not yet production-signed-off.
