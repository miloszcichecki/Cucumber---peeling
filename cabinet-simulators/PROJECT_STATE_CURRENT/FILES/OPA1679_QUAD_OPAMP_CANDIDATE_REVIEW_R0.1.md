# CAB-FENDER quad op-amp candidate review R0.1

**Date:** 2026-12-06  
**Branch:** `cab-fender-twin-bassman`  
**Status:** preferred macromodel-evaluation candidate; NOT final BOM selection.

## 1. Candidate

**Texas Instruments OPA1679IDR** — quad audio op amp, SOIC-14, active production part. Five packages provide the current 20-channel architecture. Because the user prefers THT passives and cannot solder SMD, use a SOIC-14-to-2.54 mm DIP-14 adapter module; the SMD device should be preassembled on the adapter. Do not require the user to hand-solder SOIC.

TI lists OPA1679IDR as an active-production SOIC-14 orderable. The TI store page currently shows it out of stock; distributor availability has not been checked. The OPA1679 family is also available in TSSOP-14 and WQFN-16, but SOIC-14 is the preferred adapter footprint for this project.

## 2. Datasheet facts relevant to this design

From TI OPA167x datasheet Rev. E:
- Quad amplifier, 4 channels/package.
- GBW: 16 MHz typical, unity-gain stable.
- Slew rate: 9 V/µs typical.
- Input voltage noise density: 4.5 nV/√Hz at 1 kHz.
- THD+N: 0.0001% typical at 1 kHz under the datasheet test conditions.
- Quiescent current: 2 mA/channel typical; 2.5 mA maximum at 25°C; 2.8 mA maximum over the extended temperature test range.
- Dual-supply range: ±2.25 V to ±18 V.
- Common-mode input range: (V−)+0.5 V to (V+)-2 V.
- Output swing: within 0.8 V of either rail under the stated 2 kΩ load conditions.
- Quad SOIC-14 pinout: OUT A=1, −IN A=2, +IN A=3, V+=4, +IN B=5, −IN B=6, OUT B=7, OUT C=8, −IN C=9, +IN C=10, V−=11, +IN D=12, −IN D=13, OUT D=14.

At ±12 V rails, the specified common-mode range is approximately −11.5 V to +10.0 V, and the specified output-swing boundary is approximately −11.2 V to +11.2 V under the stated test conditions. The current ideal network's calculated internal signal levels are much smaller than these boundaries, but real macromodel and load validation is still required.

## 3. Conditional headroom arithmetic

Using the provisional +4 dBu stress case (1.737 Vpk input reference):
- The calculated maximum final-output peak is about 2.56 Vpk Twin and 2.23 Vpk Bassman.
- Maximum calculated output slew demand is about 0.0684 V/µs Twin and 0.0489 V/µs Bassman.
- Relative to 9 V/µs typical slew rate, this is approximately 132× and 184× nominal slew margin.

This is a linear ideal-network estimate only. It does not account for actual LF loaded gain, real op-amp phase response, clipping recovery, source/load impedance, tolerance corners or transient crest factor. +4 dBu is not yet a binding input specification.

The highest MFB centre is 6 kHz. The nominal 16 MHz GBW is approximately 2,667 times this frequency, which is promising but does not replace noise-gain/loop-gain and phase-margin analysis for the actual MFB and Sallen-Key stages.

## 4. Channel and quiescent-current budget

Five OPA1679 quad packages supply 20 channels:
- 20 × 2 mA/channel typical = 40 mA aggregate quiescent-current tally.
- 20 × 2.5 mA/channel = 50 mA at the 25°C maximum.
- 20 × 2.8 mA/channel = 56 mA using the extended-temperature maximum.

Treat these as planning tallies only. Confirm the exact rail-by-rail current convention against the macromodel and measured implementation, then add dynamic output current and all other card loads to the shared PSU budget.

## 5. THT integration

- Preferred package: `OPA1679IDR`, SOIC-14.
- Use five SOIC-14-to-DIP-14 adapter modules with 2.54 mm through-hole pins.
- All surrounding resistors and capacitors remain THT.
- Provide local 100 nF bypass from each supply pin to 0 V at each adapter, plus local bulk decoupling per board.
- Keep feedback components and the MFB summing nodes close to the corresponding adapter; do not route high-impedance filter nodes through long adapter traces.
- Add a small output-isolation resistor where the final output can see cable capacitance; verify its value in the final output/load model.

## 6. Model availability and simulation gate

TI lists:
- OPA167x PSpice model Rev. E, `SBOMAC3E.ZIP` (27 KB).
- OPA167x TINA-TI reference design Rev. D, `SBOMAC4D`.
- OPA167x TINA-TI Spice model Rev. D, `SBOMAC5D.ZIP` (10 KB).

The model files have not yet been downloaded or tested in ngspice. Do not assume PSpice/TINA syntax is directly compatible with ngspice. First inspect the subcircuit name, pin order, model directives and any unsupported behavioral elements; then run a standalone OPA1679 supply/closed-loop test before inserting it into the full Twin/Bassman deck.

## 7. Comparison / decision

OPA1679 is the preferred candidate for the next macromodel evaluation because it combines:
- 16 MHz GBW and 9 V/µs slew;
- 4.5 nV/√Hz input voltage noise;
- rail-to-rail output;
- 2 mA/channel typical quiescent current;
- quad SOIC-14 package and an available TI model.

OPA4134 is a viable secondary candidate but has 8 MHz GBW, 20 V/µs slew, 8 nV/√Hz typical input noise, higher quiescent current and no rail-to-rail output. It is also a quad SOIC-14 device. OPA1679 is the better current fit for the 20-channel budget; OPA4134 remains a fallback if OPA1679 model compatibility or procurement becomes a blocker.

**Decision:** advance OPA1679IDR to macromodel and stability evaluation only. Do not freeze it in the BOM or PCB until the model is validated in ngspice and the complete ±12 V loaded network passes.

## 8. Sources

- TI OPA1679 product page and model/package information: https://www.ti.com/product/OPA1679
- TI OPA167x datasheet Rev. E: https://www.ti.com/lit/ds/symlink/opa1678.pdf
- TI OPA1679IDR orderable part page: https://www.ti.com/product/OPA1679/part-details/OPA1679IDR
- TI OPAx134 comparison family: https://www.ti.com/product/OPA4134


## 9. Provisional five-package channel allocation

The 20 required channels fit exactly into five quad packages if two channels in U3 are assigned to each independent profile. The signal nets remain separate; sharing U3 only shares the physical package and its supply pins.

| Package | Channel A | Channel B | Channel C | Channel D |
|---|---|---|---|---|
| U1 | Twin LF buffer | Twin LF HP2 | Twin post-divider splitter | Twin input inverter |
| U2 | Twin T1 MFB | Twin T2 MFB | Twin T3 MFB | Twin T4 MFB |
| U3 | Twin summer | Twin LP2 | Bassman LF MFB-1 | Bassman LF MFB-2 |
| U4 | Bassman LF output buffer | Bassman input inverter | Bassman B1 MFB | Bassman B2 MFB |
| U5 | Bassman B3 MFB | Bassman B4 MFB | Bassman summer | Bassman LP2 |

This is a logical allocation, not a pin-optimized PCB placement. Confirm OPA1679 pinout and physical channel order before assigning schematic reference designators. Keep Twin and Bassman signal routing separate even where channels share U3. Place independent local 100 nF bypass capacitors at each package supply pin pair and keep the two profiles' high-impedance nodes physically apart.
