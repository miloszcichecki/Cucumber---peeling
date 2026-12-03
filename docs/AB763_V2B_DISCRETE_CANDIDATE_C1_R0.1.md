# AB763 V2B discrete candidate C1 — SUPERSEDED / INVALID TEST BASIS

**Date:** 2026-12-03  
**Status:** INVALIDATED. Do not use this draft or its standalone test results for design acceptance.

The initial V2B C1 proposal and workflow [47141533182](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47141533182), artifact [15744812082](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47141533182/artifacts/15744812082), were created with an incorrect output interface and omitted the shared cathode boundary.

Specific errors:
- Used a 100 nF coupling capacitor and 220 kΩ phase-inverter load. The actual factory V2B output is PV2 through **20 nF C_VIB_DRY** into the connected Vibrato dry/reverb network.
- Did not retain the 820 Ω / 25 µF shared cathode node KA.
- Did not include the physical equivalent of the omitted Normal V1B loading at KA.
- Did not retain the full connected downstream dry/reverb load for the loaded H(f) test.

The workflow completed successfully as a simulator execution, but its circuit was not the factory V2B boundary. **No C1 gain, distortion, impedance or headroom result is accepted.** The 36.6 kΩ series resistor was selected by assumption and does not establish a validated output impedance match.

Use instead:
- [V2B two-port reference results](AB763_R0.7_VIBRATO_V2B_TWO_PORT_RESULTS_R0.1.md)
- [Corrected V2B candidate C2 design basis](AB763_V2B_DISCRETE_CANDIDATE_C2_R0.1.md)
- [V2B C1 fixture invalidation report](../reports/AB763_V2B_DISCRETE_C1_FIXTURE_INVALIDATION_R0.1.md)

The next candidate must connect to the actual 20 nF C_VIB_DRY / VIB_DRY boundary, preserve the shared KA network, and use a physical Normal-load equivalent. Ideal current sinks or behavioural helper sources are not permitted in the production PCB path.
