# Matched 128-sample Bassman tolerance comparison R0.6

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Validated workflow run: 47712181905 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712181905

## Matched method
Both runs use 128 deterministic samples, seed 20261206, the same 92 passive inventory, 14 frequencies per cabinet, and identical resistor/general-capacitor tolerances. The only difference is C_B3_INV:
- Control R0.6: seven previously selected Bassman capacitors at ±1%; C_B3_INV remains ±5%.
- Candidate R0.5: same seven plus C_B3_INV at ±1%.
- All resistors ±1%; all other capacitors ±5%.
- Generic finite-GBW amplifier model only; nominal values unchanged.

## Results
| Metric | Seven-cap control R0.6 | Eight-cap candidate R0.5 |
|---|---:|---:|
| Bassman overall envelope | −0.947 to +0.856 dB | −0.701 to +0.683 dB |
| Bassman worst point | 4 kHz | 6 kHz |
| Bassman 1 kHz gain spread | −0.425 to +0.454 dB | −0.428 to +0.454 dB |
| Twin overall envelope | −1.230 to +1.189 dB | −1.230 to +1.189 dB |
| Twin 1 kHz gain spread | −0.230 to +0.248 dB | −0.230 to +0.248 dB |

## Conclusion
- With a matched 128-sample seed and test setup, tightening C_B3_INV from ±5% to ±1% reduces the Bassman sampled envelope from −0.947/+0.856 dB to −0.701/+0.683 dB.
- It does not materially change the Bassman 1 kHz gain spread; that is governed by the LF gain-sensitive capacitor group.
- Twin is unchanged in this comparison and remains the next tolerance-refinement target.
- Random sampling is not a worst-case simultaneous corner proof. Do not freeze the final tolerance BOM from these results alone.

Status: matched comparison PASS; C_B3_INV ±1% supported as a candidate tolerance; Twin LF tolerance refinement OPEN.
