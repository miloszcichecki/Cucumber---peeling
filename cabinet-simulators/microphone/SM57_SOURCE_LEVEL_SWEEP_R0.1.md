# SM57 nominal source-level transient test R0.1

This deck checks only the electrical Thevenin equivalent derived from the published nominal sensitivity and output impedance. It does not claim to model the capsule, diaphragm, frequency response, distortion, or maximum SPL.

- Sensitivity: -56 dBV/Pa = 1.584893 mV RMS/Pa at 1 kHz.
- Actual output impedance: 310 Ω represented as a series resistor.
- Receiving load: 100 kΩ.
- Six independent transient cases: 94, 100, 110, 120, 130 and 140 dB SPL equivalent.
- Expected load transfer: 100k/(100k+310) = 0.996906, or -0.0269 dB.
- Run in ngspice with: `ngspice -b SM57_SOURCE_LEVEL_SWEEP_R0.1.cir`.

The .measure RMS windows cover the final two cycles of the 1 kHz sine. Compare measured values with the open-circuit sensitivity table in `SM57_SENSITIVITY_AND_INPUT_LEVEL_BUDGET_R0.1.md`, applying the 0.996906 load ratio.

This is a source/interface check, not the physical active-filter validation. The latter remains open and must use the chosen op-amp macromodel on ±12 V.
