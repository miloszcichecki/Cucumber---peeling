# AB763 V1R C5 current-source/current-sink architecture comparison R0.1

**Date:** 2026-12-03  
**Status:** DESIGN / TEST PLAN — no replacement topology selected; C5 remains FAIL  
**Parent checkpoint:** `4adcb92884ed8f692a6de03a269f5e6487e98d10`

## 1. Purpose and scope

The C5 PNP/NPN cascode load-line crossover is closed. The 115–124 kΩ sweep demonstrated that the existing topology has no interval in which the PNP source and both NPN devices simultaneously retain forward-active compliance. Further resistor-only trimming of this C5 fixture is stopped.

This document defines the next isolated comparison. It is not a production design, does not select component values, and does not change the canonical C3/C4 decks or their evidence.

## 2. Fixed comparison boundary

Every candidate must use the same reference conditions:

- Common rails: +15 V / 0 V / −15 V.
- KA bias: 2.1726 V DC.
- Load-cell target current: 1.324780 mA (retain the exact source/sink current-balance criterion already used by the project analyzers).
- Port impedance reference: 58.194 kΩ at 1 kHz.
- Measure complex port impedance at 100 Hz, 1 kHz and 10 kHz using the existing DC=0 AC injection method; retain magnitude and phase.
- Use the same vendor 2N5087 / 2N5088 model files and record their SHA-256 hashes for each run.
- Hold the downstream V2B boundary and the physical KA bias fixture identical between candidates.

The existing 2N5087/2N5088 models and fixture are diagnostic comparison inputs, not evidence that any candidate is production robust.

## 2A. Central model audit — completed

Workflow [47189085075 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47189085075); evidence artifact [15766996489](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47189085075/artifacts/15766996489).

The CI downloaded both official Central Semiconductor libraries, verified byte-identical SHA-256 hashes against the C5 crossover run, and parsed exactly one BJT model declaration from each file. These are the actual model values selected by the existing C5 generator:

| Parameter | 2N5088 NPN | 2N5087 PNP |
|---|---:|---:|
| IS | 38.116 fA | 2.45 fA |
| VAF | 100 V | 139 V |
| BF | 599.06 | 1.135 k |
| NE | 1.9979 | 2.00 |
| ISE | 38.128 fA | 380 fA |
| IKF | 0.76234 A | 21.2 mA |
| BR | 10.364 | 4.00 |
| RC | 0.23381 Ω | 42.6 Ω |
| RB | 9.7439 Ω | 426 Ω |
| CJC | 5.3208 pF | 11.8 pF |
| CJE | 11.658 pF | 9.65 pF |
| TF | 457.31 ps | 0.80 ns |
| TR | 10 ns | 182.6 ns |

- 2N5088 SHA-256: `b1c2a377017142e78dc7d2c3318c888617c82341055f91227471782ec4e6a7c0`.
- 2N5087 SHA-256: `d8bc7b1771d656a0971c894515b070459a28289930c44edd7c17603d579fab09`.
- Both hashes match the model files used by the completed C5 crossover run exactly.
- The PNP model's `RC=42.6 Ω` and `RB=426 Ω` are significant and must be retained in every architecture comparison. Do not replace these libraries with generic/third-party 2N5087/2N5088 models.
- This audit validates model provenance and parsing only; it does not validate any circuit topology.

## 3. Candidate architectures (all isolated)

### A — PNP high-side source with independent base drive

Retain a high-side PNP source, but replace the present passive base-bias allocation with an independently driven/referenced base-bias network. The design objective is to provide sufficient PNP emitter-to-collector compliance without forcing the NPN sink/cascode node outside its active region.

Record the PNP base-drive current, source current, PNP VEC/VBC, driver dissipation and sensitivity to the base-reference source impedance. Do not select a base-drive transistor or resistor values until the DC budget is calculated from the actual vendor model and checked against device limits.

### B — Single-NPN sink (no upper cascode)

Remove the upper NPN cascode from this candidate only. Use one NPN sink with an explicit, independently characterized base reference and emitter degeneration. This is a topology comparison, not a proposal to alter C3 or C4.

The candidate must meet the same current and port-impedance targets while maintaining NPN VCE and VCB margins. If its output impedance cannot meet the reference without violating the DC gates, reject it rather than adding an artificial AC shunt to force a match.

### C — NPN cascode with independent bias/reference

Retain a two-device NPN sink only if the upper device receives a bias/reference independent of the present simple 100 kΩ / 49.9 kΩ divider. Allocate voltage headroom explicitly between the lower sink and upper cascode; do not tune the divider blindly.

Record both devices' VCE, VCB, collector currents and dissipation. Both NPNs must remain forward-active simultaneously with the PNP source.

## 3A. Existing C4 single-sink reference for candidate B

The project already has a useful non-cascode comparison point; do not rebuild or overwrite it. C4 V1O selected the following **nominal-only** reference after 165 simulations:

- PNP base-feed top: 38.6 kΩ; PNP emitter: 2.80 kΩ.
- NPN base-feed top: 360 kΩ; NPN emitter: 515 Ω.
- PNP pull-up: 1.30 MΩ; AC shunt: 65.1 kΩ.
- One diode-connected 2N5088 in the PNP upper feed and one in the NPN lower-divider return.
- Nominal 0/27/50 °C: current error −0.255/+0.083/+0.352%; NPN VCE 4.477/3.878/3.255 V; PNP VEC 3.980/4.566/5.179 V; ZKA 58.293/58.179/58.069 kΩ.

This is a useful candidate-B control because it uses a single NPN sink rather than the failed upper cascode. It is **not** accepted as robust or production-ready: the separate C4 V1P independent ±1% resistor/temperature corner run is still required. Keep its source, report and evidence immutable. The earlier V1M 8/192 corner result is not erased by V1O's improved nominal point.

## 4. Mandatory simultaneous DC compliance budget

For every operating point, report signed terminal voltages and currents, not only node voltages.

- PNP source: `VEC_P = V(E_PNP) - V(C_PNP)`; require positive forward-active margin above the saturation knee.
- Each NPN sink/cascode: `VCE_N = V(C_NPN) - V(E_NPN)` and `VCB_N = V(C_NPN) - V(B_NPN)`; require positive forward-active margins for both quantities.
- For a two-NPN cascode, the inequalities must hold for both devices at the same operating point.
- Current balance: report `I_SOURCE`, `I_SINK`, absolute mismatch and percentage mismatch against the 1.324780 mA target.
- Report all transistor power dissipations and confirm operation remains within the vendor model/device limits.

The required margins must be numerically defined from the selected device datasheets/model characteristics before candidate scoring. Do not invent a convenient margin after seeing the results, and do not accept a point that passes only one transistor or one polarity.

A candidate is rejected at the DC stage if any device is saturated, cut off unintentionally, outside its allowed dissipation, or if the source/sink current-balance gate fails. No AC impedance result can override a DC rejection.

## 5. AC and dynamic sequence

Only candidates passing all simultaneous DC gates proceed:

1. Run the existing small-signal differential port-injection fixture with the injection source DC=0.
2. Extract complex ZKA at 100 Hz, 1 kHz and 10 kHz; compare against the measured reference envelope and preserve phase.
3. Check that the measured impedance is not being created by an artificial parallel shunt or a shifted KA operating point.
4. Run transient recovery and large-signal checks at the same physical load boundary; record clipping, asymmetry, settling and DC shift.
5. Only after a nominal candidate passes, run 0 °C / 27 °C / 50 °C, resistor tolerance and device-spread corners.

## 6. Evidence and change control

- Preserve the C5 crossover evidence artifact `15763675791` and workflow run `47182713672`.
- C5 remains **FAIL**. CI success means the decks executed; it does not mean the circuit passed.
- Do not promote any value from the 115–124 kΩ sweep into a canonical deck or BOM.
- Keep C3 canonical deck `tests/AB763_V2B_CASCADE_C3_2N5088.cir` unchanged.
- Keep all C4 candidate decks and reports unchanged; their nominal and corner dispositions remain separate evidence.
- Every candidate receives a separate deck, generator, analyzer output and artifact. No candidate may overwrite another candidate's source.
- No production BOM, PCB, or connected V2B acceptance is authorized by this comparison plan.

## 7. Next execution order

1. Extract and document the 2N5087/2N5088 model parameters relevant to DC compliance and verify model hashes.
2. Build three isolated DC-only candidate fixtures (A/B/C) at the fixed boundary above.
3. Run ngspice operating-point analysis and apply the simultaneous DC compliance gates.
4. Do not generate or interpret AC ZKA for a candidate that fails the DC stage.
5. Carry only DC-passing candidate(s) into the common AC/transient/corner sequence.

**Current decision:** no topology selected. C5 remains FAIL until one architecture passes the complete DC, AC impedance, transient and corner gates.
