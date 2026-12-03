# AB763 V2B discrete cascade C1 — initial physical candidate R0.1

**Date:** 2026-12-03  
**Status:** FIRST SIMULATION CANDIDATE — NOT ACCEPTED  
**Supply:** common ±15 V baseline  
**Source test:** `tests/AB763_V2B_CASCADE_C1_2N5088.cir`  
**Generator:** `scripts/generate_v2b_cascade_c1.py`  
**CI:** `.github/workflows/ngspice-v2b-cascade-c1.yml`

## 1. Reused reference evidence — no new tube-reference measurements

The following measured factory results are fixed design targets. Do not rerun their tube-reference sweeps:

- V2B loaded gain/phase and complex Zin/Zout: `AB763_R0.7_VIBRATO_V2B_TWO_PORT_RESULTS_R0.1.md`.
- C2 V2A/TMB transfer and exact guitar-equivalent V2B input levels: `AB763_V2A_DISCRETE_C2_RESULTS_R0.1.md`.
- Normal-channel shared-node DC and small-signal loading: M-030.
- Combined Normal/reverb loading and full-connected dry path: M-034.
- Factory V2B output coupling: 20 nF C_VIB_DRY, not 100 nF / 220 kΩ.

For C2 gain redistribution, the candidate sees 3.8882 mVpk at the 100 mVpk guitar-equivalent case and 9.6977 mVpk at the 250 mVpk case. It must reproduce the original PV2 signal of 1.05772 Vpk and 2.63916 Vpk respectively. The loaded gain target is approximately 271.9 V/V at 1 kHz, with the original inversion.

The factory V2B two-port targets remain 824.629 kΩ / −32.94° Zin and 36.622 kΩ / −3.54° Zout at 1 kHz, plus the 100 Hz and 10 kHz points in the existing report.

## 2. C1 topology

All active devices are physical through-hole transistors:

1. QBUF1/QBUF2: 2N5088 Darlington emitter-follower input buffer. It isolates the high-impedance input boundary from the first gain cell's low-resistance bias network.
2. QV2B1: 2N5088 common-emitter stage with its emitter returned to physical shared node KA.
3. QV2B2: 2N5088 common-emitter gain stage biased between the same ±15 V rails.
4. QV2B3: 2N5088 common-emitter output gain stage; 36.6 kΩ collector resistor is an initial attempt to match measured output impedance.
5. QPLOAD/QNLOAD: 2N5087 PNP high-side current source and 2N5088 NPN load cell for the omitted Normal V1B contribution at shared KA. A physical 820 Ω / 25 µF KA network is retained. The AC shunt starts at the isolated V1B cell's 59.6 kΩ value; the connected PNP/NPN output resistance may require recalibration.

No OPA, ideal gain element, behavioural source, dummy load, or separate local supply is used in this C1 signal path.

## 3. Port and loading boundary

- Input port GV2 uses a 1.1 MΩ / 10 MΩ bias divider and a physical 105 pF input capacitor. This is intended to reproduce the measured complex input boundary; the 10 µF input coupling capacitor is included in the test fixture.
- The first active gain cell's emitter is connected to the shared KA network, not independently grounded.
- PV2 is loaded through the factory 20 nF C_VIB_DRY.
- The original dry/reverb input branches at VIB_DRY are retained: 500 pF to the 1 MΩ V3 grid return and 3.3 MΩ // 10 pF to the 220 kΩ V4B grid return.
- This is a local C1 screening fixture. It does not yet claim the full M-034 downstream network or a connected V2A C2/TMB integration PASS. The next integration step must insert the accepted physical V2A C2/TMB network and the full measured downstream boundary; it must not repeat the tube reference characterization.

## 4. Initial component values

| Section | Initial values |
|---|---|
| Input bias | 10 MΩ to +15 V, 1.1 MΩ to 0 V, 105 pF to 0 V |
| Darlington buffer | 2 × 2N5088, 10 kΩ emitter resistor to −15 V |
| V2B1 | 220 kΩ / 100 kΩ base divider, 4.7 kΩ collector, 1.2 kΩ emitter to KA |
| V2B2 | 1.8 MΩ / 100 kΩ base divider (+15/−15), 18 kΩ collector, 910 Ω emitter to −15 V |
| V2B3 | 1.3 MΩ / 100 kΩ base divider (+15/−15), 36.6 kΩ collector, 4.0 kΩ emitter to −15 V |
| Interstage | 10 µF coupling capacitors |
| KA load cell | 2N5087 PNP source, 2N5088 NPN sink, 4.47 kΩ PNP emitter resistor, 249 kΩ / 100 kΩ NPN base divider, 1 kΩ emitter resistor, 59.6 kΩ AC shunt behind 100 µF |
| Output | Factory 20 nF C_VIB_DRY |

Values are starting hypotheses only. The first ngspice run must decide whether the load cell biases correctly, whether the three gain stages remain in forward-active operation, and whether the cascade has the intended gain and impedance. No resistor value is frozen by this note.

## 5. CI measurements

The workflow measures:
- DC operating points and collector currents for the KA load cell, Darlington buffer and all three gain stages;
- loaded gain and phase at 100 Hz, 1 kHz and 10 kHz;
- input impedance magnitude and phase at the same frequencies;
- output impedance at the same frequencies with the downstream load disconnected, per the original two-port protocol;
- 100 mVpk and 250 mVpk guitar-equivalent transient THD (H2–H10), PV2 amplitude and KA movement.

Initial comparison gates:
- gain at 1 kHz: target 271.9 V/V, phase near 180°;
- input impedance: target 824.629 kΩ / −32.94° at 1 kHz;
- output impedance: target 36.622 kΩ / −3.54° at 1 kHz;
- transient PV2 amplitude: 1.05772 Vpk / 2.63916 Vpk at the two input levels;
- all BJT devices remain forward-active with adequate VCE; all resistor/transistor power and SOA limits respected.

A numerical deviation is a REVIEW result, not a PASS. The design is expected to need value optimization. The workflow is evidence collection, not an automatic acceptance certificate.

## 6. Next decision after first run

1. Inspect model download, operating point, current balance at KA and any simulator convergence/parser errors.
2. If the current-source/load cell is incorrect, tune that cell first without changing the cascade.
3. Tune the cascade gain distribution while preserving the measured input/output port targets.
4. Once the local C1 is stable, integrate the real V2A C2/TMB and full measured downstream network.
5. Compare the connected hybrid against the already accepted tube-reference transfer matrix. Do not repeat the original reference measurements.
6. Only after the connected C1 result is stable, compare ±15 V against ±16 V and ±17 V; use the same common rails for all blocks. Local converters remain a last resort.

**No candidate PASS is claimed until the actual CI logs and waveforms have been reviewed.**
