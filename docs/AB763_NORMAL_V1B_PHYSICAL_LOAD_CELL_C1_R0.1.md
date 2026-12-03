# Physical Normal V1B load-equivalent cell C1 — design basis R0.2

**Date:** 2026-12-03  
**Branch:** `main`  
**Status:** PASS — isolated physical load-cell acceptance; full connected integration remains OPEN.

## Reference target

Accepted M-030 Normal V1B reference:
- DC collector current PN2 → KA: 1.324642 mA.
- Incremental plate-to-cathode resistance: 58.1939178 kΩ.
- Shared cathode network: physical 820 Ω / 25 µF.
- Retain the original 12AX7 interelectrode-capacitance effects in any full connected comparison. The reference behavioural current source and AC shunt are measurement-only analysis devices, not production components.

## Accepted physical candidate

- Q_LOAD: Central Semiconductor 2N5088, official vendor model used for validation.
- R_BIAS_TOP: 249 kΩ from +15 V to base-bias node QB.
- R_BIAS_BOTTOM: 100 kΩ from QB to ground.
- R_BASE_SER: 10 kΩ from QB to transistor base.
- C_BIAS_BYP: 10 µF from QB to ground; physical capacitor, improves AC stiffness and impedance flatness.
- R_E: 1.0 kΩ from emitter to shared KA.
- C_RP_AC: 100 µF physical capacitor in series with R_RP.
- R_RP: 59.6 kΩ from the coupling-capacitor node to KA.
- Shared KA: physical 820 Ω / 25 µF.

The 59.6 kΩ shunt is intentionally below the reference 58.194 kΩ because the real transistor current sink contributes finite output conductance in parallel. The complete measured port, not the shunt resistor alone, is matched to M-030.

## Measurement fixture only

- I_KA_BIAS represents the omitted V2B DC current sharing KA.
- L_PLATE_FEED = 100 kH supplies DC to PN2 and presents high AC impedance, placing the 2N5088 in forward-active operation for this isolated test.
- R_C_SENSE = 1 Ω measures collector current from its voltage drop.
- I_TEST injects 1 A AC directly between KA and PN2.
- These fixture elements are not production PCB components. The final connected circuit must obtain its bias/current from the real surrounding physical stages.

## Validated result

Run [47148999131](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47148999131), using the official Central 2N5088 model. Quantitative workflow acceptance passed.

| Measurement | Result | Reference | Error |
|---|---:|---:|---:|
| Collector current PN2 → KA | 1.328539 mA | 1.324642 mA | +0.294% |
| |Z| at 100 Hz | 58.1379 kΩ | 58.1939 kΩ | −0.096% |
| |Z| at 1 kHz | 58.1331 kΩ | 58.1939 kΩ | −0.105% |
| |Z| at 10 kHz | 57.9449 kΩ | 58.1939 kΩ | −0.428% |

Phase: +0.000097° at 100 Hz, −0.007845° at 1 kHz, −0.079153° at 10 kHz.  
Operating point: V(KA) = 2.177269 V; V(PN2) = 15.000 V; V(Q_E) = 3.507833 V; VCE = 11.492167 V.

## Quantitative acceptance limits

The workflow now enforces:
- Collector current error <= 1.0%.
- |Z| error <= 0.5% at 100 Hz, 1 kHz and 10 kHz.
- Absolute phase <= 0.1° at those points.
- VCE >= 2.0 V.

All four gates passed on run 47148999131. This is a **PASS for the isolated physical V1B load cell only**, not for the complete connected Normal-load / Vibrato integration.

## Next step

Design the analogous physical Normal V1A load cell from the already accepted M-030 target:
- DC collector current PN1 → KN1: 1.384643 mA.
- Incremental plate-to-cathode resistance: 56.958 kΩ.
- Preserve the original physical KN1 cathode network (1.5 kΩ / 25 µF) and the existing 47 nF / 220 kΩ Normal MIX branch.

Do not repeat M-030 reference measurements. After V1A is independently validated, integrate both physical Normal load cells with the retained Vibrato shared-node network and compare the connected MIX response against the accepted M-030/M-034 reference.


## High-voltage compatibility restriction — added 2026-12-03

The isolated C1 PASS is limited to the 15 V fixture used by its test deck. It does **not** qualify direct connection to the original factory plate nodes. The accepted M-034 reference has PN1 = 270.549640 V, PN2 = 276.549742 V and D = 409.013943 V. Central 2N5088 has a maximum VCEO of 30 V. Directly connecting this device to PN1/PN2 would violate its rating. Keep the low-voltage characterization result, but treat the physical cell as **NOT PRODUCTION-READY / NOT APPROVED FOR DIRECT FACTORY-NODE CONNECTION** until a high-voltage cascode/load-stack is designed and validated for voltage, power, SOA, thermal and impedance matching. See `reports/AB763_NORMAL_V1A_V1B_HIGH_VOLTAGE_COMPATIBILITY_AUDIT_R0.1.md`.
