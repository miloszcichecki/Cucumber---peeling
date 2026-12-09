# LS-Cab TL072 R1.4 — first converged schematic-derived run and Mesa reference comparison

Date: 2026-12-09  
Branch: `experiment/ls-cab-spice-twin-method-r0.1`  
Workflow run: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48204214759  
Commit: `fdb3d0245d66e196ed2eaea77ac0755320012b3c`  
Simulator: ngspice 45.2 / GitHub Actions  
Model: TI TL072/TL072A/TL072B macro-model SLOJ067, mirrored unchanged in `TL072_TI.lib`

## What is actually being compared

The user-provided `LS-Cab Build Doc (EN).pdf`, page 1, explicitly identifies:
- white trace: real Mesa Boogie 4x12 loaded with Celestion Vintage 30 speakers;
- green trace: LS-Cab.

This is the only Mesa reference data located in the project materials. It is a raster screenshot of a comparative response plot, not a raw frequency-response export, a WAV impulse response, or a full commercial Mesa IR pack. The plot shows a dB vertical scale but does not provide legible numeric frequency-axis labels or raw trace data. Therefore a strict frequency-by-frequency error metric cannot be calculated from this PDF alone.

## R1.4 schematic corrections

A high-resolution reread of page 2 resolved two important wiring errors:
- A3.1 is a non-inverting stage. Its inverting input is the R17/R20 junction (not the output pin). R17 returns to the 1/2U bias rail; R20 (150 ohm) is the feedback resistor from output to that junction.
- C27 (2.2 nF) is connected from the R24/R29 junction to signal ground, not to 1/2U and not to a floating node.

The earlier R1.0, R1.3 and intermediate R1.3 runs are withdrawn as valid comparisons. R1.4 includes these corrections.

## Circuit and test conditions

- Six TL072 amplifier sections in three DIP-8 packages.
- Single positive supply, tested at 9 V and 12 V.
- 1/2U divider: 22 kΩ / 22 kΩ with the PDF-listed bypass capacitors.
- Trimmer: 500 kΩ modelled at 50% only for this initial run. The PDF does not state the final trimmer position used for its graph.
- Resistors: PDF nominal values; user-approved ±1% is the tolerance assumption, but this run is nominal, not Monte Carlo.
- Capacitors: PDF nominal values and listed dielectric families; the PDF does not state tolerance grades.
- Output load: 1 MΩ test load, explicitly an assumed analyzer input and not a BOM part. The PDF does not specify output measurement impedance.
- AC input: 1 V AC small signal.
- Sweep: 20 Hz–20 kHz, 40 points/decade, 121 points.

## DC operating point

| Node | 9 V run | 12 V run |
|---|---:|---:|
| Supply | 9.0000 V | 12.0000 V |
| 1/2U | 4.5002 V | 6.0002 V |
| A1.1 output | 4.5002 V | 6.0002 V |
| A1.2 output | 4.5002 V | 6.0002 V |
| A2.1 output | 4.5002 V | 6.0002 V |
| A2.2 output | 4.5002 V | 6.0002 V |
| A3.1 output | 4.5002 V | 6.0002 V |
| A3.2 output | 4.5002 V | 6.0002 V |

Both operating points converge. The TL072 model's small-signal AC response is identical at 9 V and 12 V in these runs.

## Nominal AC response

| Frequency | Gain at 9 V | Gain at 12 V |
|---:|---:|---:|
| 20 Hz | -46.29 dB | -46.29 dB |
| 50 Hz | -22.22 dB | -22.22 dB |
| 100 Hz | -9.71 dB | -9.71 dB |
| 150 Hz | -6.48 dB | -6.48 dB |
| 200 Hz | -9.92 dB | -9.92 dB |
| 500 Hz | -18.15 dB | -18.15 dB |
| 1 kHz | -20.25 dB | -20.25 dB |
| 2 kHz | -22.15 dB | -22.15 dB |
| 3 kHz | -26.55 dB | -26.55 dB |
| 5 kHz | -41.42 dB | -41.42 dB |
| 7 kHz | -65.14 dB | -65.14 dB |
| 10 kHz | -67.45 dB | -67.45 dB |
| 20 kHz | -81.72 dB | -81.72 dB |

Peak: -6.23 dB at 141.59 Hz.

## Agreement with the Mesa trace

- The simulated low-frequency rise and broad maximum near 140 Hz are qualitatively consistent with the left-hand rise and low-frequency hump in the PDF's white Mesa trace.
- The R1.4 response then falls substantially through the mid/high band. In the PDF, the white Mesa trace appears to retain a much flatter mid/high plateau before its steep upper-frequency decline.
- Therefore the current nominal R1.4 result does **not** yet reproduce the full Mesa reference shape. The main visible disagreement is the mid/high-frequency shoulder and the onset/steepness of the upper-frequency roll-off.
- Because the PDF graph has no usable frequency-axis labels or raw data, this is a visual/shape comparison only. No honest numerical RMS error or percentage match can be reported.
- The 50% trimmer setting and 1 MΩ load are test assumptions, not source-specified conditions. They must be swept before the result can be called a final validation.

## Status

- R1.4 DC operating point: PASS at 9 V and 12 V.
- R1.4 AC sweep: PASS, 121 points at each supply.
- Mesa reference shape: PARTIAL match at low-frequency hump; NOT MATCHED across full band.
- ±1% resistor tolerance envelope: NOT YET RUN.
- Trimmer sweep and output-load sensitivity: NOT YET RUN.
- Strict numeric validation against Mesa: BLOCKED by missing raw Mesa response data and unlabeled frequency axis in the PDF.

**Conclusion:** This is the first converged R1.4 TL072 run after correcting A3.1 feedback and C27 grounding. It demonstrates that the circuit can be simulated with a real TL072 vendor macromodel and stable 1/2U bias. It does not yet demonstrate that LS-Cab matches the measured Mesa 4x12 V30 response. Do not tune component values to the plotted curve; first complete the trimmer/load/tolerance sensitivity checks and obtain a source trace with frequency calibration if possible.
