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

## 3B. Physical PNP mirror + single-NPN sink — measured 27 °C comparison

A separate candidate-B branch was tested before this document was opened. It uses a matched physical 2N5087 PNP current mirror as the high-side source and a single 2N5088 NPN sink; the upper NPN cascode is absent. This is the concrete independent-base-drive implementation for the source side, paired with the single-sink architecture.

Evidence from the earlier screens:
- Workflow [47187668796](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47187668796), artifact [15764479975](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47187668796/artifacts/15764479975): R_SET sweep. The first artifact has a filename-collision defect and retains only the final log; do not use it as complete evidence.
- Workflow [47188013295](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47188013295), artifact [15766093302](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47188013295/artifacts/15766093302): corrected combined artifact with the full R_SET sweep, output-emitter sweep and candidate-C tracking-cascode sweep.
- At R_SET=8.20 kΩ and output PNP R_E=2.49–2.50 kΩ, the single-NPN sink remains forward active and ZKA is approximately 58.89–58.94 kΩ, 1.20–1.28% above the 58.1939 kΩ target. At R_E=2.51 kΩ, NPN VCE falls to 0.514 V and VCB becomes −0.114 V; this is rejected despite a closer impedance.
- A 50-case local paired R_SET / output-emitter sweep (R_SET=8.200–8.245 kΩ in 5 Ω steps; R_E=2.490–2.510 kΩ in 5 Ω steps) produced **0/50** points passing all simultaneous current, balance, VCE, VCB, PNP VEC/VBC and ZKA gates. Closest ZKA match was 58.242 kΩ (+0.083%), but the NPN was saturated/near saturation: VCE=0.381 V and VCB=−0.248 V. Best DC-compliant point still missed ZKA by +1.126%. Workflow [47190310151](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190310151), artifact [15768351026](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190310151/artifacts/15768351026). This confirms that coordinated R_SET / output-emitter trimming alone does not close the gate.

### 3C. Candidate-C PNP-tracking cascode — rejected nominal screen

The physical PNP emitter-follower tracker was screened across NPN sink emitter resistance values at 27 °C. It did not produce a simultaneous valid operating point:
- At R_NLOAD_E=620 Ω, Q_NCAS VCE≈0.039 V and VCB≈−0.597 V; ZKA≈30.66 kΩ.
- At 660 Ω, Q_NCAS VCE≈0.502 V but VCB≈−0.125 V, PNP source VEC≈0.337 V and ZKA≈3.90 kΩ.
- At 820 Ω, Q_NCAS VCE≈0.638 V and VCB≈+0.016 V, but PNP VEC≈0.235 V, current falls to ≈1.071 mA and ZKA≈2.47 kΩ.
- The tracker therefore moves the upper-device bias but does not solve the simultaneous PNP-source / NPN-cascode compliance problem. Candidate C remains rejected; no AC or corner promotion is justified.

The CI workflows reported success because the ngspice decks executed; the above electrical outcomes are failures against the unchanged gates.

## 3D. Candidate-B physical pull-up local search — 27 °C nominal PASS

The next controlled variable was the **existing physical PN1 pull-up to the common +15 V rail**, not an added AC shunt. With the PNP mirror and single NPN sink held intact, a 28-case screen varied R_PN1_PULLUP=1.00–1.30 MΩ and output PNP R_E=2.490–2.505 kΩ.

- Workflow [47190602029 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190602029), artifact [15765908703](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190602029/artifacts/15765908703).
- **21/28** points passed the strict 27 °C nominal gates: NPN current ±1%, PNP/NPN current balance ±1%, NPN VCE≥0.5 V, NPN VCB≥0.2 V, PNP VEC≥1.0 V, PNP VBC≥0.2 V, and ZKA(1 kHz) ±1%.
- Best-margin candidate carried forward for temperature validation: R_PN1_PULLUP=1.00 MΩ, R_PLOAD_SET=8.20 kΩ, output PNP R_E=2.490 kΩ; NPN sink R_BTOP=340 kΩ and R_E=620 Ω; PNP mirror reference R_E=2.50 kΩ; physical R_RP=65.1 kΩ.
- At 27 °C: I_NPN=1.334054 mA (+0.700%); I_PNP=1.325829 mA; source/sink mismatch=0.617%; PNP mirror reference current=1.320418 mA; NPN VCE=3.774 V, VCB=3.147 V; PNP VEC=4.920 V, VBC=4.078 V; PNP/NPN collector-emitter dissipation estimates=6.52/5.03 mW.
- ZKA: 58.177 kΩ at 100 Hz, 58.165 kΩ at 1 kHz (−0.050% vs target), and 56.950 kΩ at 10 kHz. Phase at 1 kHz≈−1.18°. Only the 1 kHz impedance target is currently a strict numeric gate; retain the full frequency response for later comparison.

**Disposition:** this is a promising 27 °C nominal candidate, not a selected production value. The first 0/27/50 °C follow-up [47190852979](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190852979) is rejected as a complete AC/DC validation because its deck omitted the AC current-injection source; its DC data remain usable and show a 50 °C current error of +1.027% (just outside the ±1% gate). A corrected 15-case 0/27/50 °C calibration now sweeps the existing NPN base-feed resistor 340–344 kΩ with the required DC=0 / AC=1 mA KA injection: [workflow 47191563843](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191563843). If one fixed resistor passes all three temperatures, the next gate is independent resistor/device corners and mirror mismatch/spread—not BOM freeze.

## 3E. Candidate-B fixed-resistor temperature point — nominal 0/27/50 °C PASS

The corrected temperature calibration [47191563843 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191563843), artifact [15768891027](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191563843/artifacts/15768891027), included the required DC=0 / AC=1 mA KA injection and screened five fixed NPN base-feed resistors at 0/27/50 °C.

**One fixed value passed every nominal temperature:** R_NLOAD_BTOP=341 kΩ.

| Temperature | NPN current error | PNP/NPN mismatch | NPN VCE | NPN VCB | PNP VEC | PNP VBC | ZKA @ 1 kHz |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 °C | +0.102% | 0.388% | 6.855 V | 6.178 V | 1.855 V | 0.969 V | 58.386 kΩ (+0.329%) |
| 27 °C | +0.486% | 0.424% | 6.355 V | 5.729 V | 2.341 V | 1.498 V | 58.249 kΩ (+0.094%) |
| 50 °C | +0.815% | 0.457% | 5.895 V | 5.311 V | 2.790 V | 1.985 V | 58.130 kΩ (−0.110%) |

The PNP mirror output/reference current mismatch was 0.389–0.396%; PNP/NPN source/sink balance remained within 0.388–0.457%. ZKA across frequency:
- 0 °C: 58.397 kΩ / 58.386 kΩ / 57.315 kΩ at 100 Hz / 1 kHz / 10 kHz.
- 27 °C: 58.260 kΩ / 58.249 kΩ / 57.177 kΩ.
- 50 °C: 58.141 kΩ / 58.130 kΩ / 57.071 kΩ.

**Important sensitivity finding:** 340 kΩ passed at 0/27 °C but missed the hot current gate at +1.027%; 342 kΩ and above drove the PNP source close to saturation and collapsed ZKA. Thus 341 kΩ is a narrow nominal operating window, not evidence of resistor-tolerance robustness.

Fixed candidate carried to the next gate:
- PNP mirror source: 2N5087 output/reference pair, R_PLOAD_SET=8.20 kΩ, reference emitter=2.50 kΩ, output emitter=2.490 kΩ.
- NPN sink: 2N5088, R_NLOAD_BTOP=341 kΩ, R_NLOAD_E=620 Ω.
- Existing PN1 pull-up=1.00 MΩ; existing R_RP=65.1 kΩ.
- Rails +15/0/−15 V; KA=2.1726 V.

**Disposition:** nominal 0/27/50 °C PASS only. Proceed to independent ±1% resistor corners and then model/device spread. No production BOM, PCB, or complete V2B acceptance.

## 3F. Candidate-B independent ±1% resistor corners — FAIL

The selected 341 kΩ / 2.490 kΩ / 8.20 kΩ nominal point was subjected to 8 independent ±1% resistor variations across 0/27/50 °C: NPN base-feed top and lower-return resistors, NPN emitter resistor, PNP output and reference emitter resistors, PNP mirror set resistor, PN1 pull-up and physical AC shunt. All 768 ngspice decks completed and were parsed.

- Workflow [47191954020 — strict electrical gate FAILURE](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191954020), artifact [15768477608](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191954020/artifacts/15768477608).
- Only **53/768** independent corners passed every unchanged gate (21/256 at 0 °C, 15/256 at 27 °C, 17/256 at 50 °C).
- Source/sink current balance stayed within 0.267–0.923% in every case, but the PNP mirror output/reference current mismatch exceeded 1% in 444 cases and NPN current error exceeded ±1% in 440 cases.
- ZKA(1 kHz) failed its ±1% gate in 619 cases. PNP VEC fell below 1 V in 328 cases; PNP VBC fell below 0.2 V in 332 cases. NPN VCB was below 0.2 V in 256 cases and NPN VCE below 0.5 V in 238 cases.
- The PNP mirror set resistor is the strongest single sensitivity: only 4/384 cases passed with its −1% corner versus 49/384 with its +1% corner. This is a bias/load-line sensitivity, not merely a current-balance issue.

**Disposition:** candidate B is a valid nominal 0/27/50 °C demonstrator but **not a robust fixed-resistor implementation**. Do not select its values for production or build a BOM/PCB from this result. The next comparison replaces the passive NPN divider sink with a physical diode-connected NPN current-mirror sink while preserving the PNP source mirror and all common measurement boundaries. This is a new isolated candidate D, not a modification to canonical C3/C4.

## 3G. Candidate-D complementary current mirrors — paired 27 °C nominal PASS

Candidate D replaces the passive NPN divider with a diode-connected 2N5088 reference transistor and a matched 2N5088 output sink. The existing PNP 2N5087 source mirror and common KA/PN1 measurement boundary remain unchanged. After the first coarse NPN set-resistor screen, a 99-case paired search varied NPN mirror set resistance (8.400–8.500 kΩ) and the existing physical PN1 pull-up (600–1000 kΩ).

- Workflow [47193157313 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193157313), artifact [15768047301](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193157313/artifacts/15768047301).
- **13/99** points passed every unchanged 27 °C nominal gate: NPN current ±1%, source/sink balance ±1%, both mirror ratios ±1%, NPN VCE≥0.5 V / VCB≥0.2 V, PNP VEC≥1.0 V / VBC≥0.2 V, and ZKA(1 kHz) ±1%.
- Best-balanced point carried forward: R_NLOAD_SET=8.50 kΩ, R_PN1_PULLUP=750 kΩ. Other values unchanged: NPN reference/output emitter=620 Ω, PNP output emitter=2.490 kΩ, PNP reference emitter=2.50 kΩ, PNP mirror set=8.20 kΩ, R_RP=65.1 kΩ.
- At 27 °C: NPN current error +0.784%; PNP/NPN mismatch 0.707%; PNP mirror output/reference mismatch 0.402%; NPN mirror output/reference mismatch 0.135%.
- Compliance: NPN VCE=4.916 V, VCB=4.289 V; PNP VEC=3.777 V, VBC=2.935 V.
- ZKA: 58.066 kΩ at 100 Hz, 58.065 kΩ at 1 kHz (−0.222%), 57.961 kΩ at 10 kHz; phase at 1 kHz≈−0.344°.
- The 13/99 result is only a nominal 27 °C screen. Selected-point 0/27/50 °C validation is running separately under workflow [47193388382](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193388382). No tolerance or device-spread PASS is claimed.

## 3H. Candidate-D fixed NPN mirror set — nominal 0/27/50 °C PASS

The first candidate-D selected point (8.50 kΩ) missed the hot current gate at +1.131%. A fine four-value NPN mirror set sweep at 0/27/50 °C found one fixed value that passed all nominal gates:

- Workflow [47193639744 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193639744), artifact [15768624282](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193639744/artifacts/15768624282).
- Selected NPN mirror set R_NLOAD_SET=8.520 kΩ; existing PN1 pull-up=750 kΩ. All other candidate-D nominal values unchanged.

| Temperature | NPN current error | PNP/NPN mismatch | NPN VCE | NPN VCB | PNP VEC | PNP VBC | ZKA @ 1 kHz |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 °C | +0.205% | 0.492% | 7.103 V | 6.426 V | 1.607 V | 0.720 V | 58.215 kΩ (+0.035%) |
| 27 °C | +0.614% | 0.552% | 6.485 V | 5.858 V | 2.211 V | 1.368 V | 58.084 kΩ (−0.190%) |
| 50 °C | +0.964% | 0.604% | 5.937 V | 5.353 V | 2.746 V | 1.942 V | 57.970 kΩ (−0.385%) |

PNP mirror output/reference mismatch was 0.387–0.396%; NPN mirror output/reference mismatch was 0.180–0.185%. All three nominal temperatures pass the current, mirror, active-region and 1 kHz impedance gates.

**Sensitivity warning:** the 50 °C current error is only 0.036 percentage points inside the +1% limit, while the 0 °C PNP VEC/VBC margins are 1.607/0.720 V. This is not a robust design claim. The next test must perturb the two mirror set resistors independently by ±1% before any production decision.

## 3I. Candidate-D independent mirror-set ±1% corners — FAIL

The two current-setting resistors were independently perturbed by ±1% at 0/27/50 °C (12 cases total), with all other candidate-D values held at nominal.

- Workflow [47193981377 — strict gate FAILURE](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193981377), artifact [15768714585](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193981377/artifacts/15768714585).
- Only **1/12** cases passed all unchanged gates. The all-nominal 0/27/50 °C point remains valid, but independent mirror-set tolerance is not.
- The high NPN mirror-set corner drives the PNP source close to saturation; the low PNP mirror-set corner causes the PNP source compliance to collapse in combination with the NPN mirror. The worst failures are not merely small current errors: they include loss of PNP VEC/VBC and collapse of ZKA.
- This is enough to reject candidate D as a fixed 1% resistor implementation; a full 8-resistor corner matrix is not justified until the two independent set-current paths are made less sensitive.

**Disposition:** candidate D is nominally promising but not robust. The next isolated topology is a three-transistor Wilson NPN sink, which uses local current feedback to improve output resistance and reduce mirror base-current error without stacking a conventional cascode. This is candidate E; it must still pass the same DC headroom, current, ZKA, temperature and tolerance gates. Wilson topology background: university analog-design notes describe its feedback-based output-resistance improvement and the associated compliance trade-off ([Purdue lecture](https://www.physics.purdue.edu/~jones105/phys53600_Spring2020/lectures/Phys53600_Lecture12.pdf), [Pisa BJT-mirror slides](https://docenti.ing.unipi.it/~a008309/mat_stud/PSM/2023/Slides/pdf/13_BJT_Mirrors_V2.pdf)).

## 3J. Candidate-E Wilson sink — coarse 27 °C screen FAIL; paired screen pending

The first 12-point Wilson reference-resistor screen (7.8–8.9 kΩ, 100 Ω steps) found no point passing all simultaneous gates.

- Workflow [47194381551 — strict nominal gate FAILURE](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47194381551), artifact [15770151577](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47194381551/artifacts/15770151577).
- At R_NW_SET=7.8 kΩ, Q_NW_Q3 is saturated (VCE≈0.059 V, VCB≈−0.573 V); ZKA≈1.03 kΩ.
- At 8.0 kΩ, Q_NW_Q3 remains saturated (VCE≈0.151 V, VCB≈−0.477 V); ZKA≈19.96 kΩ, still far below target.
- At 8.1 kΩ, Q_NW_Q3 has ample headroom (VCE≈7.738 V, VCB≈7.111 V), but the PNP source is saturated (VEC≈0.338 V, VBC≈−0.505 V); ZKA≈8.42 kΩ.
- At 8.2 kΩ, PNP compliance remains lost and NPN current falls below target. The coarse sweep shows no overlap between output-device compliance and PNP-source compliance.

A follow-up 54-case paired screen varies the Wilson reference resistor (8.000–8.200 kΩ) and the existing PN1 pull-up (750 kΩ–1.50 MΩ) while preserving the physical load and all gates: [workflow 47194652571](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47194652571). It is still running; no candidate-E pass is claimed.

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
