# LS-Cab R1.4 — sensitivity results

Run: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48205072135  
Branch: `experiment/ls-cab-spice-twin-method-r0.1`  
Simulator: ngspice 45.2; TI TL072 SLOJ067 macro-model  
Source topology: page 2 of `LS-Cab Build Doc (EN).pdf`

## Test matrix

- 7 trimmer positions: 5%, 10%, 25%, 50%, 75%, 90%, 95%.
- 6 external output loads: 10 kΩ, 47 kΩ, 100 kΩ, 470 kΩ, 1 MΩ, 10 MΩ.
- 100 independent Monte Carlo trials, each resistor independently uniform over ±1% from nominal; fixed seed 20261209.
- 1 MΩ nominal output load for trimmer and Monte Carlo tests.
- 50% trimmer for output-load tests.
- TL072 macro-model and capacitor nominal values held constant; capacitor tolerances not specified in the source and were not randomized.

Total: 113 ngspice AC runs, each 20 Hz–20 kHz, 121 points.

## Monte Carlo: resistor tolerance ±1%

| Metric | Min | Median | Max |
|---|---:|---:|---:|
| Gain 50 Hz | -22.231 | -22.225 | -22.215 dB |
| Gain 100 Hz | -9.714 | -9.708 | -9.698 dB |
| Gain 150 Hz | -6.490 | -6.484 | -6.474 dB |
| Gain 500 Hz | -18.156 | -18.150 | -18.140 dB |
| Gain 1 kHz | -20.256 | -20.249 | -20.238 dB |
| Gain 2 kHz | -22.169 | -22.153 | -22.137 dB |
| Gain 5 kHz | -41.501 | -41.407 | -41.334 dB |
| Gain 10 kHz | -67.570 | -67.454 | -67.323 dB |
| Peak gain | -6.238 | -6.232 | -6.222 dB |
| Peak frequency | 141.589 | 141.589 | 141.589 Hz |

**Finding:** with this topology and this vendor model, ±1% resistor spread has a very small effect on the response: under 0.18 dB peak-to-peak across the sampled points. Resistor tolerance is not the reason for the substantial difference from the reference curve.

## Trimmer sensitivity

| Wiper position | Peak gain | Gain at 1 kHz | Gain at 5 kHz |
|---:|---:|---:|---:|
| 5% | +1.855 dB | -11.858 dB | -33.021 dB |
| 10% | +0.804 dB | -12.999 dB | -34.163 dB |
| 25% | -1.999 dB | -15.950 dB | -37.117 dB |
| 50% | -6.230 dB | -20.248 dB | -41.415 dB |
| 75% | -11.542 dB | -25.492 dB | -46.659 dB |
| 90% | -18.281 dB | -32.084 dB | -53.248 dB |
| 95% | -23.720 dB | -37.434 dB | -58.596 dB |

Peak frequency remains 141.59 Hz for all positions. This 500 kΩ trimmer is an input-level control in this transcription: it changes overall signal level, not the normalized filter shape. The exact mechanical setting used for the PDF's published green trace is not specified.

## Output load sensitivity

| External load | Peak gain | Gain at 1 kHz | Gain at 5 kHz |
|---:|---:|---:|---:|
| 10 kΩ | -7.104 dB | -21.068 dB | -42.234 dB |
| 47 kΩ | -6.409 dB | -20.422 dB | -41.589 dB |
| 100 kΩ | -6.309 dB | -20.325 dB | -41.493 dB |
| 470 kΩ | -6.240 dB | -20.257 dB | -41.425 dB |
| 1 MΩ | -6.230 dB | -20.248 dB | -41.415 dB |
| 10 MΩ | -6.222 dB | -20.240 dB | -41.407 dB |

**Finding:** above 100 kΩ the response is almost unchanged. A 10 kΩ load costs about 0.9 dB at the peak and roughly 0.8 dB at 1 kHz. A normal high-impedance following input is therefore not the explanation for the high-frequency shape mismatch.

## Reassessment of the Mesa reference plot

The page 1 chart is more legible at high resolution than first assumed. Its horizontal axis is logarithmic and carries frequency labels from 20 Hz to 20 kHz; the right vertical axis is in dB. The white curve is explicitly labelled as the Mesa Boogie 4x12 Celestion V30, and the green curve as LS-Cab.

The published green trace has a broad midrange plateau that is visibly flatter than the present R1.4 nominal simulation. R1.4 falls by approximately 35.2 dB between its 141.6 Hz peak and 5 kHz. The graph's green trace does not show a comparable fall over that interval. Thus the current R1.4 deck still does not reproduce the published LS-Cab trace, let alone prove a match to Mesa.

The PDF chart is rasterized, but its axes are labelled; a pixel-digitization pass can now be performed against the green trace. It remains necessary to confirm whether the chart is a normalized SPL trace and what electrical input/reference level was used before treating absolute dB values as directly comparable.

## Decision

1. The ±1% resistor tolerance assumption is adequate; it is not the dominant source of mismatch.
2. The 500 kΩ trimmer mainly controls input level and cannot repair the response shape.
3. Output loading is negligible at 100 kΩ and above.
4. The remaining mismatch is therefore in the reconstructed filter topology/component interpretation, or in the transfer-function reference/normalization, not normal 1% resistor spread or a typical high-impedance load.
5. Do not tune component values to the Mesa plot. Next audit each schematic node against the netlist and digitize the PDF's green and white traces independently.

