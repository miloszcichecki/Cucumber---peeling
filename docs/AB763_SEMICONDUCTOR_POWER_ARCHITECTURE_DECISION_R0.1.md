# AB763 semiconductor product — common power architecture decision R0.1

**Date:** 2026-12-03  
**Repository / branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Status:** BINDING ARCHITECTURE RULE; NOMINAL RAIL VOLTAGE NOT YET FROZEN  
**Supersedes:** Any assumption that the final semiconductor product must reproduce the factory 270–409 V HT nodes or use a high-voltage cascode to connect low-voltage transistors to those nodes.

## 1. Separate the reference from the product

There are two distinct electrical systems:

1. **Factory reference model:** the original AB763 tube amplifier, retained as the measurement and comparison baseline. Its real factory HT, bias, heater, phase-inverter, output-tube, output-transformer and speaker-system behaviour remain in the reference model. Do not modify accepted reference decks or repeat closed reference measurements.
2. **Semiconductor product:** a new, tube-free analog implementation. It does not contain 12AX7/12AT7/6L6GC devices, a physical 400 V HT rail, or a physical tube-output-stage connection. Its semiconductor stages reproduce the relevant measured port behaviour of the reference at safe, practical operating voltages.

A tube-reference node voltage is not a product supply requirement. In particular, PN1/PN2 around 270–277 V and rail D around 409 V are reference-model operating points only.

## 2. One common supply first

The product shall use **one common symmetric analog supply pair, +V / 0 V / −V**, for the complete analog signal path wherever practicable.

- Do not create separate nominal supply voltages for individual blocks as a default design method.
- Do not add a local boost converter merely to preserve a factory tube-node voltage.
- First select device types and topologies that meet the required gain, impedance, noise, headroom, nonlinear transfer and recovery behaviour from the common rails.
- All blocks must be evaluated at the same candidate rail voltage and with their real upstream/downstream loading.
- Power distribution may use ordinary local RC/LC filtering and decoupling from the same rails; this is not a separate voltage domain.

**Local DC/DC conversion is allowed only as a documented exception** after the common-rail design space has been tested and shown insufficient for a specific measured requirement. The exception must name the affected block, the failed common-rail limits, the minimum additional rail required, switching-noise containment, efficiency/thermal impact and the measured improvement. It must not be used simply to avoid redesigning an unsuitable stage.

## 3. Supply-voltage selection — open engineering comparison

The existing ±15 V candidate results are retained as the baseline. The next comparison shall evaluate:

| Candidate | Total rail span | Disposition |
|---|---:|---|
| ±15 V | 30 V | Existing validated baseline for local V1A/V1B load cells and V2A C2 |
| ±16 V | 32 V | Candidate |
| ±17 V | 34 V | Upper candidate, conditional on rail tolerance and transient control |
| ±18 V | 36 V | Boundary/stress case only for OPA1655/OPA1656-based circuits; not a nominal production choice because it leaves no positive rail tolerance or overshoot margin against a 36 V maximum total supply |

The table is a test plan, not a final supply selection. If a candidate active device has a lower supply rating, its own rating governs. For any IC, verify recommended operating range, absolute maximum total supply, rail imbalance, startup/shutdown overshoot and temperature. For discrete devices, verify VCEO/VDS, SOA, dissipation and junction-temperature margin at all corners.

Do not infer that a higher rail is automatically more faithful. Choose the lowest common rail that passes the complete product's worst-case signal and dynamic requirements with suitable margin.

## 4. Required comparison metrics

For each candidate common rail, keep the same circuit topology and reference boundary conditions. Re-bias the physical stages where necessary to preserve a fair operating-point comparison; do not allow an accidental bias shift to masquerade as a supply-headroom improvement.

Measure:
- quiescent current, DC node voltages and device dissipation;
- maximum undistorted positive and negative signal swing at every block boundary;
- loaded gain and phase versus frequency;
- input and output impedance versus frequency;
- THD and harmonic distribution at the accepted 100 mVpk and 250 mVpk reference stimulus levels, plus any higher level justified by the measured full-system boundary;
- clipping polarity/asymmetry, compression, DC shift and recovery;
- rail ripple, inter-block crosstalk and power-supply rejection;
- component tolerance, temperature, device spread and supply tolerance corners;
- full-connected stability and behaviour with the physical tone controls and downstream network.

A supply candidate is not accepted from an isolated stage's apparent headroom alone.

## 5. No-tube / physical implementation rules

- The final signal path is semiconductor-only.
- Prefer THT transistors, resistors, capacitors and diodes. The user cannot solder SMD.
- An IC is permitted only where it materially helps; if SMD-only, it must be supplied on a THT adapter or a preassembled module with serviceable THT pins.
- The original Fender passive tone-stack topology and real three-terminal Bass, Treble, Mid and Volume potentiometers remain unchanged.
- Preserve the physical NORMAL and HIGH input connectors and their agreed electrical/jack behaviour.
- Preserve the agreed retained Vibrato/dry path and physical loading of omitted reference paths. Omitted Normal/reverb loading must be represented by real PCB components, not ideal current sources or dummy loads.
- The reference's tremolo behaviour is to be reproduced with a semiconductor implementation where required by the accepted product scope; no neon/LDR tube-era device is assumed to be mandatory in the product.
- Keep measurement sources and current-injection instruments out of the production netlist.

## 6. Treatment of prior high-voltage cascode work

The 2SC4304, LND150, DN2540 and related high-voltage cascode investigations remain archived as research about how one might interface a low-voltage transistor cell with the original tube plate nodes. They are **not the selected product architecture**.

Do not continue high-voltage cascode screening for the purpose of making the final product operate at factory plate voltages. Do not connect a 2N5088 directly to PN1/PN2. The accepted isolated ±15 V V1A/V1B physical load-cell results remain useful evidence that transistor networks can reproduce the reference's local DC current and incremental impedance at low voltage; their fixture-only results do not authorize any high-voltage connection.

## 7. Immediate implementation sequence

1. Preserve all accepted tube-reference decks and measurements unchanged.
2. Freeze this common-supply rule; keep nominal voltage open.
3. Reuse the accepted ±15 V V2A C2 and physical V1A/V1B results without repeating their completed baseline tests.
4. Design the next V2B stage as a cascaded physical transistor network, because C2 deliberately reduced pre-TMB gain and the corrected downstream target is approximately 271.9 V/V loaded at 1 kHz.
5. Test the V2B cascade on the common-rail candidates using the official device models and real 20 nF dry-path coupling / downstream loading.
6. Compare the connected V2A–TMB–V2B path at each rail; then proceed to the next block.
7. Only consider a local converter if the best common-rail candidate demonstrably fails a defined acceptance requirement.

## 8. Acceptance status

- Common symmetric supply architecture: **ACCEPTED**.
- One shared nominal voltage across the analog product: **ACCEPTED**.
- Nominal rail value: **OPEN — requires comparative simulation**.
- Local converters: **ALLOWED ONLY BY EVIDENCE-BASED EXCEPTION**.
- Physical high-voltage tube-node/cascode product architecture: **REJECTED / SUPERSEDED**.
- Final semiconductor product readiness: **NOT ESTABLISHED**.
