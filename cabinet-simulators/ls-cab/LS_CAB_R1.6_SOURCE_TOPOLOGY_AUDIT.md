# LS-Cab R1.6 — source topology correction audit

Date: 2026-12-09
Branch: `experiment/ls-cab-spice-twin-method-r0.1`
Source authority: user-provided `LS-Cab Build Doc (EN).pdf`, page 2 schematic.
Prior deck: R1.5 (not accepted as a faithful source reconstruction).

## Findings from direct high-resolution schematic inspection

Three material topology errors remain in R1.5:

1. **A2.1 is a voltage follower, not a non-inverting gain stage.** The source drawing ties pin 2 directly to pin 1. R25 connects the C23/C28 node to the R23/R26 junction. C24 connects the R23/R25/R26 junction to the R27/R28 bias node. R27 connects that bias node to the A2.1 output; R28 returns it to VREF.
2. **A3.1 is a voltage follower.** The source drawing ties pin 2 to pin 1. R20 connects the C18/R17 node to the output node; R17 returns that RC node to VREF. R1.5 incorrectly used the R20/R17 junction as the op-amp inverting input, converting the follower into a gain stage.
3. **C27 is connected to the A3.2 output/pin-7 feedback node, not signal ground.** Its other terminal is the R24/R29 junction. C29, by contrast, is connected from the A3.2 non-inverting input node to signal ground.

These corrections are made in the R1.6 decks without changing any published component values.

## Topology retained

- A1.1: inverting active filter; non-inverting input at VREF.
- A1.2: non-inverting active stage with C21/R21/R22/C22 feedback network.
- A2.1: voltage follower with R23/R25/R26/C23/C24/C28/R27/R28 external network.
- A2.2: voltage follower.
- A3.1: voltage follower.
- A3.2: voltage follower with C27 feedback-to-output path and C29 shunt to ground.

## Model and test assumptions

- Three dual TL072 packages, six amplifier sections.
- TI SLOJ067 TL072 macro-model used unchanged; model vendor is a simulation choice, not proof of original silicon manufacturer.
- Single positive rail, tested at 9 V and 12 V; VREF divider remains 22 kΩ / 22 kΩ.
- R2 500 kΩ trimmer initially represented at 50% travel; source adjustment procedure does not specify the plot setting.
- Output load 1 MΩ is an explicit analyzer-input scenario; source document does not specify measurement load.
- Resistors nominal; ±1% metal-film is the user's modelling assumption. Capacitor tolerance remains unspecified by the source.
- AC input 1 V, sweep 20 Hz–20 kHz, 133 points/decade.

## BOM transcription guard

Source BOM count is **30 fixed resistors and 27 capacitors**, plus one 500 kΩ trimmer and three TL072 DIP-8 packages (six amplifier sections). R2A/R2B in the deck represent one physical trimmer; RLOAD is a test load, not a BOM part. The R1.6 sensitivity workflow asserts exact value/count matches before running its 113-case sensitivity matrix.

## First corrected simulation result

- ngspice 45.2 run: PASS at 9 V and 12 V; 400 AC points per supply.
- VREF: 4.500156 V at 9 V; 6.000154 V at 12 V.
- Peak: -11.043 dB at 146.45 Hz (50% trimmer, 1 MΩ load).
- The digitized comparison is normalized at 1 kHz because absolute plot reference level is unknown.
- The corrected model gives approximately 2.4 dB RMS versus the green LS-Cab trace over 50 Hz–5 kHz, but about 28.6 dB RMS over 6–20 kHz. Whole-band RMS is about 12.3 dB. This is pixel-derived, not laboratory metrology.

## Sensitivity status

- BOM guard: PASS (30 fixed resistors, 27 capacitors, one trimmer, six TL072 sections).
- 100 seeded ±1% fixed-resistor Monte Carlo trials: PASS.
- Seven-position trimmer sweep: PASS.
- Six-load output-impedance sweep (10 kΩ–10 MΩ): PASS.
- The resistor, trim, and load sensitivities do not explain the high-frequency mismatch.

## Acceptance

R1.6 has passed DC convergence, 9 V / 12 V AC execution, BOM guard, and the specified resistor/trimmer/load sensitivity matrix. It is a corrected source-topology candidate with a partial 50 Hz–5 kHz shape match; full-band response match is **NOT PASSED**. No component-value fitting to the Mesa plot is permitted. See `LS_CAB_R1.6_MEASUREMENT_AND_MESA_COMPARISON.md` for the detailed comparison.
