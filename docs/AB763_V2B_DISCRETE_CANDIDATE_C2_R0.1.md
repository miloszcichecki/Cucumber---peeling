# AB763 V2B discrete replacement — corrected physical design basis C2 R0.1

**Date:** 2026-12-03  
**Status:** DESIGN BASIS ONLY — no candidate simulation or acceptance yet  
**Replaces:** V2B C1 standalone draft, invalidated because it used the wrong output load and omitted shared cathode node KA.

## 1. Factory V2B boundary — mandatory

The existing paired two-port report is the reference:
[AB763_R0.7_VIBRATO_V2B_TWO_PORT_RESULTS_R0.1.md](AB763_R0.7_VIBRATO_V2B_TWO_PORT_RESULTS_R0.1.md)

- Input port: GV2.
- Output port: PV2.
- Zin fixture: upstream tone-stack feed disconnected; V2B, the 1 MΩ grid leak, shared cathode node KA and downstream dry/reverb loading remain.
- Zout fixture: V2B biased with the upstream source terminated; downstream C_VIB_DRY coupling is disconnected.
- Loaded H(f): complete connected Vibrato path remains, including V2B and downstream coupling/load.
- Factory output coupling is **C_VIB_DRY = 20 nF from PV2 to VIB_DRY**. It is not a 100 nF coupling capacitor to a 220 kΩ PI input. Do not use the latter.
- Shared cathode node KA remains connected to the Normal V1B reference in the tube baseline. The product may omit the Normal signal path, but must preserve its electrical loading with a real physical network.

## 2. Existing two-port targets

| Frequency | |Zin| | Zin phase | |Zout| | Zout phase | |H=PV2/GV2| | H phase |
|---:|---:|---:|---:|---:|---:|---:|
| 100 Hz | 1.0002 MΩ | −3.83° | 37.270 kΩ | −4.10° | 60.560 | −177.89° |
| 1 kHz | 824.629 kΩ | −32.94° | 36.622 kΩ | −3.54° | 59.810 | +178.37° |
| 10 kHz | 150.026 kΩ | −70.74° | 28.967 kΩ | −18.05° | 58.064 | +168.88° |

The gain target for a gain-redistributed design is approximately **271.9 V/V loaded at 1 kHz**, because C2 reduces the preceding V2A gain to about10.0 V/V while preserving the passive TMB transfer. This target must be measured at PV2 with the actual 20 nF / downstream load connected.

## 3. Shared cathode node KA — physical implementation required

The factory V2B and Normal V1B cathodes share:
- R_NODE_A = 820 Ω from KA to ground;
- C_NODE_A = 25 µF from KA to ground.

The accepted Normal-channel removal analysis shows that the omitted V1B contributes a DC current path and AC plate-to-cathode conductance/capacitances at KA. The earlier M-030 equivalent uses ideal current sinks and behavioural conductance elements; these are acceptable as a reference-analysis fixture only, **not** as the production PCB implementation.

The discrete design must replace the omitted Normal V1B loading with a physical circuit made from real, orderable transistors, resistors and capacitors. Its DC current, incremental output resistance and relevant capacitances must be validated against the accepted M-030 target. No ideal current source, controlled source or dummy device may remain in the production signal path.

The discrete V2B active stage must connect its emitter/source reference to the shared KA network or otherwise reproduce the same external two-port loading without disturbing the physical KA equivalent. Do not bias the stage independently to ground and silently remove the shared-node interaction.

## 4. Physical V2B candidate direction

A hybrid OPA1655 / 2N5088 architecture remains a possible starting point, but values and topology are not frozen:
- U3: TI OPA1655ID input buffer at GV2; physical 1 MΩ input return and C0G capacitance chosen with the real model's input capacitance to match the measured Zin.
- Q2: Central 2N5088 gain cell. Its emitter network must reference the physical shared KA node, including the 820 Ω / 25 µF network.
- U4: TI OPA1655ID gain stage if required to provide the additional loaded gain while retaining ±15 V headroom.
- Output port PV2: physically realized output impedance matched to the measured V2B target.
- C_VIB_DRY: retain the factory 20 nF capacitor from PV2 to VIB_DRY.
- Downstream load: keep the complete dry Vibrato path and a physical reverb/Normal loading implementation connected for H(f) validation.

No 36.6 kΩ series resistor, 100 nF capacitor or 220 kΩ PI load is accepted merely because its nominal value resembles one point in the tube data. Select components only after the actual physical network is simulated at the correct port boundary.

## 5. Required next work

1. Build the physical Normal V1B load equivalent from real transistor/resistor/capacitor parts, using the accepted M-030 DC/rp/cap targets. Validate its loading at KA.
2. Keep the physical 820 Ω / 25 µF shared KA network and integrate the V2B candidate with it.
3. Insert the candidate into the accepted R0.8 full-connected Vibrato fixture, preserving the factory 20 nF C_VIB_DRY and the complete dry/reverb downstream network.
4. Measure only the decision-relevant quantities: DC operating point, loaded H at100 Hz/1 kHz/10 kHz, Zin, Zout, and 100/250 mV guitar-equivalent transient THD/headroom.
5. Reuse the existing tube two-port, M-030 Normal-loading and M-034 dry/reverb evidence. Do not repeat the tube reference sweeps.

## 6. Physical-only acceptance rule

Every signal-path element and every load equivalent that will remain in the product must map to a real PCB component with an orderable part or a clearly specified physical value/type. External signal generators and impedance-injection sources may exist only in separate measurement fixtures. They are not PCB components and cannot be used to replace a required physical load or active device.
