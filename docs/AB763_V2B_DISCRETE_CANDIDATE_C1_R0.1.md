# AB763 V2B discrete replacement — Candidate C1 design basis R0.1

**Date:** 2026-12-03  
**Status:** FIRST-PASS PHYSICAL CANDIDATE ARCHITECTURE — not simulated, not accepted, no BOM freeze  
**Upstream:** Corrected R0.8 V2A/TMB reference and C2 gain-redistribution candidate  
**Reference:** docs/AB763_R0.7_VIBRATO_V2B_TWO_PORT_RESULTS_R0.1.md

## 1. Required V2B interface

The existing factory V2B two-port measurement is reused; no new tube-reference sweep is required.

| Quantity | Tube V2B target |
|---|---:|
| Loaded H at 100 Hz | 60.560 V/V, −177.89° |
| Loaded H at 1 kHz | 59.810 V/V, +178.37° |
| Loaded H at 10 kHz | 58.064 V/V, +168.88° |
| Zin at 1 kHz | 824.629 kΩ, −32.94° |
| Zout at 1 kHz | 36.622 kΩ, −3.54° |
| Zin at 10 kHz | 150.026 kΩ, −70.74° |
| Zout at 10 kHz | 28.967 kΩ, −18.05° |

The input impedance is approximately a 1 MΩ return in parallel with about 105 pF. The next-stage input must therefore include a real 1 MΩ resistor and a physical C0G capacitance component; a 1 MΩ resistor alone is not the correct load.

The output interface retains the factory 100 nF coupling capacitor and 220 kΩ PI input/grid-return load.

## 2. Gain target after C2

C2 deliberately reduces the first pre-TMB gain to approximately 10.0 V/V while preserving the original passive TMB transfer. With the corrected 1 MΩ // 105 pF V2B input load, the C2 Volume-wiper signal is:
- 3.888 mVpk at 100 mVpk guitar/grid input;
- 9.698 mVpk at 250 mVpk input.

The tube reference V2B grid signals are 17.678 mVpk and 44.115 mVpk at the same levels. Therefore the following physical stage must supply approximately 4.548 times the original V2B gain:

[
A_{V2B,new} \approx 4.548 \times 59.81 \approx 271.9\;V/V
]

This is an intentional gain redistribution across the passive TMB. It is not a direct one-to-one V2B replacement.

## 3. Candidate C1 architecture

A hybrid physical stage is proposed to provide the required gain without asking one transistor to produce the entire 271.9 V/V:
1. U3: TI OPA1655ID unity input buffer. Its input sees the physical 1 MΩ return and a physical C0G capacitor adjusted so the total input capacitance (including U3's input capacitance) is approximately 105 pF.
2. Q2: Central 2N5088 NPN common-emitter gain cell, nominal gain approximately 16.5 V/V.
3. U4: TI OPA1655ID non-inverting gain stage, nominal gain 19 V/V (Rf=18 kΩ, Rg=1 kΩ).
4. R_OUT: physical 36.6 kΩ series resistor to establish the V2B output impedance.
5. C_OUT: factory 100 nF coupling capacitor to the phase-inverter input.
6. R_PI_GRID: physical 220 kΩ PI input/grid-return resistor.

Nominal product gain under the 220 kΩ load is:

[
16.5 \times 19 \times \frac{220}{220+36.6} \approx 270.0\;V/V
]

The target is 271.9 V/V; the first transistor gain or U4 feedback ratio can be trimmed to the exact value after the official-model simulation.

## 4. First-pass Q2 component values

- Q2: Central 2N5088 TO-92, official Central SPICE model.
- R_C: 15 kΩ.
- R_E1: 850 Ω unbypassed.
- R_E2: 1.0 kΩ DC bias resistor, bypassed by C_E=100 µF.
- R_BIAS_TOP: 470 kΩ from +15 V to base.
- R_BIAS_BOTTOM: 56 kΩ from base to ground.
- C_Q2_IN: 10 µF coupling capacitor from U3 output to Q2 base.
- U3 output isolation: 100 Ω physical resistor.
- U4: OPA1655ID, non-inverting gain stage with Rf=18 kΩ and Rg=1 kΩ.
- R_OUT: 36.6 kΩ 1% physical series resistor.
- C_OUT: 100 nF film capacitor.
- R_PI_GRID: 220 kΩ physical resistor.

First-order Q2 bias estimate at β≈600 and VBE≈0.6 V:
- base divider VTH≈1.59 V, RTH≈50 kΩ;
- emitter current approximately 0.5 mA;
- collector voltage approximately 7.3 V;
- loaded Q2 gain around 16–17 V/V.

These values are starting points only. The official Central model and its operating point determine the actual result.

## 5. Headroom rationale

At 100 mVpk input, the C2 Volume-wiper signal is about 3.9 mVpk. Q2 should produce roughly 65 mVpk, and U4 roughly 1.2 Vpk before the output series/load divider. At 250 mVpk, the expected final output is about 2.6 Vpk. At 1 Vpk, the final loaded output is about 10.6 Vpk.

This keeps the transistor gain cell in a small-signal region and leaves the high output swing to the OPA1655 stage, which runs from the physical ±15 V rails. The output stage must be checked for actual swing, distortion and stability with the factory 20 nF C_VIB_DRY coupling and the complete connected downstream dry/reverb network.

## 6. Physical-only acceptance rules

- Use the actual TI OPA1655ID and Central 2N5088 vendor models; download and hash them at CI runtime.
- Use only real resistors, capacitors and the actual CTS pots in the production path.
- Keep the 1 MΩ // approximately 105 pF input network physically fitted; do not use a dummy load to emulate it.
- Keep the 36.6 kΩ output resistor, 100 nF coupling capacitor and 220 kΩ PI load as actual intended components.
- Any test source or impedance-injection current source is external measurement equipment and must remain in a separate labelled fixture, never in the production signal path.
- Preserve the original Normal-channel shared-cathode/loading influence in the full reference comparison; do not accidentally add a Normal signal path to the product.

## 7. Open gates

- Q2 DC operating point across the actual Central model and datasheet corners.
- Loaded gain, input impedance and output impedance at 100 Hz, 1 kHz and 10 kHz.
- 100 mVpk, 250 mVpk and 1 Vpk transient distortion/headroom.
- U4 closed-loop stability and output swing with the real output network.
- Distortion match against the tube V2B target; if too clean, adjust the physical transistor gain cell, not a dummy source.
- No V2B candidate simulation has yet been run. This document is a design basis, not a PASS.


## 8. Critical boundary correction

The V2B two-port report establishes that the V2B plate output is PV2, followed by the factory **20 nF C_VIB_DRY** capacitor and the complete connected Vibrato dry/reverb network. H(f) was measured with that full downstream path connected; Zout was measured with C_VIB_DRY/downstream loading disconnected. There is no 100 nF / 220 kΩ phase-inverter interface at this point. Any candidate or test fixture using that load is invalid for this project.

The V2B stage also shares cathode node KA with the Normal-channel V1B reference. The physical discrete design must preserve the 820 Ω / 25 µF KA network and provide a physical equivalent for the omitted Normal V1B loading. Ideal current sinks or behavioural helper sources from the M-030 reference-equivalent deck are not allowed in the production PCB path; they must be replaced by real transistor/resistor/capacitor circuitry.

The earlier V2B C1 standalone deck was created before this boundary review and must not be used for design acceptance. Its 100 nF / 220 kΩ load and independent emitter-to-ground bias topology do not reproduce the factory V2B interface/shared KA node.
