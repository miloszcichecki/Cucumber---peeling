# CAB FENDER — full-band target reconciliation and upper-band EQ synthesis R0.1

**Status: analytical synthesis only; not a circuit-level PASS.**  
**Scope:** Twin Reverb 2×12 and Tweed Bassman 5F6-A 4×10 only.  
**Reference basis:** `ACOUSTIC_MODEL_BASIS_R0.1.md`, `LOW_FREQUENCY_FILTER_DESIGN_R0.1.md`, low-frequency SPICE deck R0.4.

## 1. Why this checkpoint exists

The repository contains two sets of low-frequency response checkpoints that are not identical:
- the acoustic model's provisional combined cabinet/speaker target table;
- the low-frequency filter report's target vectors used by the R0.4 ngspice CI.

They must not be silently treated as the same data. The R0.4 deck's reported PASS establishes agreement with the second vector only. It does not establish agreement with the acoustic target table.

## 2. Numerical discrepancy requiring closure

Values below are dB relative to 1 kHz. Delta = R0.4 CI target minus acoustic-model target.

| Frequency | Twin acoustic | Twin R0.4 CI | Twin delta | Bassman acoustic | Bassman R0.4 CI | Bassman delta |
|---:|---:|---:|---:|---:|---:|---:|
| 40 Hz | -27.31 | -26.787 | +0.523 | -19.78 | -18.486 | +1.294 |
| 50 Hz | -21.52 | -20.997 | +0.523 | -10.73 | -9.435 | +1.295 |
| 70 Hz | -12.94 | -12.424 | +0.516 | -10.10 | -8.808 | +1.292 |
| 80 Hz | -9.73 | -9.209 | +0.521 | -8.56 | -7.267 | +1.293 |
| 100 Hz | -5.08 | -4.567 | +0.513 | -4.65 | -3.363 | +1.287 |
| 113 Hz | -3.21 | -2.697 | +0.513 | -1.83 | -0.543 | +1.287 |
| 150 Hz | -1.01 | -0.500 | +0.510 | +6.49 | +7.767 | +1.277 |
| 200 Hz | -0.51 | -0.005 | +0.505 | +6.25 | +7.519 | +1.269 |
| 250 Hz | -0.45 | +0.048 | +0.498 | +3.09 | +4.339 | +1.249 |
| 500 Hz | -0.40 | +0.017 | +0.417 | -0.33 | +0.759 | +1.089 |
| 1 kHz | 0.00 | 0.000 | 0.000 | 0.00 | 0.000 | 0.000 |

The low-frequency CI vectors are therefore not a direct transcription of the acoustic target table. The offsets are nearly constant through much of the low-frequency band, suggesting a normalization or target-generation difference, but the cause is not yet established. Do not patch component values to conceal this discrepancy. Before a final LF acceptance, regenerate the acoustic model and circuit target vectors from one shared mathematical definition and one normalization reference.

## 3. Upper-band target checkpoints

The acoustic-model document gives the following normalized response points above 1 kHz:

| Frequency | Twin target | Bassman target |
|---:|---:|---:|
| 1.5 kHz | +1.21 dB | +1.92 dB |
| 2 kHz | +2.47 dB | +1.15 dB |
| 3 kHz | -0.11 dB | +2.27 dB |
| 4 kHz | +3.32 dB | -2.71 dB |
| 6 kHz | +0.45 dB | -3.00 dB |
| 8 kHz | -4.03 dB | -7.34 dB |
| 10 kHz | -7.30 dB | -10.75 dB |

These are still provisional hand-fitted response-chart targets, not measured cabinet traces. The uncertainty recorded in the source basis is approximately ±2 dB.

## 4. Analytical peaking-EQ fit

A cascade of four second-order peaking sections plus one second-order low-pass was fitted to the seven upper-band checkpoints per channel. The peaking-section centre frequencies and Q values were held at the provisional chart-fit feature locations/Q values; the peaking gains and final low-pass corner/Q were adjusted by least squares.

Model used for each peaking section:

`H(s) = (s² + (A/Q)·ω₀·s + ω₀²) / (s² + (1/Q)·ω₀·s + ω₀²)`, with `A = 10^(GdB/40)`.

Final low-pass model:

`HLP(s) = ωc² / (s² + (ωc/Q)·s + ωc²)`.

### Twin candidate fit

| Section | Centre | Q | Fitted section gain |
|---|---:|---:|---:|
| PEQ-T1 | 2.0 kHz | 1.5 | +4.524 dB |
| PEQ-T2 | 3.0 kHz | 3.0 | -5.021 dB |
| PEQ-T3 | 4.0 kHz | 2.5 | +7.729 dB |
| PEQ-T4 | 6.0 kHz | 3.0 | +3.656 dB |
| LP-T | 6.917 kHz | 0.663 | 2nd order |

RMS error at the seven upper-band checkpoints: **0.117 dB**.

### Bassman candidate fit

| Section | Centre | Q | Fitted section gain |
|---|---:|---:|---:|
| PEQ-B1 | 1.5 kHz | 1.5 | +2.969 dB |
| PEQ-B2 | 3.0 kHz | 2.0 | +6.391 dB |
| PEQ-B3 | 4.2 kHz | 3.0 | -6.816 dB |
| PEQ-B4 | 5.5 kHz | 3.0 | +4.045 dB |
| LP-B | 5.724 kHz | 0.610 | 2nd order |

RMS error at the seven upper-band checkpoints: **0.181 dB**.

The fitted PEQ gain is the gain of each section at its own centre frequency, not the net cabinet response at that frequency; neighbouring sections overlap. These numbers are an analytical transfer-function fit, not final component values.

## 5. Important implementation limitation

No actual op-amp circuit topology or passive component values are released by this fit. The next circuit step is to realize the peaking sections with a practical active topology (for example, multiple-feedback band-pass branches summed with a unity/dry path, or a validated active biquad), then calculate E-series THT values and verify the assembled network in ngspice.

For each channel, the circuit-level validation must include:
- dense AC sweep from 20 Hz to 20 kHz and error against one reconciled target curve;
- 1 kHz absolute gain and inter-channel level difference;
- input/output impedance and specified load;
- real op-amp macromodel on +12 V / 0 V / −12 V;
- common-mode and output swing, GBW/phase margin, capacitive-load stability;
- transient response at multiple levels, noise and distortion;
- 1% resistor / realistic capacitor tolerance corners and paired-component mismatch.

## 6. Acceptance status

- Low-frequency R0.4 network: prior CI PASS against its own CI vector only.
- Agreement of low-frequency R0.4 network with the acoustic-model target table: **NOT ESTABLISHED**; discrepancy above is open.
- Upper-band target fit: **ANALYTICAL FIT PASS at selected points only**; not a circuit PASS.
- Complete Twin cabinet simulator: **NOT COMPLETE**.
- Complete Bassman cabinet simulator: **NOT COMPLETE**.
- Full schematic/BOM/PCB/manufacturing package: **NOT RELEASED**.

## 7. Restore instruction

Continue from this report and the R0.4 deck. First reconcile the low-frequency normalization. Then choose and synthesize an actual realizable active peaking-filter topology; do not jump directly from these transfer-function coefficients to a fabrication BOM.
