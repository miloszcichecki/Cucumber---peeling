# CAB-FENDER loaded-cascade gain allocation review R0.2

**Date:** 2026-12-06  
**Branch:** feature/cab-mic-rack-2u  
**Profiles in scope:** CAB-F1 Twin Reverb 2×12 C12N; CAB-F2 Tweed Bassman 5F6-A 4×10 P10R.

## 1. Decision from the previous gate

The R0.1 review correctly identified that the existing equal-R/C Sallen-Key HP2 + LP4 candidate chain has approximately +15 dB passband gain before low-mid and presence shaping. This gain is a property of the chosen Sallen-Key Q-setting, not a required part of the target cabinet transfer.

The +12 dB presence fit is also a boundary hit, not a confirmed cabinet fact. The current provisional target data itself shows approximately +10 dB at 2 kHz for C12N and approximately +10 dB at 2.5 kHz for P10R relative to 1 kHz. The target fit and the circuit gain must therefore be treated separately; do not stack the fit-boundary value on top of the measured/read-off target peak as an independent extra boost.

## 2. Target distinction retained

| Parameter | CAB-F1 Twin / C12N | CAB-F2 Bassman / P10R |
|---|---:|---:|
| HP2 fitted f0 | 112.97 Hz | 119.60 Hz |
| HP2 fitted Q | 1.301 | 1.363 |
| HP1 fitted corner | 70 Hz (fit boundary) | 70 Hz (fit boundary) |
| Low-mid contour | −0.98 dB @ 350 Hz, Q 1.258 | −3.87 dB @ 350 Hz, Q 0.250 boundary |
| Presence fit | +12 dB @ 2.591 kHz, boundary | +12 dB @ 3.212 kHz, boundary |
| LP4 corner | 8.282 kHz | 7.245 kHz |

The Bassman low-mid result is very broad and shelf-like; it must not be forced into a narrow parametric notch. The two profiles retain separate upper-mid centre frequencies and separate high-frequency corners. The ~400 Hz IEC-baffle notch remains excluded.

## 3. Gain arithmetic and implications

The rounded Sallen-Key candidate chain measured +14.935 dB (Twin) and +15.067 dB (Bassman) at 1 kHz in the existing ideal-op-amp ngspice deck.

At the provisional +4 dBu stress input:
- input = 1.228 Vrms = 1.737 Vpk;
- measured chain gain implies 9.70 Vpk (Twin) and 9.85 Vpk (Bassman) at the chain output at 1 kHz, before adding any further contour stage.

This is not acceptable as an internal signal level on a +12 V single-supply implementation and leaves little/no guaranteed swing margin even on ±12 V rails, depending on the exact op amp and load. A final attenuator after the chain does not fix clipping in the earlier stages.

The output target is normalized to 1 kHz, so the filter itself should not contribute +15 dB of passband gain. The filter topology must be redesigned so its 1 kHz transfer is near unity (0 dB) while meeting the required poles/Q values. Any deliberate make-up gain must be allocated only after the maximum internal node and final output swing have been checked.

## 4. Topology decision for the next synthesis pass

Do not release the current equal-R/C Sallen-Key values as the production cascade.

Evaluate the following topology per independent branch:
1. Use unity-passband multiple-feedback (MFB) sections, or a passive RC pole/zero network followed by a buffer, for the high-pass/low-pass functions where the required Q and loading can be achieved without large non-inverting gain.
2. Implement the broad Bassman low-mid attenuation as a low-order shelf-like contour; implement the Twin low-mid contour independently with its shallower target.
3. Treat each presence contour as a single peaking transfer fitted to the actual normalized target, with the +12 dB boundary result held as an uncertainty bound rather than a locked gain.
4. Allocate output gain only after the complete normalized transfer has been achieved; document peak voltage at every op-amp output for both supply modes.
5. Include source resistance, 100 kΩ nominal load plus lower-load sensitivity, and the other branch active/inactive in the same testbench.

This is a topology direction, not yet a component-level schematic. Exact MFB values must be calculated from a selected canonical topology and rechecked with loaded nodal analysis; do not use generic cookbook values without verifying the actual transfer.

## 5. Acceptance tests required before a column can be called complete

For each profile separately:
- 10 Hz–40 kHz loaded AC magnitude and phase against its declared target;
- target fit error and uncertainty shown separately from circuit realization error;
- nominal and all 1% R / 5% C tolerance corners;
- input and output impedance;
- maximum sine and transient peak at every active-stage node;
- op-amp common-mode, output swing, slew, GBW, noise, THD and stability using an exact manufacturer's model and datasheet limits;
- +12 V single-supply / VREF=+6 V and ±12 V / 0 V modes, if both remain required;
- cross-branch isolation and supply/ground coupling;
- final schematic, THT-first BOM, PCB DRC and manufacturing checks.

## 6. Release status

- **PASS:** previous section-only ideal Sallen-Key AC regression remains valid for the isolated candidate deck.
- **PASS:** gain arithmetic and the +4 dBu stress conversion.
- **DESIGN REJECTED FOR RELEASE:** direct use of the current +15 dB Sallen-Key chain as the complete normalized-response implementation.
- **OPEN:** final input/output level contract; loaded target provenance; exact MFB/passive topology and component values; exact op amp; complete SPICE, tolerance, phase, stability and headroom tests.
- **NOT RELEASED:** no finished column, final BOM, schematic or fabrication files.

No microphone response, microphone position, axis, room or Marshall cabinet is included in this work.
