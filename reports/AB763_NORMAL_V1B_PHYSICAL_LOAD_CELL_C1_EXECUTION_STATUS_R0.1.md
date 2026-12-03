# Physical Normal V1B load-equivalent cell C1 — execution status R0.4

**Date:** 2026-12-03  
**Branch:** `main`  
**Current disposition:** PASS — isolated physical V1B load-cell quantitative gate

## Reference target

Accepted M-030 V1B target:
- Collector current PN2 → KA: 1.324642 mA.
- Incremental plate-to-cathode resistance: 58.1939178 kΩ.
- Shared KA network: physical 820 Ω / 25 µF.

## Accepted physical candidate

- Central 2N5088.
- R_BIAS_TOP 249 kΩ; R_BIAS_BOTTOM 100 kΩ; R_BASE_SER 10 kΩ.
- C_BIAS_BYP 10 µF from QB to ground.
- R_E 1.0 kΩ to shared KA.
- Physical 100 µF series capacitor + 59.6 kΩ AC shunt.
- Physical shared KA 820 Ω / 25 µF.

The 59.6 kΩ shunt compensates for the finite output conductance of the physical transistor so that the complete differential PN2-to-KA port matches the 58.194 kΩ reference.

## Final evidence

Run [47148999131](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47148999131), commit `b8a4df91570bf68c5a05b3529bc42590684064db`, completed successfully. The artifact was downloaded and inspected. The workflow's numerical acceptance script also passed.

| Measurement | Result | Target | Error |
|---|---:|---:|---:|
| Collector current | 1.328539 mA | 1.324642 mA | +0.294% |
| |Z| at 100 Hz | 58.1379 kΩ | 58.1939 kΩ | −0.096% |
| |Z| at 1 kHz | 58.1331 kΩ | 58.1939 kΩ | −0.105% |
| |Z| at 10 kHz | 57.9449 kΩ | 58.1939 kΩ | −0.428% |

Phase: +0.000097° / −0.007845° / −0.079153° at 100 Hz / 1 kHz / 10 kHz.  
VCE = 11.492167 V; V(KA) = 2.177269 V; V(PN2) = 15.000 V.

## Enforced acceptance criteria

- Collector current within ±1.0%.
- Differential impedance magnitude within ±0.5% at 100 Hz, 1 kHz and 10 kHz.
- Absolute phase within 0.1° at those points.
- VCE at least 2.0 V.

All criteria passed. **V1B isolated physical load-cell gate is CLOSED / PASS.**

## Scope limitation

The 100 kH plate feed, I_KA_BIAS, 1 Ω collector sense resistor and differential I_TEST are measurement-fixture instruments only. They are not production components. This result validates the physical V1B cell at its declared port and operating point; it does not yet validate the complete connected Normal-load / Vibrato circuit.

## Next work

Proceed to the analogous physical Normal V1A load cell using M-030 targets:
- 1.384643 mA collector current PN1 → KN1.
- 56.958 kΩ incremental plate-to-cathode resistance.
- Preserve the original KN1 1.5 kΩ / 25 µF cathode network and 47 nF / 220 kΩ MIX branch.

Reuse the accepted M-030 reference data. After V1A passes, integrate V1A and V1B physical loading and validate the connected MIX boundary. Do not repeat closed tube-reference measurements.


## High-voltage compatibility restriction — added 2026-12-03

The isolated C1 PASS is limited to the 15 V fixture used by its test deck. It does **not** qualify direct connection to the original factory plate nodes. The accepted M-034 reference has PN1 = 270.549640 V, PN2 = 276.549742 V and D = 409.013943 V. Central 2N5088 has a maximum VCEO of 30 V. Directly connecting this device to PN1/PN2 would violate its rating. Keep the low-voltage characterization result, but treat the physical cell as **NOT PRODUCTION-READY / NOT APPROVED FOR DIRECT FACTORY-NODE CONNECTION** until a high-voltage cascode/load-stack is designed and validated for voltage, power, SOA, thermal and impedance matching. See `reports/AB763_NORMAL_V1A_V1B_HIGH_VOLTAGE_COMPATIBILITY_AUDIT_R0.1.md`.
