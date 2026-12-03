# Physical Normal V1A load-equivalent cell C1 — design basis R0.2

**Date:** 2026-12-03  
**Branch:** `main`  
**Status:** PASS — isolated physical load-cell quantitative gate; connected integration remains OPEN.

## Reference target

Accepted M-030 Normal V1A reference:
- DC collector current PN1 → KN1: 1.38464302 mA.
- Incremental plate-to-cathode resistance: 56.9580357 kΩ.
- Original physical KN1 cathode network: 1.5 kΩ / 25 µF.
- Original Normal output coupling and MIX branch remain 47 nF / 220 kΩ in the eventual connected integration.

## Accepted physical candidate

- Q_LOAD: Central Semiconductor 2N5088, official vendor model used for validation.
- R_BIAS_TOP: 252 kΩ from +15 V to base-bias node QB.
- R_BIAS_BOTTOM: 100 kΩ from QB to ground.
- R_BASE_SER: 10 kΩ from QB to transistor base.
- C_BIAS_BYP: 10 µF from QB to ground.
- R_E: 1.0 kΩ from emitter to KN1.
- C_RP_AC: 100 µF physical capacitor in series with R_RP.
- R_RP: 58.4 kΩ from the coupling-capacitor node to KN1.
- Original physical KN1 network: 1.5 kΩ / 25 µF.

## Measurement fixture only

- L_PLATE_FEED = 100 kH supplies DC to PN1 and presents high AC impedance, placing the 2N5088 in forward-active operation for this isolated test.
- R_C_SENSE = 1 Ω measures collector current from its voltage drop.
- I_TEST injects 1 A AC directly between KN1 and PN1.
- These fixture elements are not production PCB components.

## Validated result

Run [47149451419](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47149451419), using the official Central 2N5088 model. Quantitative workflow acceptance passed.

| Measurement | Result | Reference | Error |
|---|---:|---:|---:|
| Collector current PN1 → KN1 | 1.383072 mA | 1.384643 mA | −0.114% |
| |Z| at 100 Hz | 56.9691 kΩ | 56.9580 kΩ | +0.019% |
| |Z| at 1 kHz | 56.9644 kΩ | 56.9580 kΩ | +0.011% |
| |Z| at 10 kHz | 56.7874 kΩ | 56.9580 kΩ | −0.300% |

Phase: +0.000092° at 100 Hz, −0.007684° at 1 kHz, −0.077532° at 10 kHz.  
Operating point: V(KN1) = 2.077769 V; V(PN1) = 15.000 V; V(Q_E) = 3.462948 V; VCE = 11.537052 V.

## Quantitative acceptance limits

The workflow enforces:
- Collector current error <= 1.0%.
- |Z| error <= 0.5% at 100 Hz, 1 kHz and 10 kHz.
- Absolute phase <= 0.1° at those points.
- VCE >= 2.0 V.

All four gates passed. This is a **PASS for the isolated physical V1A load cell only**, not for the complete connected Normal-load / Vibrato integration.

## Next step

Integrate the accepted physical V1A and V1B load cells with:
- The original 47 nF Normal output coupling capacitor and 220 kΩ MIX branch.
- The retained Vibrato shared-node network and physical KA 820 Ω / 25 µF.
- The correct physical DC loading from the V2B stage at KA.

Reuse the accepted M-030/M-034 reference data. Do not repeat the tube-reference measurement campaign. The integration fixture must keep all ideal current sources and injection instruments separate from the production netlist.


## High-voltage compatibility restriction — added 2026-12-03

The isolated C1 PASS is limited to the 15 V fixture used by its test deck. It does **not** qualify direct connection to the original factory plate nodes. The accepted M-034 reference has PN1 = 270.549640 V, PN2 = 276.549742 V and D = 409.013943 V. Central 2N5088 has a maximum VCEO of 30 V. Directly connecting this device to PN1/PN2 would violate its rating. Keep the low-voltage characterization result, but treat the physical cell as **NOT PRODUCTION-READY / NOT APPROVED FOR DIRECT FACTORY-NODE CONNECTION** until a high-voltage cascode/load-stack is designed and validated for voltage, power, SOA, thermal and impedance matching. See `reports/AB763_NORMAL_V1A_V1B_HIGH_VOLTAGE_COMPATIBILITY_AUDIT_R0.1.md`.
