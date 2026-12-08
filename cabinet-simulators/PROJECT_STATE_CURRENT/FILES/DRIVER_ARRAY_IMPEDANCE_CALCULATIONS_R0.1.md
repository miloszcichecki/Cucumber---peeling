# CAB FENDER — driver-array impedance calculation R0.1

**Branch:** `cab-fender-twin-bassman`  
**Status:** ANALYTIC CALCULATION COMPLETE / NGSPICE RUN NOT YET EXECUTED

The deck `CAB_FENDER_DRIVER_ARRAYS_R0.1.cir` injects 1 A AC into each aggregate electrical model. The resulting input voltage is numerically equal to complex impedance in ohms. The values below are independently calculated from the same parallel-RLC equivalent; they are not represented as an ngspice run.

## Aggregate models

Twin 2x12 C12N:
- Re=3.025 ohm, Le=0.450 mH
- motional RLC: 21.25 ohm || 3.6105 mH || 546.56 uF
- source baseline: inherited AB763 C12N proxy; Rmot=42.5 ohm per driver

Bassman 4x10 P10R:
- Re=1.670 ohm, Le=0.135 mH
- motional RLC: 13.6026 ohm || 1.50401 mH || 1788.82 uF
- source baseline: Jensen P10R 8-ohm datasheet; motional branch derived from Mms, Cms, BL and Qms

## Calculated complex impedance

| Frequency | Twin |Z| | Twin Z | Bassman |Z| | Bassman Z |
|---:|---:|---:|---:|---:|
| 20 Hz | 3.080 ohm | 3.035 + j0.525 | 1.687 ohm | 1.673 + j0.214 |
| 50 Hz | 3.479 ohm | 3.118 + j1.544 | 1.833 ohm | 1.700 + j0.684 |
| 97 Hz | 9.435 ohm | 5.804 + j7.438 | 15.273 ohm | 15.271 + j0.212 |
| 100 Hz | 11.124 ohm | 7.047 + j8.607 | 11.389 ohm | 9.228 - j6.674 |
| 113 Hz | 24.267 ohm | 24.235 + j1.239 | 3.595 ohm | 2.300 - j2.763 |
| 200 Hz | 3.594 ohm | 3.239 - j1.557 | 1.744 ohm | 1.695 - j0.411 |
| 1 kHz | 3.948 ohm | 3.029 + j2.533 | 1.835 ohm | 1.671 + j0.758 |
| 10 kHz | 28.407 ohm | 3.025 + j28.245 | 8.636 ohm | 1.670 + j8.473 |

The Twin 100 Hz result reproduces the repository's existing two-C12N model value (7.047 + j8.607 ohm; 11.124 ohm magnitude), providing a useful cross-check of the inherited model.

The P10R array shows a strong resonance around 97 Hz and a rising inductive impedance at high frequency. Its array DC resistance is 1.67 ohm, not the nominal 2-ohm impedance.

## Engineering interpretation

1. The two speaker systems are electrically distinct: the Bassman array has lower DC resistance and lower aggregate Le, but a stronger resonance peak in this model because of the P10R electromechanical parameters.
2. Neither 4-ohm nor 2-ohm nominal wiring should be used as a fixed resistor in the cabinet-simulator audio path. These figures describe the original power-amplifier speaker systems.
3. This electrical model is not the acoustic response. It does not include baffle diffraction, open-back rear-wave cancellation, enclosure panel geometry, cone breakup, or array spacing.
4. The P10R datasheet's stated R_ES=102 ohm is not used as the motional RLC resistance because it conflicts with the value derived from its published Fs, Mms, BL and Qms. The derived value is 54.41 ohm per driver. This discrepancy remains explicitly open.

## Validation state

- Source parameter transcription: PASS (manufacturer specification values transcribed).
- Algebraic array reduction: PASS (identical parallel branches).
- P10R electromechanical branch: PASS (Fs/Qes/Qts cross-checks agree within rounding).
- Twin inherited impedance cross-check at 100 Hz: PASS.
- ngspice deck execution: NOT RUN in this environment (ngspice executable unavailable).
- Acoustic transfer functions and analog filter synthesis: NOT RUN / OPEN.
