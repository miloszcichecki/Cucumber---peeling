# SM57 — TLE2074AIN PDIP-14 channel and pin map R0.1

Date: 2026-12-07  
Status: package-level pin assignment verified against the TI TLE207x/TLE207xA Rev. D datasheet; board-level symbol/footprint/netlist verification remains open.

## 1. Package pinout — PDIP-14, top view

| Function | Pin | Function | Pin |
|---|---:|---|---:|
| Channel A output | 1 | Channel D output | 14 |
| Channel A inverting input | 2 | Channel D inverting input | 13 |
| Channel A non-inverting input | 3 | Channel D non-inverting input | 12 |
| VCC+ | 4 | VCC− | 11 |
| Channel B non-inverting input | 5 | Channel C non-inverting input | 10 |
| Channel B inverting input | 6 | Channel C inverting input | 9 |
| Channel B output | 7 | Channel C output | 8 |

Power assignment for the microphone card: pin 4 = +12 V; pin 11 = −12 V. This is the PDIP-14 J/N package pinout, not the 16-pin SOIC pinout. Do not copy the SOIC-16 pin numbers into the PDIP footprint.

## 2. Functional channel allocation for one microphone path

| Package/channel | Function | +IN | −IN | OUT |
|---|---|---:|---:|---:|
| U1A | Input HP buffer | 3 | 2 | 1 |
| U1B | Peak 1 MFB band-pass | 5 | 6 | 7 |
| U1C | Peak 1 MFB output buffer | 10 | 9 | 8 |
| U1D | Peak 1 dry-minus-inverted-MFB summer | 12 | 13 | 14 |
| U2A | Peak 2 MFB band-pass | 3 | 2 | 1 |
| U2B | Peak 2 MFB output buffer | 5 | 6 | 7 |
| U2C | Peak 2 dry-minus-inverted-MFB summer | 10 | 9 | 8 |
| U2D | Final output buffer | 12 | 13 | 14 |

Each package has pin 4 on +12 V and pin 11 on −12 V. Decouple each package locally at its supply pins; place the high-frequency ceramic bypass capacitors close to pins 4 and 11, with a nearby local return.

## 3. Two independent microphone paths

- MIC1 uses U1 and U2.
- MIC2 uses U3 and U4, with the same channel allocation.
- Total population for two independent channels: four TLE2074AIN PDIP-14 packages.
- No signal-stage op-amp, feedback network, dry path, gain trim or filter component is shared between MIC1 and MIC2.
- Position/axis controls remain downstream and independently adjustable for each microphone path.

## 4. Model-to-package correspondence

The TI SLOJ114 macro-model is a single amplifier with pins +IN, −IN, +VS, −VS, OUT. The circuit deck instantiates each physical channel as an individual macro-model instance. This document maps those eight model instances to the two physical PDIP-14 packages; it does not claim that the single-amplifier macromodel simulates package-level crosstalk or shared-supply coupling.

| SPICE instance | Physical package channel |
|---|---|
| XU1A | U1A |
| XU1B | U1B |
| XU1C | U1C |
| XU1D | U1D |
| XU2A | U2A |
| XU2B | U2B |
| XU2C | U2C |
| XU2D | U2D |

## 5. Release checks still required

1. Confirm the KiCad symbol pin numbers and PDIP-14 footprint pad numbers against the table above.
2. Run ERC and pad-level netlist comparison after the schematic is generated.
3. Check package orientation, notch/pin-1 marking and socket footprint before PCB release.
4. Verify ±12 V decoupling, shared supply impedance, crosstalk and thermal current for the full four-package dual-microphone card.
5. Do not freeze TLE2074AIN as the final op-amp until the complete noise, headroom, capacitive-load stability and passive-corner tests are reviewed.

## 6. Datasheet source

Texas Instruments, TLE207x, TLE207xA Excalibur Low-Noise High-Speed Operational Amplifiers, Rev. D, Figure 5-4 (TLE2074/TLE2074A J, N or W package, top view):  
https://www.ti.com/lit/ds/symlink/tle2074.pdf
