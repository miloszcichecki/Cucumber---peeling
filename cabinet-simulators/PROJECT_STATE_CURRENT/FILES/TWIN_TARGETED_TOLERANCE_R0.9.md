# Twin final LP2 tolerance experiment R0.9 — matched 128-sample comparison

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Validated workflow run: 47712547236 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712547236

## Method
- 128 deterministic samples, seed 20261206.
- Same 92 passive inventory and 14 frequency checkpoints per cabinet.
- All resistors ±1%; general capacitors ±5%.
- Bassman retains eight selected capacitors at ±1%.
- Twin C_TW_HP2_1, C_TW_HP2_2, C_TW_DIPOLE and C_TW_LP2 at ±1%.
- Nominal capacitances unchanged; generic finite-GBW amplifier model only.

## Results
| Metric | Twin Reverb | Bassman |
|---|---:|---:|
| Overall sampled envelope | −0.628 to +0.706 dB | −0.701 to +0.683 dB |
| Worst sampled frequency | 100 Hz | 6 kHz |
| 1 kHz gain deviation | −0.230 to +0.251 dB | −0.428 to +0.454 dB |

Twin same-seed progression:
- Initial 128-sample baseline: −1.230 to +1.189 dB.
- Three LF capacitors at ±1%: −0.758 to +0.857 dB.
- Three LF plus final LP2 at ±1%: −0.628 to +0.706 dB.

## Interpretation
- Tightening C_TW_LP2 from ±5% to ±1% further reduces the Twin response envelope in the matched 128-sample test.
- Worst sampled Twin point moves to 100 Hz; this indicates the remaining LF response shape and the 100 Hz neighborhood need checking under simultaneous corners.
- Bassman is unchanged in this comparison.
- Next: run a larger 512-sample screen with the current candidate tolerance sets for both cabinets, then identify any residual response tail before freezing capacitor grades.
- This is still random sampling, not exhaustive worst-case/corner validation.

Status: Twin LP2 tolerance candidate PASS; both cabinets require larger-sample/corner verification.
