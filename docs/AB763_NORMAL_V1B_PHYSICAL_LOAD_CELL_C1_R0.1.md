# Physical Normal V1B load-equivalent cell C1 — design basis R0.1

**Date:** 2026-12-03  
**Status:** FIRST PHYSICAL CELL TEST IN PROGRESS; no acceptance yet  
**Reference target:** M-030 V1B equivalent, 1.324642 mA DC and 58.194 kΩ incremental plate/cathode resistance.

## Physical candidate parts

- Q_LOAD: Central 2N5088 NPN, official Central SPICE model.
- R_BIAS_TOP: 270 kΩ from +15 V to base-bias node.
- R_BIAS_BOTTOM: 100 kΩ from base-bias node to ground.
- R_BASE_SER: 10 kΩ from divider node to transistor base.
- R_E: 988 Ω from emitter to shared KA.
- R_RP: 62 kΩ from plate-equivalent node PN2 to KA.
- Shared cathode network: R_KA=820 Ω and C_KA=25 µF, retained as physical parts.

The 2N5088 current sink supplies the DC component; the physical 62 kΩ shunt establishes the approximate incremental plate/cathode resistance. The transistor's intrinsic output resistance and capacitances are included by the official model. No ideal current source, controlled source or dummy device is in the candidate load cell.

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
