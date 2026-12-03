# AB763 V2A discrete replacement — Candidate C1 design basis R0.1

**Date:** 2026-12-03  
**Status:** CANDIDATE ONLY — no production PASS, no BOM freeze  
**Reference baseline:** R0.8 corrected factory reference and M-036 R0.3

## 1. Target block boundary

The candidate replaces the first Vibrato-channel 7025/12AX7 triode and drives the original passive Fender TMB/Volume network through the factory 47 nF coupling capacitor.

The candidate starts at the V2A grid boundary. The upstream input-jack network remains a separate physical block and must retain the corrected factory Input 1 HIGH / Input 2 LOW switching topology in the full product. This boundary choice avoids conflating the V2A gain cell with the user's final input-label mapping.

Accepted tube-reference targets:
- Loaded V2A gain at 1 kHz: 45.582 V/V (33.176 dB), with the original TMB/Volume load connected.
- Unloaded V2A output impedance at 1 kHz: 26.450 kΩ magnitude, phase −4.297°.
- V2A input impedance at 1 kHz: 1.970 MΩ magnitude, phase −87.288°, equivalent capacitance indicator ≈80.7 pF.
- At 100 mV peak input: 4.5527 Vpk plate fundamental, THD 0.4251%.
- At 250 mV peak input: 11.3611 Vpk plate fundamental, THD 1.0683%.
- At 1 V peak input: 43.994 Vpk plate fundamental, THD 4.6889%, gain compression 0.3007 dB. The tube model remains at negative Vgk in this range.

The tube-reference values are simulation-derived, not measurements of a physical Fender amplifier. The 12AX7-as-7025 Koren model remains a qualified proxy only within its documented negative-grid envelope.

## 2. Candidate physical active devices

| Reference | Physical part candidate | Package / role | Model source |
|---|---|---|---|
| U1 | TI OPA1655ID | SOIC-8, unity input buffer | Official TI PSpice macromodel package SBOMC44 |
| Q1 | Central Semiconductor 2N5088 APP (same 2N5088 silicon, ammo packaging) | TO-92, low-noise NPN common-emitter gain cell | Official Central 2N5088.LIB model |

Central's current product listing identifies 2N5088 as active, low-noise, through-hole TO-92 and exposes an official SPICE model. The manufacturer datasheet specifies VCEO 30 V, hFE 300–900 at IC=0.1 mA, fT minimum 50 MHz, and noise figure maximum 3 dB under its stated 100 µA / 10 kΩ test condition. The 2N5088 APP packaging option is listed active/in stock at the time of this screen. These are manufacturer data, not a guarantee of any one specimen's exact gain or noise.

The official model files are downloaded at CI runtime and are not copied into this repository. Their hashes and raw simulator logs must be retained as artifacts. No Cordell/Philips BC550C proxy or generic 2N5457 model is used in this candidate.

## 3. Candidate topology and first-pass values

- U1: OPA1655 unity follower, physically fitted, powered from the actual ±15 V rails.
- C_EQ: 78.7 pF C0G from the V2A grid boundary to signal ground. This is a real PCB capacitor intended to reproduce the tube model's approximately 80.7 pF input capacitance at 1 kHz after including U1's input capacitance. It is not a test-only dummy load; if the candidate is accepted, it remains on the PCB and BOM.
- R_U1_SER: 100 Ω physical series resistor at U1 output.
- C_Q1_IN: 10 µF physical coupling capacitor from U1 output to Q1 base; positive terminal toward the biased base.
- Q1: Central 2N5088 NPN, actual manufacturer model.
- R_C: 30 kΩ collector load to +15 V.
- R_E1: 410 Ω unbypassed emitter degeneration.
- R_E2: 1.0 kΩ emitter bias resistor, bypassed by C_E=100 µF.
- R_BIAS_TOP: 680 kΩ from +15 V to Q1 base.
- R_BIAS_BOTTOM: 56 kΩ from Q1 base to 0 V.
- C_OUT: 47 nF film coupling capacitor from Q1 collector to the original TMB input. This preserves the factory V2A-to-TMB coupling value; do not substitute 2.2 µF.
- The original 100 kΩ slope resistor, 250 pF Treble cap, 100 nF Bass cap, 47 nF Mid cap, 250 kΩ-A Bass/Treble pots, 10 kΩ-A Mid pot, 1 MΩ-A Volume pot, 120 pF Bright cap and physical Bright switch are retained.
- The 1 MΩ V2B input/grid-return load remains connected at the Volume wiper as a real component in the downstream interface.

All TMB/Volume controls are three-terminal POT3 physical-component models using the candidate CTS order codes recorded in docs/AB763_TMB_PHYSICAL_POTENTIOMETER_CANDIDATES_R0.1.md. The nominal position is 50% mechanical travel, Bright switch closed, matching the M-036 reference fixture.

## 4. First-order DC / gain estimate — not a simulation result

Using β=350 and VBE=0.65 V only as a hand-calculation point:
- Base-divider Thevenin voltage ≈1.141 V.
- Base-divider Thevenin resistance ≈51.75 kΩ.
- Estimated IC ≈0.315 mA with the 410 Ω + 1 kΩ DC emitter resistance.
- Estimated emitter voltage ≈0.444 V.
- Estimated collector voltage ≈5.55 V with RC=30 kΩ.
- Estimated gm ≈12.2 mS.
- With a nominal 87 kΩ TMB input load, RC||RL≈22.4 kΩ; the first-order loaded gain estimate is approximately 45.5 V/V.
- The first-order unloaded output resistance is expected near RC||ro and must be obtained from the official 2N5088 model; the 26.45 kΩ target is not assumed to be met.

These calculations only select a starting point for the physical candidate deck. They do not replace the manufacturer model or close the DC, AC or large-signal gates.

## 5. Critical headroom question

A 45.5 V/V stage on ±15 V rails cannot reproduce the tube plate's 44 Vpk swing at a 1 V grid input. At the 100 mV target, the expected ≈4.55 Vpk output is plausible around the proposed collector bias. At 250 mV, the ≈11.36 Vpk tube-reference swing is likely to exceed the candidate's available collector swing.

This is an explicit design decision, not something to hide with a larger fake supply or an ideal amplifier. The first candidate test will determine:
1. whether C1 meets the small-signal loaded gain and source-impedance targets;
2. whether it matches the 100 mV distortion target;
3. where it begins to compress/clip relative to the 250 mV reference.

If the ±15 V stage cannot preserve the required headroom, the next decision is whether gain must be redistributed around the passive TMB into the following physical stage. Do not silently add an ideal high-voltage rail or a dummy buffer.

## 6. Test scope and physical-only rule

The C1 test deck must contain only:
- the actual U1 and Q1 physical part models;
- the physical bias, emitter, collector, coupling and compensation components listed above;
- the actual three-terminal TMB/Volume potentiometer models;
- the actual Bright-switch state and TMB loading.

The signal generator and ±15 V bench supplies are external test equipment, not PCB components. No dummy transistor, ideal amplifier, substitute load, fixed-resistor pot approximation or unpopulated measurement-only element may appear in the production signal path. Any output-impedance injection source must be isolated in a separately labelled measurement fixture and must not be present in the production deck.

## 7. Decision status

- U1 OPA1655: physical candidate; official TI model to be revalidated in the new candidate workflow.
- Q1 Central 2N5088: physical low-noise candidate; official Central model to be downloaded, hashed and run.
- C1 resistor/capacitor values: first-pass physical values, not final BOM.
- TMB/Volume: exact passive Fender topology retained with physical pot models.
- C1 DC operating point, loaded AC response, output impedance, distortion, headroom and production corners: OPEN.
- No production BOM, netlist, schematic, PCB or fabrication release is implied.
