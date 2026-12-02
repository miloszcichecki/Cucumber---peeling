# AB763 C-FD control potentiometer terminal ledger — R1.28

**Date:** 2026-12-02  
**Branch:** main  
**Purpose:** freeze the electrical role of each control-pot lug for the canonical schematic/netlist. This is a terminal-function ledger; it is not a claim that physical lug orientation is invariant across potentiometer manufacturers.

## Evidence and convention

Primary drawing: Fender Twin Reverb AB763 C-FD schematic and matching C-FD chassis layout:
- https://img1.wsimg.com/blobby/go/1ea1afec-65fc-4884-8a57-feba2037cbeb/downloads/Fender-Twin-Reverb-AB763-Schematic.pdf
- https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

The functional connections below were reconciled against the independent terminal-level redraw at https://circuitcodex.com/amps/ab763-twin/ and its published layout data. That redraw is corroborating evidence, not a substitute for the factory sheets. Lug numbering is recorded in the redraw's own convention: lug 1 = grounded/low end where applicable, lug 2 = wiper, lug 3 = high end. Before a PCB footprint is frozen, verify the chosen physical pot's lug orientation from its manufacturer drawing.

## Potentiometer terminal matrix

| Control | Value/taper | Lug 1 | Lug 2 (wiper) | Lug 3 | Closure |
|---|---|---|---|---|---|
| NORMAL TREBLE | 250 kΩ-A | 0.1 µF bass-cap node / top of Normal Bass pot | NORMAL Volume lug 3 (stack output) | 250 pF treble-cap feed from V1A plate | Functional lug topology closed |
| NORMAL BASS | 250 kΩ-A | NORMAL Middle lug 3 | Strapped to lug 3 | 0.1 µF bass-cap node / NORMAL Treble lug 1 | Functional lug topology closed |
| NORMAL MIDDLE | 10 kΩ-A | Ground | Strapped to lug 3 | 0.047 µF middle-cap feed | Functional lug topology closed |
| NORMAL VOLUME | 1 MΩ-A | Ground | V1B grid (pin 7) | NORMAL Treble lug 2 | Functional lug topology closed |
| VIBRATO TREBLE | 250 kΩ-A | 0.1 µF bass-cap node / top of Vibrato Bass pot | VIBRATO Volume lug 3 (stack output) | 250 pF treble-cap feed from V2A plate | Functional lug topology closed |
| VIBRATO BASS | 250 kΩ-A | VIBRATO Middle lug 3 | Strapped to lug 3 | 0.1 µF bass-cap node / VIBRATO Treble lug 1 | Functional lug topology closed |
| VIBRATO MIDDLE | 10 kΩ-A | Ground | Strapped to lug 3 | 0.047 µF middle-cap feed | Functional lug topology closed |
| VIBRATO VOLUME | 1 MΩ-A | Ground | V2B grid (pin 7) | VIBRATO Treble lug 2 | Functional lug topology closed |
| REVERB | 100 kΩ-L | Ground | 470 kΩ feed to V4B mix-driver grid | 0.003 µF coupling from V4A recovery plate | Functional lug topology closed |
| INTENSITY | 50 kΩ-RA | Ground | Optocoupler LDR to ground | V4B 0.1 µF output node and Vibrato 220 kΩ mix resistor | Functional lug topology closed |
| SPEED | 3 MΩ-RA | Fixed 100 kΩ speed-limit resistor to ground | Wiper | Lug 3 strapped to lug 2; oscillator phase-shift ladder node | Functional rheostat topology closed |
| BIAS BALANCE | 10 kΩ-L | Lower end of bias divider / 27 kΩ leg | Negative-bias output to both 220 kΩ phase-group grid returns | Raw rectified/filtered negative-bias feed | Functional topology corroborated; exact factory lug orientation/polarity remains subject to bias-source closure |

## Bright switches

Each channel has a switched 120 pF capacitor across its Volume control's high end and wiper:
- switch OPEN: bright capacitor disconnected;
- switch CLOSED: 120 pF bridges Volume lug 3 to Volume lug 2.

Do not model the Bright switch as a series signal mute. Exact switch contact hardware/lug numbering is not printed on the C-FD layout.

## Netlist implementation rules

1. Implement every control as an explicit three-terminal potentiometer with the wiper represented separately; do not reduce it to a fixed resistor.
2. Preserve the Bass and Middle wiper-to-lug-3 straps. These controls are rheostats in the factory wiring.
3. Treble wipers alone carry the tone-stack outputs to the Volume high ends.
4. Volume wipers feed the second-stage grids; the bright capacitor is switched across the Volume high end and wiper.
5. The Reverb wiper feeds the 470 kΩ return resistor. Its grounded end and zero-setting behaviour must be retained.
6. The Intensity pot remains in the Vibrato mix path; the LDR shunts its wiper to ground. Do not move the LDR to the pot's high end.
7. The Speed pot is wired as a rheostat with wiper strapped to lug 3.
8. Keep bias balance as a distinct chassis control, not a front-panel audio control. Its detailed terminal closure is tracked with the bias supply, not inferred from the audio-pot numbering convention.

## Open physical details

- Manufacturer-specific clockwise/counter-clockwise orientation and mechanical lug view are not established by the electrical drawings. PCB footprint orientation must be checked against the selected part's datasheet.
- Bright switch physical lug numbering remains OPEN.
- Bias balance's physical lug orientation, diode polarity and filter-cap polarity remain governed by the separate bias reconciliation item; this note does not close those.
- Pot tolerance, taper spread, wiper resistance and end-stop residual resistance must be represented in the later vintage-tolerance model.

## Status

- Audio-control electrical lug functions: **CLOSED AT FUNCTIONAL TERMINAL LEVEL**.
- Bright switch electrical action: **CLOSED**; physical lugs OPEN.
- Bias balance electrical function: **CORROBORATED**; physical lug/polarity details OPEN.
- Full socket pin-to-net transcription: **INCOMPLETE**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Full-reference ngspice validation: **NOT RUN**.
