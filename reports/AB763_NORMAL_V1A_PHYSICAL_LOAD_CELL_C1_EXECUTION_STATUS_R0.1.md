# Physical Normal V1A load-equivalent cell C1 — execution status R0.1

**Date:** 2026-12-03  
**Branch:** `main`  
**Current disposition:** PASS — isolated physical V1A load-cell quantitative gate

## Reference target

Accepted M-030 V1A target:
- Collector current PN1 → KN1: 1.38464302 mA.
- Incremental plate-to-cathode resistance: 56.9580357 kΩ.
- Original physical KN1 network: 1.5 kΩ / 25 µF.

## Accepted physical candidate

- Central 2N5088.
- R_BIAS_TOP 252 kΩ; R_BIAS_BOTTOM 100 kΩ; R_BASE_SER 10 kΩ.
- C_BIAS_BYP 10 µF from QB to ground.
- R_E 1.0 kΩ to KN1.
- Physical 100 µF series capacitor + 58.4 kΩ AC shunt.
- Original KN1 1.5 kΩ / 25 µF retained.

## Final evidence

Run [47149451419](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47149451419) completed successfully using the official Central 2N5088 model. The artifact was downloaded and inspected. The workflow's numerical acceptance script passed.

| Measurement | Result | Target | Error |
|---|---:|---:|---:|
| Collector current | 1.383072 mA | 1.384643 mA | −0.114% |
| |Z| at 100 Hz | 56.9691 kΩ | 56.9580 kΩ | +0.019% |
| |Z| at 1 kHz | 56.9644 kΩ | 56.9580 kΩ | +0.011% |
| |Z| at 10 kHz | 56.7874 kΩ | 56.9580 kΩ | −0.300% |

Phase: +0.000092° / −0.007684° / −0.077532° at 100 Hz / 1 kHz / 10 kHz.  
VCE = 11.537052 V; V(KN1) = 2.077769 V; V(PN1) = 15.000 V.

## Enforced acceptance criteria

- Collector current within ±1.0%.
- Differential impedance magnitude within ±0.5% at 100 Hz, 1 kHz and 10 kHz.
- Absolute phase within 0.1° at those points.
- VCE at least 2.0 V.

All criteria passed. **V1A isolated physical load-cell gate is CLOSED / PASS.**

## Scope limitation

The 100 kH plate feed, 1 Ω collector sense resistor and differential I_TEST are measurement-fixture instruments only. They are not production components. This result validates the isolated V1A cell at its declared port and operating point; it does not yet validate the complete connected Normal-load / Vibrato circuit.

## Next work

Integrate the accepted V1A and V1B physical load cells with the original 47 nF / 220 kΩ Normal MIX branch and retained Vibrato shared-node network. Preserve the physical KA 820 Ω / 25 µF network and obtain the shared KA current from the real V2B stage in the eventual production circuit. Use only fixture sources for separate measurements. Reuse accepted M-030/M-034 reference data; do not repeat closed tube-reference measurements.


## High-voltage compatibility restriction — added 2026-12-03

The isolated C1 PASS is limited to the 15 V fixture used by its test deck. It does **not** qualify direct connection to the original factory plate nodes. The accepted M-034 reference has PN1 = 270.549640 V, PN2 = 276.549742 V and D = 409.013943 V. Central 2N5088 has a maximum VCEO of 30 V. Directly connecting this device to PN1/PN2 would violate its rating. Keep the low-voltage characterization result, but treat the physical cell as **NOT PRODUCTION-READY / NOT APPROVED FOR DIRECT FACTORY-NODE CONNECTION** until a high-voltage cascode/load-stack is designed and validated for voltage, power, SOA, thermal and impedance matching. See `reports/AB763_NORMAL_V1A_V1B_HIGH_VOLTAGE_COMPATIBILITY_AUDIT_R0.1.md`.
