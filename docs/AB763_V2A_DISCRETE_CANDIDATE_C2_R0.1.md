# AB763 V2A discrete replacement — Candidate C2 design basis R0.1

**Date:** 2026-12-03  
**Status:** EXPERIMENTAL GAIN-REDISTRIBUTION CANDIDATE — not a direct tube-stage replacement and not production-approved  
**Predecessor:** C1 direct-gain candidate was rejected because it matched small-signal gain/impedance but produced 4.44% THD at 100 mVpk and severe clipping at 250 mVpk.

## 1. Design decision being tested

C2 retains the same physical input buffer, 2N5088 device, input-capacitance component, 47 nF factory coupling capacitor and original physical TMB/Volume network as C1. It increases unbypassed emitter degeneration to reduce the first-stage gain and transistor nonlinearity while preserving the approximate output impedance.

This is deliberately not a one-to-one V2A gain replacement. The tube reference's 45.582 V/V loaded gain is not achievable with adequate headroom from a single ±15 V gain stage over the complete reference input range. C2 tests a lower-gain first stage so the missing gain can be recovered in the following physical stage after the passive tone stack.

## 2. Physical components and first-pass values

- U1: TI OPA1655ID, official TI macromodel.
- Q1: Central Semiconductor 2N5088, TO-92, official Central model.
- R_C: 27 kΩ.
- R_E1: 2.0 kΩ unbypassed.
- R_E2: 1.0 kΩ DC bias resistor, bypassed by C_E=100 µF.
- R_BIAS_TOP: 560 kΩ from +15 V to base.
- R_BIAS_BOTTOM: 56 kΩ from base to ground.
- U1 output series resistor: 100 Ω.
- U1-to-Q1 base coupling capacitor: 10 µF.
- Input-capacitance compensation: 78.7 pF C0G.
- Factory Q1 collector-to-TMB coupling: 47 nF.
- Original passive TMB/Volume topology, CTS three-terminal pot models, 120 pF Bright capacitor and closed Bright switch retained.
- 1 MΩ V2B input load retained at Volume wiper, with a physical 105 pF C0G input-capacitance component to reproduce the original V2B Zin at 1 kHz (824.6 kΩ, −32.94°).
- External ±15 V supplies and grid stimulus are test equipment; all signal-path devices and passives are physical candidate parts.

## 3. First-order estimate

With the Central model's C1 operating-point β/VBE neighbourhood as a hand-calculation reference:
- Bias divider VTH ≈1.364 V, RTH≈50.9 kΩ.
- Expected collector current ≈0.25 mA with 3.0 kΩ total DC emitter resistance.
- Expected collector voltage ≈8.25 V with R_C=27 kΩ.
- With R_E1=2 kΩ unbypassed and the nominal TMB input load, expected loaded gain is approximately 9.8 V/V.
- Expected output impedance remains near 27 kΩ because R_C is unchanged; the official-model Zout measurement is required.
- Expected input impedance remains near the C1 value because U1 and C_EQ are unchanged.

These are design estimates, not simulation results.

## 4. Required decision evidence

The C2 workflow measures only the quantities needed to decide whether this gain-redistribution direction is viable:
1. DC operating point of U1/Q1.
2. Loaded 1 kHz gain and input impedance with the physical TMB/Volume controls.
3. Unloaded output impedance using a separate AC injection fixture (the current source is test equipment and is not in the production circuit).
4. THD and fundamental gain at 100 mVpk and 250 mVpk, the two decision-relevant points from the accepted M-036 tube-reference sweep.

No 500 mV or 1 V C2 sweep is planned unless the 250 mV result shows that the candidate remains comfortably linear and a later system-level decision requires it.

## 5. Acceptance interpretation

C2 is not expected to match the tube V2A local gain. It is viable only if:
- input and output impedance remain sufficiently close to the corrected reference;
- 100 mV and 250 mV distortion/headroom are materially improved over C1;
- the resulting lower signal level can be restored by a realizable following stage after the passive tone stack, without ideal buffers or dummy loads.

If C2 distortion is still too high, do not continue sweeping the same topology. Change the physical gain-cell topology or active-device arrangement.


## 6. Downstream V2B interface load correction

The original V2B two-port result is 824.629 kΩ at −32.94° at 1 kHz, not a purely resistive 1 MΩ. The equivalent input is approximately 1 MΩ in parallel with 105 pF. C2 therefore includes a physical 105 pF C0G capacitor in parallel with the 1 MΩ grid-return resistor at the Volume wiper. This is a real input component in the next-stage interface, not a dummy load.

The corrected C2 workflow must be used for any accepted TMB transfer or following-stage gain calculation. The earlier C2 artifact without this capacitance is retained as a pre-correction diagnostic only.
