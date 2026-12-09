# LS-Cab R1.5 — corrected A2.2 wiring and measured sensitivity

Run: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48205403299  
Branch: `experiment/ls-cab-spice-twin-method-r0.1`  
Deck: `LS_CAB_TL072_R1.5.cir` and `LS_CAB_TL072_R1.5_12V.cir`  
Simulator: ngspice 45.2; TI TL072 SLOJ067 vendor macromodel.

## Schematic correction

Rereading the source schematic at high resolution identified two incorrect returns in R1.4's A2.2 input filter:
- R1 82 kΩ is connected from the C30 input node to signal ground.
- C5 2.2 nF is connected from the R4/R6 junction to signal ground.

R1.4 incorrectly returned both components to A2.2's output node. R1.5 corrects these connections. R1.4 measurements and Monte Carlo results are superseded and must not be used as validation of the source circuit.

## Test matrix

The automated run performed 113 ngspice AC sweeps:
- trimmer positions 5%, 10%, 25%, 50%, 75%, 90%, 95%;
- external output loads 10 kΩ, 47 kΩ, 100 kΩ, 470 kΩ, 1 MΩ, 10 MΩ;
- 100 seeded independent uniform ±1% resistor trials, fixed seed 20261209;
- nominal capacitors and the TI vendor TL072 model held constant.

Each sweep: 20 Hz–20 kHz, 121 points. The sensitivity CSV is `LS_CAB_R1.5_SENSITIVITY.csv`.

## Corrected nominal response, 50% trimmer and 1 MΩ load

| Frequency | Gain |
|---:|---:|
| 50 Hz | -29.40 dB |
| 100 Hz | -15.30 dB |
| 150 Hz | -10.24 dB |
| 500 Hz | -20.02 dB |
| 1 kHz | -22.29 dB |
| 2 kHz | -25.40 dB |
| 5 kHz | -49.70 dB |
| 10 kHz | -75.85 dB |

Peak: -10.23 dB at 141.59 Hz (40 points/decade grid; trimmer sweep sometimes reports the adjacent 149.98 Hz point as the maximum).

## ±1% resistor Monte Carlo (100 trials)

| Metric | Min | Median | Max |
|---|---:|---:|---:|
| 50 Hz | -29.410 | -29.404 | -29.394 dB |
| 100 Hz | -15.309 | -15.303 | -15.293 dB |
| 150 Hz | -10.244 | -10.238 | -10.228 dB |
| 500 Hz | -20.021 | -20.015 | -20.005 dB |
| 1 kHz | -22.299 | -22.291 | -22.280 dB |
| 2 kHz | -25.415 | -25.400 | -25.384 dB |
| 5 kHz | -49.785 | -49.691 | -49.618 dB |
| 10 kHz | -75.965 | -75.848 | -75.717 dB |
| Peak gain | -10.234 | -10.228 | -10.218 dB |
| Peak frequency | 141.589 | 141.589 | 141.589 Hz |

**Finding:** ±1% resistor tolerance changes the sampled response very little (under 0.17 dB peak-to-peak at the listed frequencies). Tolerance is not the main explanation for the response mismatch.

## Trimmer sensitivity

At 5% to 95% wiper, peak level changes from -2.13 dB to -27.70 dB. Peak remains near 142–150 Hz. The trimmer primarily changes input level; it does not flatten the upper-midrange/high-frequency roll-off.

## Output load sensitivity

At 10 kΩ, peak is -11.10 dB; at 100 kΩ, -10.31 dB; at 1 MΩ, -10.23 dB; at 10 MΩ, -10.22 dB. Loads of 100 kΩ or higher barely affect the result. A normal high-impedance following input does not explain the shape mismatch.

## Comparison with the published Mesa / LS-Cab graph

The PDF page 1 chart is legible enough to establish the main shape:
- white trace is Mesa Boogie 4x12 Celestion V30;
- green trace is LS-Cab;
- frequency axis is logarithmic from 20 Hz to 20 kHz;
- green trace has a broad midrange plateau from roughly the 1 kHz region through several kHz, then a steep upper-frequency fall and resonant peaks.

R1.5 has a much steeper simulated upper-midrange/high-frequency decline: from its 141.6 Hz maximum to 5 kHz it falls by about 39.5 dB. This is not consistent with the broad midrange plateau visible on the green published trace. Therefore R1.5 is still **not a match** to the published LS-Cab response, and cannot be claimed to match the Mesa reference.

The published graph is a screenshot, not a raw measurement export. It has a log frequency axis and dB grid, so trace digitization is feasible, but a rigorous RMS error requires calibrating the exact plot-area coordinates and normalizing the plotted traces. Absolute amplitude comparison also requires knowing the author's input/output measurement convention.

## Conclusion and next action

- A2.2 wiring is now corrected in R1.5.
- DC and AC jobs complete successfully at 9 V and 12 V.
- ±1% resistor Monte Carlo and trimmer/load sweeps complete.
- Resistor tolerance, trimmer setting, and ordinary high-impedance output load do not account for the major high-frequency discrepancy.
- Do not adjust component values to force a match. The next engineering task is a full node-by-node schematic/netlist audit of the remaining filter stages, followed by calibrated digitization of the published green and white traces. The current R1.5 transfer function is not accepted as validated.
