# Physical Normal V1B load-equivalent cell C1 — design basis R0.1

**Date:** 2026-12-03  
**Status:** CORRECTED PHYSICAL DECK COMMITTED; corrected official-model execution pending; no acceptance yet  
**Reference target:** M-030 V1B equivalent, 1.324642 mA DC and 58.194 kΩ incremental plate/cathode resistance.

## Physical candidate parts

- Q_LOAD: Central 2N5088 NPN, official Central SPICE model.
- R_BIAS_TOP: 247 kΩ from +15 V to base-bias node.
- R_BIAS_BOTTOM: 100 kΩ from base-bias node to ground.
- R_BASE_SER: 10 kΩ from divider node to transistor base.
- R_E: 1.0 kΩ from emitter to shared KA.
- C_RP_AC: 100 µF physical coupling capacitor in series with R_RP=62 kΩ from PN2 to KA; this reproduces the M-030 AC-only shunt without adding DC current.
- Shared cathode network: R_KA=820 Ω and C_KA=25 µF, retained as physical parts.

The 2N5088 current sink supplies the DC component; the physical 100 µF + 62 kΩ series branch establishes the AC incremental plate/cathode resistance without disturbing the DC operating point. The transistor's intrinsic output resistance and capacitances are included by the official model. No ideal current source, controlled source or dummy device is in the candidate load cell.

## Measurement fixture only

- I_KA_BIAS is an external DC test source representing the omitted V2B current that also flows through the shared KA network.
- I_PLATE_BIAS and the 10 MΩ plate feed set the load cell's DC operating point.
- I_TEST injects 1 A AC for the output-impedance measurement.
- These are external test instruments and are not PCB components. The final physical circuit must obtain the shared KA current from its real V2B stage and physical Normal-load branch.

## Decision targets

- Total current from PN2 to KA: 1.324642 mA.
- Shared KA operating voltage in the combined reference condition: approximately 2.17 V.
- Incremental PN2-to-KA impedance: 58.194 kΩ at 1 kHz, with the original M-030 frequency-dependent load as the reference.

The first diagnostic run (47142752646) exposed a fixture error: AC-zero ideal voltage clamps shorted the output port, and ngspice did not provide i(R) vectors for the chosen resistor-current print syntax. That run produced no valid impedance result.

The corrected deck uses the physical 820 Ω / 25 µF KA network, high-impedance plate bias, DC test currents isolated from AC, and voltage-derived resistor currents. The corrected workflow run is pending; do not mark this cell PASS until its artifact is inspected.

## Next decision

If the corrected official-model run reaches the target DC current and approximately 58.194 kΩ output resistance without unacceptable frequency-dependent deviation, retain this cell as the V1B Normal-load candidate. Then build the analogous V1A cell and integrate both with the physical 47 nF / 220 kΩ MIX branch and the retained Vibrato shared-node network.


**Correction after first valid artifact:** the M-030 reference shunt is AC-only (the reference deck used a 1 F blocking capacitor). The first physical-cell artifact used a DC-connected 62 kΩ resistor, which drew 196 µA DC and forced PN2 near the +15 V rail. That topology is not accepted. The revised cell puts a real 100 µF capacitor in series with the 62 kΩ shunt so it carries no DC current and is effectively a 62 kΩ load over the audio band. The revised official-model run is required before accepting the cell.


## 8. Execution correction and current gate

See [execution status report](../reports/AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_EXECUTION_STATUS_R0.1.md).

- The two successful historical runs (47143207993 / 47143217080) used the earlier DC-connected 62 kΩ shunt. The artifact's 0.1959 mA DC shunt current proves it is not evidence for the corrected AC-only cell.
- The current production-cell candidate has a physical 100 µF capacitor in series with the 62 kΩ shunt; the literal escaped newline in the deck was corrected to a real line break.
- Workflow checks are now strict; no `continue-on-error`.
- Corrected deck/workflow commits: `e62bac93788f23872ecad57b157866bb5f25f277` / `a1a573d8ed297375f27b066e522cd83ffc15594d`.
- Corrected official-model run still required. Do not claim PASS or proceed to another V1B topology candidate until its artifact is inspected.
