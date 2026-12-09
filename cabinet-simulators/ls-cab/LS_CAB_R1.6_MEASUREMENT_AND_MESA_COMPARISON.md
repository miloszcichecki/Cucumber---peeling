# LS-Cab R1.6 — measured response and Mesa comparison

Date: 2026-12-09
Branch: `experiment/ls-cab-spice-twin-method-r0.1`
R1.6 simulation commit: `cb998009f8df4f085b408dcd532f7865ea496aea`
Sensitivity commit: `53c762cc29be6a3ef5f779a313c8cab1a425c652`
Ngspice workflow run: [48207045711 — corrected nominal 9 V / 12 V](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48207045711)
Sensitivity workflow run: [48207293838 — BOM guard, 100 resistor trials, trim and load](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48207293838)

## Reference-data limit

The only Mesa response source currently available in the project is the raster comparison graph on page 1 of the user-supplied `LS-Cab Build Doc (EN).pdf`. It labels:
- white trace: Mesa Boogie 4x12 with Celestion Vintage 30;
- green trace: LS-Cab.

This is not a Mesa IR/WAV pack, raw impulse response, or raw frequency-response export. No microphone, distance, room, measurement input/output impedance, or absolute SPL reference is stated. Therefore this report compares response shape only; it does not claim an exact reproduction of a commercial Mesa IR pack.

## Digitization method

- Frequency axis calibrated as logarithmic, 20 Hz to 20 kHz.
- Vertical dB grid calibrated from 0 dB at the top to approximately -132 dB at the bottom.
- White and green traces extracted separately from the page-1 raster image.
- All three curves normalized to 0 dB at 1 kHz before residual calculation.
- Trace pixels overlap and the source is rasterized; values and RMS residuals are approximate. They are useful for engineering comparison, not laboratory-grade metrology.

## R1.6 corrected source topology

R1.5 contained three material schematic transcription errors, corrected in R1.6:
1. A2.1 is a voltage follower, not a non-inverting gain stage.
2. A3.1 is a voltage follower, not a non-inverting gain stage.
3. C27 connects from the R24/R29 junction to the A3.2 output/pin-7 node, not to signal ground.

No published component value was changed.

## Simulation result

Simulator: ngspice 45.2; TI SLOJ067 TL072 macro-model unchanged; three dual TL072 packages / six sections.

| Metric | 9 V | 12 V |
|---|---:|---:|
| VREF | 4.500156 V | 6.000154 V |
| A1.1 output DC | 4.500169 V | 6.000167 V |
| A1.2 output DC | 4.500181 V | 6.000179 V |
| A2.1 output DC | 4.500191 V | 6.000188 V |
| A2.2 output DC | 4.500159 V | 6.000156 V |
| A3.1 output DC | 4.500169 V | 6.000166 V |
| A3.2 output DC | 4.500178 V | 6.000176 V |

Both operating points converge. The macro-model gives the same small-signal AC response at 9 V and 12 V in this test.

Nominal conditions: 50% input trimmer, 1 MΩ output load, 1 V AC source, nominal component values, 20 Hz–20 kHz, 400 points.

- Peak: -11.043 dB at 146.45 Hz.
- 1 kHz: -21.069 dB.
- 5 kHz: -24.378 dB.
- 7 kHz: -38.860 dB.
- 10 kHz: -55.398 dB.
- 20 kHz: -78.046 dB.

## Shape comparison — normalized at 1 kHz

| Frequency | Mesa white | LS-Cab green | R1.6 simulation |
|---:|---:|---:|---:|
| 20 Hz | -51.1 dB | -34.5 dB | -29.1 dB |
| 30 Hz | -34.9 dB | -23.6 dB | -19.9 dB |
| 50 Hz | -15.6 dB | -9.5 dB | -9.3 dB |
| 100 Hz | +5.1 dB | +4.8 dB | +4.9 dB |
| 150 Hz | +8.9 dB | +10.3 dB | +10.0 dB |
| 200 Hz | +9.5 dB | +11.2 dB | +7.5 dB |
| 500 Hz | +0.9 dB | +2.6 dB | +0.7 dB |
| 1 kHz | 0.0 dB | 0.0 dB | 0.0 dB |
| 2 kHz | -3.3 dB | +1.1 dB | +1.5 dB |
| 3 kHz | +0.5 dB | +3.3 dB | +0.9 dB |
| 5 kHz | +4.8 dB | +4.8 dB | -3.3 dB |
| 7 kHz | +1.0 dB | +4.3 dB | -18.4 dB |
| 10 kHz | -8.4 dB | -4.5 dB | -34.3 dB |
| 15 kHz | -18.4 dB | -18.8 dB | -46.0 dB |
| 20 kHz | -52.9 dB | -35.6 dB | -57.0 dB |

### RMS shape residuals

| Comparison | Frequency band | RMS |
|---|---:|---:|
| LS-Cab green vs Mesa white | 50 Hz–5 kHz | 3.18 dB |
| R1.6 vs LS-Cab green | 20 Hz–500 Hz | 2.69 dB |
| R1.6 vs LS-Cab green | 500 Hz–5 kHz | 2.75 dB |
| R1.6 vs LS-Cab green | 50 Hz–5 kHz | 2.43 dB |
| R1.6 vs Mesa white | 50 Hz–5 kHz | 3.05 dB |
| R1.6 vs LS-Cab green | 1–6 kHz | 4.24 dB |
| R1.6 vs LS-Cab green | 6–20 kHz | 28.64 dB |
| R1.6 vs LS-Cab green | 20 Hz–20 kHz | 12.32 dB |

The corrected model tracks the broad guitar-band shape well: about 2.4 dB RMS against the green trace from 50 Hz to 5 kHz, and about 3.1 dB RMS against the plotted Mesa trace over the same band. The high-frequency region is not reproduced: R1.6 rolls off too early/strongly relative to the green trace, especially around 5–15 kHz.

For context, R1.5 had 11.03 dB RMS over 500 Hz–5 kHz and 49.21 dB over 6–20 kHz. R1.6 reduces the full-band residual from about 22.57 dB to 12.32 dB, but does not pass full-band shape matching.

## Sensitivity validation

The R1.6 workflow completed 113 ngspice cases and passed its automatic BOM guard:
- 30 fixed resistors;
- 27 capacitors;
- one 500 kΩ trimmer;
- six TL072 amplifier sections (three DIP-8 packages).

### Fixed-resistor tolerance

100 independent seeded Monte Carlo trials, every fixed resistor varied independently and uniformly by ±1%; capacitors held nominal.

| Metric | Min | Median | Max |
|---|---:|---:|---:|
| Peak gain | -11.182 dB | -11.048 dB | -10.905 dB |
| Peak frequency | 143.94 Hz | 146.45 Hz | 146.45 Hz |
| Gain at 5 kHz | -24.786 dB | -24.359 dB | -24.095 dB |
| Gain at 7 kHz | -39.448 dB | -38.850 dB | -38.355 dB |
| Gain at 10 kHz | -55.848 dB | -55.411 dB | -55.045 dB |

After normalization at 1 kHz, the full 100-trial spread is about 0.57 dB peak-to-peak at 5 kHz, 1.15 dB at 7 kHz, and 0.83 dB at 10 kHz. The ±1% resistor tolerance assumption cannot explain the 20–30 dB high-frequency mismatch.

### Trimmer and output load

- Trimmer sweep: 5% to 95% travel changes absolute level by about 25.6 dB, but normalized response shape changes by less than 0.01 dB at the checked upper-band points.
- Output load sweep: 10 kΩ to 10 MΩ changes peak gain by about 0.88 dB and gain at 1 kHz by about 0.83 dB. Normalized shape changes by less than 0.003 dB at 5 kHz.
- Therefore the unspecified trim position and a normal high-impedance output load do not explain the high-frequency shape mismatch.

## Engineering conclusion

**Partial pass — 50 Hz to 5 kHz response shape. Full-band match: not passed.**

The source-corrected R1.6 netlist is materially more faithful than R1.5 and reproduces the plotted LS-Cab/Mesa broad guitar-band shape within roughly 2.4–3.2 dB RMS after normalization. The remaining major discrepancy is above about 5–6 kHz. It is not explained by ±1% resistor spread, trimmer setting, or output loading.

Do not alter published component values to force a graph fit. The next useful evidence would be the original Mesa/LS-Cab raw sweep or WAV impulse response and the author's measurement chain. Without that, the high-frequency difference cannot be uniquely attributed to circuit transcription, speaker/microphone/room response, or measurement normalization.
