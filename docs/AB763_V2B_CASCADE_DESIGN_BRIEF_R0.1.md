# AB763 V2B semiconductor replacement — cascaded gain-cell design brief R0.1

**Date:** 2026-12-03  
**Status:** DESIGN BRIEF / TEST TARGETS; NO CANDIDATE PASS CLAIMED  
**Depends on:** `AB763_SEMICONDUCTOR_POWER_ARCHITECTURE_DECISION_R0.1.md`, accepted V2A C2 results and the factory V2B two-port report.

## 1. Why this is the next block

The accepted V2A C2 candidate is intentionally a lower-gain pre-TMB stage. It keeps the original physical passive Fender tone stack and its real three-terminal controls, improves large-signal linearity relative to V2A C1, and preserves the local TMB transfer with the corrected V2B input load.

C2 results at the stated local boundary:
- loaded gain about 10.007 V/V at 1 kHz;
- THD 0.2237% at 100 mVpk and 0.6166% at 250 mVpk;
- passive TMB/Volume transfer agrees with the tube reference to about 0.2%;
- the original V2B gain therefore has to be increased by approximately 4.548× in the following physical block.

The resulting loaded V2B replacement target is approximately **271.9 V/V at 1 kHz**, not 59.81 V/V. This is a gain-redistribution target for the connected C2 architecture, not a revised tube-reference measurement.

## 2. Factory port targets to preserve

Use the accepted factory V2B two-port report; do not repeat the tube sweep.

| Parameter | 100 Hz | 1 kHz | 10 kHz |
|---|---:|---:|---:|
| [0mLoaded gain magnitude | 60.560 V/V | 59.810 V/V | 58.064 V/V |
| Input impedance magnitude | 1.0002 MΩ | 824.629 kΩ | 150.026 kΩ |
| Input impedance phase | −3.83° | −32.94° | −70.74° |
| Output impedance magnitude | 37.270 kΩ | 36.622 kΩ | 28.967 kΩ |
| Output impedance phase | −4.10° | −3.54° | −18.05° |

The cascaded C2-compatible target additionally requires about 271.9 V/V loaded gain at 1 kHz. Preserve the measured phase polarity: the reference V2B transfer is approximately 180° inverted at 1 kHz.

The actual output boundary is PV2 → factory **20 nF C_VIB_DRY** → connected Vibrato dry/reverb network. It is not a generic 100 nF / 220 kΩ phase-inverter load. Shared cathode node KA and the physical equivalent for omitted Normal V1B loading must remain connected in the full product model.

## 3. Candidate topology to investigate

Investigate a **three-stage common-emitter BJT cascade** as the first fully discrete candidate:

- THT NPN devices from a documented low-noise, high-gain family (first candidate: Central 2N5088; compare BC550C only if its official model and physical order code are available).
- One common symmetric supply pair for all three stages; do not assign each stage its own rail.
- Physical RC bias networks and emitter degeneration in every stage.
- Physical interstage coupling capacitors and base-return resistors.
- First-stage input network must reproduce the complex 824.6 kΩ / 105 pF boundary at 1 kHz without a dummy load.
- The final collector network must be designed to reproduce the measured output impedance, including the actual C_VIB_DRY and connected downstream load.
- No ideal gain blocks, behavioural amplifiers, controlled sources, or hidden active loads in the production signal path.

Three inverting common-emitter stages give the required overall inversion. The gain of each cell must be selected from the **loaded cascade**, not by multiplying unloaded textbook gains. The initial equal-stage estimate is ∛271.9 ≈ 6.48 V/V per stage; this is only a starting estimate because interstage loading, device capacitances, Miller effect and output loading change the actual result.

A JFET input follower may be evaluated only if the three-BJT input impedance cannot meet the measured port target with a practical bias network. It is not assumed mandatory. Any buffer must be a real THT device and must be included in the measured total gain and phase.

## 4. Common-rail comparison

Reuse ±15 V as the baseline; test the candidate cascade at ±16 V and ±17 V with its bias re-optimized to a comparable quiescent operating point. Treat ±18 V only as a boundary/stress case for OPA1655/OPA1656-containing paths because 36 V total is their maximum supply rating and leaves no tolerance margin.

For each candidate rail, record:
- per-transistor DC base/emitter/collector voltages, collector current, VCE and dissipation;
- loaded gain/phase at 100 Hz, 1 kHz and 10 kHz;
- Zin and Zout at the same frequencies;
- transient response at the corrected 100 mVpk and 250 mVpk input levels;
- THD/H2–H10, compression, positive/negative swing, DC shift and recovery;
- device SOA and temperature/tolerance corners;
- interaction with the physical C_VIB_DRY and downstream dry/reverb network.

Do not compare supply candidates with a fixed bias network if that causes materially different quiescent currents. Re-bias each candidate to the same design intent, document every changed physical resistor value, and compare the resulting headroom and fidelity.

## 5. THT / assembly constraints

- All discrete semiconductors and passives should be THT where practical.
- Any SMD-only IC must be pre-mounted on a THT adapter; no direct SMD soldering is expected from the user.
- Use actual orderable device variants and official vendor models where available.
- Include realistic β, VBE, JFET IDSS/VGS(off), resistor and capacitor tolerances in corner tests.
- No final BOM or PCB footprint is frozen by this brief.

## 6. Decision gates

A candidate may proceed only if:
1. the full loaded gain/phase response is close to the corrected target;
2. Zin and Zout match the factory port envelope without an artificial load;
3. it passes the 100/250 mV large-signal tests with useful margin;
4. its bias is stable over device and temperature corners;
5. the full connected V2A–TMB–V2B dry path behaves correctly;
6. all parts are physical, THT-first and serviceable.

**Current disposition:** cascade topology selected for investigation; transistor count, exact topology, resistor values, common rail voltage and candidate acceptance remain OPEN. No simulation PASS is claimed in this document.
