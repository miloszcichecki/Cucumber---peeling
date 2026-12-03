# AB763 V2B discrete C1 fixture invalidation — R0.1

**Date:** 2026-12-03  
**Workflow execution:** [47141533182](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47141533182) — simulator execution SUCCESS  
**Artifact:** [15744812082](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47141533182/artifacts/15744812082)  
**Disposition:** INVALID TEST FIXTURE — no design result accepted

## Why the run is invalid

The standalone V2B C1 deck did not reproduce the factory V2B boundary:
1. It used a 100 nF coupling capacitor and 220 kΩ PI load. The actual R0.8 factory V2B plate PV2 drives the **20 nF C_VIB_DRY** capacitor and the connected Vibrato dry/reverb network.
2. It omitted the shared cathode node KA and the factory 820 Ω / 25 µF shared cathode network.
3. It did not include a physical equivalent for the omitted Normal V1B loading at KA.
4. It did not retain the full downstream dry/reverb load for the loaded H(f) condition.

The reference two-port protocol explicitly states:
- Zin retains V2B, the 1 MΩ grid leak, shared cathode node KA and downstream dry/reverb loading.
- Zout terminates the upstream source and disconnects downstream C_VIB_DRY loading.
- H(f) retains the complete connected Vibrato path and downstream coupling/load.

The standalone deck therefore tested a different amplifier. Its measured gain, THD, headroom and Zin/Zout cannot be compared to the accepted tube reference. The 36.6 kΩ output resistor result was imposed by the test design and does not validate the correct factory port.

## What remains valid

- The workflow demonstrates that the official TI OPA1655 and Central 2N5088 models can be downloaded and executed in ngspice.
- Their model hashes were recorded in the artifact.
- No candidate circuit value or performance claim is accepted from this run.

## Correct next step

Use the corrected design basis [AB763_V2B_DISCRETE_CANDIDATE_C2_R0.1.md](../docs/AB763_V2B_DISCRETE_CANDIDATE_C2_R0.1.md). First implement a physical Normal V1B load equivalent from real transistors/resistors/capacitors, then integrate the V2B candidate into the accepted full-connected R0.8 Vibrato fixture with the 820 Ω / 25 µF KA network, factory 20 nF C_VIB_DRY and complete downstream dry/reverb load.

Ideal current sinks or behavioural helper sources may remain in reference-analysis fixtures, but they are not allowed in the production PCB path.
