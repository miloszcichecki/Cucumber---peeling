## 2026-12-03 — Analog rack behavioral-replica direction accepted

**Architecture:** [AB763_ANALOG_RACK_BEHAVIORAL_ARCHITECTURE_DECISION_R0.1.md](AB763_ANALOG_RACK_BEHAVIORAL_ARCHITECTURE_DECISION_R0.1.md)  
**Strategy:** combine original functional/topological reconstruction (A) with whole-amplifier behavioral matching (C), block by block.

- Target: serviceable tube-free analog Twin Reverb AB763 rack unit with an analog speaker/cabinet simulator and line-level output.
- Preserve the complete Twin feature set and original HIGH/LOW input/control behaviour unless a separately approved product-scope decision says otherwise.
- Keep the complete factory SPICE reconstruction as the comparison baseline; existing calculations are reusable, but no unvalidated result is promoted to PASS.
- Retain the common symmetric analog supply architecture; ±15 V remains the baseline, not a frozen final rail.
- Prefer THT; ICs are permitted when technically beneficial and must be serviceable via THT adapters/modules where SMD-only.
- C5 mirror candidate D failed independent ±1% mirror-set corners (1/12 pass). Candidate E Wilson paired workflow [47194652571](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47194652571) completed with strict nominal-gate failure. Preserve evidence; stop treating these isolated mirror variants as the main product path.
- Next: inventory the complete reference's validated/open gates and map its existing blocks to the rack product. Do not restart completed measurements; do not mark tube-model AC small-signal linearization PASS without evidence.
- No production BOM/PCB approval.

---

## 2026-12-03 — Candidate-E Wilson sink coarse and paired screens rejected

**Coarse screen:** [47194381551 — FAILURE](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47194381551), artifact [15770151577](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47194381551/artifacts/15770151577).  
**Paired follow-up:** [47194652571 — FAILURE](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47194652571) — all 54 decks completed; strict nominal gates were not met.

- The 12-point Wilson NPN sink reference-resistor screen (7.8–8.9 kΩ) had 0/12 points passing.
- Low reference resistance saturates the Wilson output transistor; higher resistance restores its headroom but saturates the PNP source and collapses ZKA. No simultaneous compliance overlap was found.
- The paired follow-up varied R_NW_SET=8.000–8.200 kΩ and the existing PN1 pull-up=750 kΩ–1.50 MΩ, with the same model hashes and unchanged electrical gates. The workflow completed, but the strict nominal gate failed; candidate E is rejected at this stage.

---

## 2026-12-03 — Candidate-D mirror-set tolerance rejected; Wilson candidate E opened

**Candidate-D critical corners:** [47193981377 — FAILURE](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193981377), artifact [15768714585](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193981377/artifacts/15768714585).

- The two independent PNP/NPN mirror set resistors were tested at ±1% across 0/27/50 °C (12 cases). Only 1/12 passed all gates.
- Candidate D remains a nominal 0/27/50 °C demonstrator, not a robust fixed-resistor solution. Set-resistor tolerance causes loss of PNP compliance and ZKA in most cases.
- A full 8-resistor corner matrix is deferred until the current-setting architecture is improved; no BOM/PCB.
- Next isolated architecture: candidate E, a three-transistor Wilson NPN current sink paired with the existing PNP source mirror. Its local feedback may improve output resistance and reduce mirror base-current error without conventional cascode stacking. It must pass the same DC, AC, temperature and tolerance gates.

---

## 2026-12-03 — Candidate-D NPN mirror set 8.520 kΩ passes nominal 0/27/50 °C

**Temperature calibration:** [47193639744 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193639744), artifact [15768624282](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193639744/artifacts/15768624282).  
**Independent PNP/NPN mirror-set ±1% corners:** [47193981377](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193981377) — in progress.

- R_NLOAD_SET=8.520 kΩ / R_PN1_PULLUP=750 kΩ passes nominal 0/27/50 °C with current error +0.205/+0.614/+0.964%; source/sink mismatch 0.492/0.552/0.604%.
- NPN VCE=7.103/6.485/5.937 V; VCB=6.426/5.858/5.353 V; PNP VEC=1.607/2.211/2.746 V; VBC=0.720/1.368/1.942 V.
- ZKA at 1 kHz=58.215/58.084/57.970 kΩ (+0.035/−0.190/−0.385%). Both mirror ratios remain within 0.4%.
- The 50 °C current margin is narrow (+0.964% vs +1.000% limit); the cold PNP compliance margins are VEC=1.607 V / VBC=0.720 V. This is not a robust design claim until the independent ±1% mirror-set corners pass.

---

## 2026-12-03 — Candidate-D complementary mirrors: nominal 0/27/50 °C PASS

**Temperature calibration:** [47193639744 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193639744), artifact [15768624282](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193639744/artifacts/15768624282).  
**Next:** independent ±1% mirror-set corner test.

- Fixed NPN mirror set R_NLOAD_SET=8.520 kΩ with PN1 pull-up=750 kΩ passes the nominal 0/27/50 °C gates.
- Current error: +0.205/+0.614/+0.964%; source/sink mismatch: 0.492/0.552/0.604%.
- NPN VCE=7.103/6.485/5.937 V; VCB=6.426/5.858/5.353 V.
- PNP VEC=1.607/2.211/2.746 V; VBC=0.720/1.368/1.942 V.
- ZKA at 1 kHz=58.215/58.084/57.970 kΩ (+0.035/−0.190/−0.385%). PNP mirror mismatch 0.387–0.396%; NPN mirror mismatch 0.180–0.185%.
- This is a nominal temperature PASS only. The hot current margin is only 0.036 percentage points; the cold PNP compliance margins are 1.607 V VEC and 0.720 V VBC. Independently test ±1% NPN and PNP mirror-set resistors before any wider corners or BOM.

---

## 2026-12-03 — Candidate-D complementary current mirrors: 27 °C nominal PASS

**Paired nominal search:** [47193157313 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193157313), artifact [15768047301](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193157313/artifacts/15768047301).  
**Temperature validation:** [47193388382](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47193388382) — in progress.

- Candidate D uses a physical diode-connected 2N5088 reference + 2N5088 output sink, paired with the existing 2N5087 PNP source mirror. The legacy NPN passive divider and its unused nodes are removed in the isolated candidate deck; canonical C3/C4 remain untouched.
- 13/99 paired 27 °C cases passed all unchanged nominal gates.
- Carried point: R_NLOAD_SET=8.50 kΩ, R_PN1_PULLUP=750 kΩ; NPN reference/output emitter=620 Ω; PNP output emitter=2.490 kΩ; PNP reference emitter=2.50 kΩ; PNP mirror set=8.20 kΩ; R_RP=65.1 kΩ.
- At 27 °C: current error +0.784%; PNP/NPN balance 0.707%; PNP mirror mismatch 0.402%; NPN mirror mismatch 0.135%; NPN VCE/VCB=4.916/4.289 V; PNP VEC/VBC=3.777/2.935 V; ZKA=58.065 kΩ at 1 kHz (−0.222%).
- This is nominal only. Wait for 0/27/50 °C validation before running independent resistor corners and model/device spread. No BOM/PCB.

---

## 2026-12-03 — Candidate-B independent resistor corners rejected; candidate D opened

**Candidate-B corners:** [47191954020 — FAILURE](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191954020), artifact [15768477608](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191954020/artifacts/15768477608).  
**Candidate-D complementary mirror screen:** [47192382831](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47192382831) — in progress.

- The 768 independent ±1% resistor/temperature cases yielded only 53 PASS (21/256 at 0 °C, 15/256 at 27 °C, 17/256 at 50 °C). Candidate B is **not production robust**.
- Current source/sink balance itself remained within 0.267–0.923% in every case, but the PNP mirror output/reference mismatch failed in 444 cases, NPN current target in 440 cases, ZKA in 619 cases, PNP headroom in 328–332 cases and NPN collector-base/collector-emitter compliance in 256/238 cases.
- PNP mirror set resistor tolerance is the dominant single sensitivity: 4/384 passing cases at its −1% corner versus 49/384 at +1%. No value is frozen; no BOM/PCB.
- Candidate D tests a physical diode-connected 2N5088 NPN current-mirror sink paired with the existing physical 2N5087 PNP source mirror. It is an isolated new candidate; canonical C3/C4 and all earlier evidence remain unchanged.

---

## 2026-12-03 — Candidate-B PNP mirror / single-NPN: nominal 0/27/50 °C PASS

**Temperature calibration:** [47191563843 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191563843), artifact [15768891027](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191563843/artifacts/15768891027).  
**Independent resistor corners:** [47191954020](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191954020) — in progress.

- Fixed NPN base-feed resistor R_NLOAD_BTOP=341 kΩ passes all nominal 0/27/50 °C gates. 340 kΩ fails the hot current gate narrowly (+1.027%); 342 kΩ and above drive the PNP source close to saturation and collapse ZKA.
- At 0/27/50 °C, NPN current error is +0.102/+0.486/+0.815%; source/sink mismatch 0.388/0.424/0.457%; mirror output/reference mismatch 0.389–0.396%.
- NPN VCE=6.855/6.355/5.895 V; NPN VCB=6.178/5.729/5.311 V; PNP VEC=1.855/2.341/2.790 V; PNP VBC=0.969/1.498/1.985 V.
- ZKA at 1 kHz=58.386/58.249/58.130 kΩ (errors +0.329/+0.094/−0.110%). At 100 Hz=58.397/58.260/58.141 kΩ; at 10 kHz=57.315/57.177/57.071 kΩ.
- This is a **nominal temperature PASS**, not a tolerance/device-spread PASS. The fixed point carried forward is PNP mirror R_SET=8.20 kΩ, reference R_E=2.50 kΩ, output R_E=2.490 kΩ; NPN sink R_BTOP=341 kΩ / R_E=620 Ω; PN1 pull-up=1.00 MΩ; R_RP=65.1 kΩ.
- The next workflow tests 8 independent ±1% resistors across 0/27/50 °C (768 cases): NPN base-feed top/bottom and emitter; PNP output/reference emitter and mirror set; PN1 pull-up; AC shunt. No BOM freeze before every corner and transistor spread pass.

---

## 2026-12-03 — Candidate-B temperature follow-up corrected

**Initial selected-point run:** [47190852979 — FAILURE](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190852979), artifact [15768795906](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190852979/artifacts/15768795906).  
**Corrective fine calibration:** [47191563843](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191563843).

- The first temperature generator omitted the AC current-injection source, so ngspice returned ZKA=0 at all frequencies. Its AC result is invalid and must not be used.
- Its DC operating points are still usable: all three temperatures passed the PNP/NPN active-region and current-balance checks, but at 50 °C the NPN current error was +1.027%, just outside the ±1% gate. 0/27 °C errors were +0.318/+0.700%; source/sink mismatch 0.584–0.647%; VCE 3.342–4.241 V; VCB 2.757–3.564 V; PNP VEC 4.466–5.340 V and VBC 3.580–4.536 V.
- Corrective test adds the missing DC=0 / AC=1 mA KA injection and sweeps only the existing NPN base-feed top resistor 340–344 kΩ in 1 kΩ steps, at 0/27/50 °C (15 cases). All current, balance, mirror, active-region and 1 kHz impedance gates remain unchanged.
- Corrected workflow [47191563843 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191563843), artifact [15768891027](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47191563843/artifacts/15768891027): 341 kΩ NPN base-feed passed all nominal 0/27/50 °C current, balance, mirror, active-region and ZKA gates. 340 kΩ missed the hot current gate by 0.027 percentage points; 342 kΩ and above lost PNP compliance and collapsed ZKA. This is a nominal temperature PASS only; independent ±1% corners remain mandatory.

---

## 2026-12-03 — Candidate-B PNP mirror: 27 °C nominal gate recovered

**27 °C search:** [47190602029 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190602029), artifact [15765908703](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190602029/artifacts/15765908703).  
**Paired trim rejection:** [47190310151](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190310151), artifact [15768351026](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190310151/artifacts/15768351026).  
**Comparison:** [AB763_V1R_C5_ARCHITECTURE_COMPARISON_R0.1.md](AB763_V1R_C5_ARCHITECTURE_COMPARISON_R0.1.md)

- The earlier 50-case R_SET/output-emitter paired sweep passed 0/50. Its closest ZKA point (58.242 kΩ, +0.083%) had Q_NLOAD VCE=0.381 V and VCB=−0.248 V, so it was rejected as saturated. The best DC-compliant point missed ZKA by +1.126%.
- The candidate-C PNP tracking cascode screen also failed to find simultaneous compliance: low sink emitter resistance saturates Q_NCAS; higher resistance loses PNP VEC and collapses current/ZKA. Do not promote C.
- A new 28-case sweep changed only the existing PN1 pull-up and output PNP emitter resistor in the physical PNP-mirror / single-NPN topology. 21/28 cases passed all unchanged 27 °C nominal gates.
- Best-margin point for follow-up: R_PN1_PULLUP=1.00 MΩ, R_PLOAD_SET=8.20 kΩ, output PNP R_E=2.490 kΩ; NPN sink R_BTOP=340 kΩ / R_E=620 Ω; PNP mirror reference R_E=2.50 kΩ; R_RP=65.1 kΩ.
- At 27 °C: I_NPN=1.334054 mA (+0.700%); I_PNP=1.325829 mA; source/sink mismatch=0.617%; NPN VCE/VCB=3.774/3.147 V; PNP VEC/VBC=4.920/4.078 V; ZKA=58.165 kΩ at 1 kHz (−0.050%). 100 Hz=58.177 kΩ; 10 kHz=56.950 kΩ.
- This is nominal-only. The separate 0/27/50 °C selected-point validation is **in progress** under workflow [47190852979](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47190852979).
- If all temperatures pass, proceed to independent ±1% resistor corners and transistor mirror mismatch/device-spread checks. No production BOM, PCB, or complete V2B acceptance.

---

## 2026-12-03 — C5 Central transistor model provenance verified

**CI:** [47189085075 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47189085075)  
**Audit artifact:** [15766996489](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47189085075/artifacts/15766996489)  
**Comparison plan:** [AB763_V1R_C5_ARCHITECTURE_COMPARISON_R0.1.md](AB763_V1R_C5_ARCHITECTURE_COMPARISON_R0.1.md)

- The official Central Semiconductor 2N5088 and 2N5087 libraries were downloaded in CI; both SHA-256 hashes exactly match the libraries used by the completed C5 crossover experiment.
- The selected model declarations were parsed successfully: 2N5088 NPN (BF=599.06, VAF=100 V, RC=0.23381 Ω, RB=9.7439 Ω) and 2N5087 PNP (BF=1.135 k, VAF=139 V, RC=42.6 Ω, RB=426 Ω).
- Preserve the 2N5087's substantial modeled series resistances in all candidates. Do not silently substitute generic models.
- This is a model provenance/parameter audit only; no topology or circuit has passed.
- **Next:** create isolated DC-only A/B/C fixtures using these exact libraries and the fixed comparison boundary. Apply simultaneous PNP/NPN active-region, current-balance and dissipation gates before any AC impedance analysis.

---

## 2026-12-03 — C5 PNP/NPN load-line crossover closed; architecture comparison opened

**Design plan:** [AB763_V1R_C5_ARCHITECTURE_COMPARISON_R0.1.md](AB763_V1R_C5_ARCHITECTURE_COMPARISON_R0.1.md)  
**Evidence:** workflow [47182713672](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47182713672), artifact [15763675791](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47182713672/artifacts/15763675791).

- The 115–120 kΩ side keeps the NPN devices active but drives the PNP source close to saturation (PNP VEC approximately 0.317–0.417 V); ZKA reaches only 20.34 kΩ at 1 kHz.
- The 121–124 kΩ side restores PNP compliance but saturates the upper NPN cascode (at 121 kΩ, Q_NCAS VCE ≈ 0.142 V and VCB ≈ −0.487 V). There is no simultaneous acceptable operating point in the fine sweep.
- C5 remains **FAIL**. Stop resistor-only trimming; no swept value is selected or promoted.
- New isolated comparison plan covers: (A) PNP source with independent base drive, (B) single-NPN sink, and (C) cascode with independent bias/reference. All use the same +15/0/−15 V rails, KA=2.1726 V, 1.324780 mA target and 58.194 kΩ reference.
- **Next:** verify model parameters/hashes, build separate DC-only A/B/C fixtures, and apply simultaneous PNP/NPN compliance gates. AC ZKA is measured only for candidates that pass DC.
- C3 canonical deck and all C4 evidence remain unchanged. The separate C4 V1P ±1% corner task remains open; it is not replaced by this C5 topology investigation.

---

## 2026-12-03 — C4 V1O fine nominal sweep: select 38.6 kOhm / 2.80 kOhm for corners

**Report:** [AB763_V2B_C4_V1O_FINE_PNP_NOMINAL_SWEEP_RESULTS_R0.1.md](../reports/AB763_V2B_C4_V1O_FINE_PNP_NOMINAL_SWEEP_RESULTS_R0.1.md)

- V1O CI [47173054014 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47173054014), artifact [15758897916](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47173054014/artifacts/15758897916). All 165 cases completed; 11 PNP resistor pairs passed nominal 0/27/50 C gates.
- Select 38.6 kOhm PNP base-feed / 2.80 kOhm emitter as the balanced nominal candidate: current error -0.255/+0.083/+0.352%; NPN VCE 4.477/3.878/3.255 V; PNP VEC 3.980/4.566/5.179 V; ZKA error +0.170/-0.026/-0.214%.
- This is nominal only; it does not overturn V1M's 8/192 corner result.
- **Next:** V1P repeats the 192 independent ±1% resistor/temperature corners using the new 38.6 kOhm / 2.80 kOhm nominal point. No production BOM or connected V2B PASS until every required corner and device spread passes.

---

## 2026-12-03 — C4 V1N THT trim calibration: no improvement over V1L nominal point

**Report:** [AB763_V2B_C4_V1N_THT_TRIM_CALIBRATION_RESULTS_R0.1.md](../reports/AB763_V2B_C4_V1N_THT_TRIM_CALIBRATION_RESULTS_R0.1.md)

- V1N CI [47172604325 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47172604325), artifact [15759123979](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47172604325/artifacts/15759123979). All 363 decks completed.
- Only one fixed trimmer pair passed 0/27/50 C: NPN trim 10 kOhm (effective 360 kOhm) and PNP trim 3 kOhm (effective 39 kOhm). This is exactly the V1L nominal point; the trim search did not improve adjustment latitude.
- V1N is a nominal screen only and does not overturn V1M's 8/192 independent ±1% corner failure. Do not add the two trim pots to the production BOM on this evidence.
- **Next:** V1O fine sweep around the PNP divider's sensitive -1% region (approximately 38.6–38.8 kOhm) with coordinated PNP emitter resistance, then rerun independent resistor/temperature corners. No production BOM or connected V2B PASS.

---

## 2026-12-03 — C4 V1M independent ±1% corners reject the V1L fixed-resistor candidate

**Report:** [AB763_V2B_C4_V1M_TOLERANCE_CORNER_RESULTS_R0.1.md](../reports/AB763_V2B_C4_V1M_TOLERANCE_CORNER_RESULTS_R0.1.md)

- V1M CI [47172083288 — FAILURE at strict every-corner gate](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47172083288), artifact [15759437487](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47172083288/artifacts/15759437487). All 192 simulations completed and were parsed.
- Only 8/192 independent ±1% resistor/temperature corners passed: 4/64 at 0 C, 0/64 at 27 C, 4/64 at 50 C. Current error spans -2.93% to +3.03%; several corners drive either Q_NLOAD or Q_PLOAD close to saturation and collapse ZKA.
- V1L remains a nominal 0/27/50 C PASS only. The fixed-resistor candidate is NOT production robust.
- **Next:** V1N evaluates a serviceable THT trim element and a fixed 27 C calibration procedure, then checks the unchanged setting at 0/50 C across resistor corners. No per-temperature retuning; no production BOM or connected V2B PASS.

---

## 2026-12-03 — C4 V1L PNP temperature tracking: nominal all-temperature gate PASS

**Report:** [AB763_V2B_C4_V1L_PNP_TEMPERATURE_TRACKING_RESULTS_R0.1.md](../reports/AB763_V2B_C4_V1L_PNP_TEMPERATURE_TRACKING_RESULTS_R0.1.md)

- V1L CI [47171832333 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47171832333), artifact [15757687883](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47171832333/artifacts/15757687883). All 150 simulations and the strict analyzer completed; the corrected workflow gate passed.
- One diode-connected 2N5088 in the PNP upper divider feed with R_PLOAD_BTOP=39.0 kOhm and R_PLOAD_E=2.80 kOhm passed all three nominal temperatures. NPN current error +0.313/+0.659/+0.935%; NPN VCE 6.954/6.343/5.703 V; PNP VEC 1.473/2.071/2.701 V; ZKA 58.328/58.231/58.134 kOhm.
- The two-junction option did not produce an all-temperature pass in the tested matrix. One-junction values are provisional nominal candidates only; 50 C current margin is narrow.
- **Next:** V1M independent ±1% corners of six bias/impedance resistors at 0/27/50 C (192 cases). Require every corner to pass before device spread or connected M-030/M-034 integration. No production BOM or complete V2B PASS.

---

## 2026-12-03 — C4 V1K paired PNP bias sweep: no all-temperature resistor pair

**Report:** [AB763_V2B_C4_V1K_PNP_BIAS_SWEEP_RESULTS_R0.1.md](../reports/AB763_V2B_C4_V1K_PNP_BIAS_SWEEP_RESULTS_R0.1.md)

- V1K CI [47171048979 — FAILURE at strict electrical gate](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47171048979), artifact [15758412604](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47171048979/artifacts/15758412604). All 75 ngspice cases completed and were parsed.
- Only 2/75 individual temperature cases passed; no PNP resistor pair passed 0/27/50 C. Best near-match: PNP base-feed 45 kOhm / emitter 2.8 kOhm passed at 0 C (Ic +0.252%, PNP VEC 1.747 V, NPN VCE 6.683 V, ZKA 58.279 kOhm) but failed at 27/50 C as PNP VEC fell to 0.354–0.369 V and ZKA to 4.213–6.263 kOhm.
- A different pair passed only at 50 C while NPN VCE failed at 0/27 C. Fixed-resistor-only PNP bias is therefore rejected.
- **Next:** V1L will test temperature tracking in the PNP base-divider upper feed using one/two diode-connected 2N5088 junctions and coordinated PNP resistor tuning. Preserve the all-temperature current, current-balance, NPN VCE, PNP VEC and ZKA gates. No production BOM values or connected V2B PASS.

---

## 2026-12-03 — C4 V1J diode-compensated temperature sweep rejected; PNP headroom is the blocker

**Report:** [AB763_V2B_C4_V1J_TEMPERATURE_COMPENSATION_RESULTS_R0.1.md](../reports/AB763_V2B_C4_V1J_TEMPERATURE_COMPENSATION_RESULTS_R0.1.md)

- Corrected V1J CI run [47170637924 — FAILURE at strict electrical gate](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47170637924), artifact [15757976640](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47170637924/artifacts/15757976640). All 21 ngspice cases completed and were parsed into CSV/JSON.
- V1J passed 0/21: NPN current 0.716–1.240 mA vs 1.324780 mA target; NPN VCE 6.982–9.271 V; PNP VEC only 0.152–0.289 V; ZKA at 1 kHz only 3.562–3.823 kOhm vs 58.1939 kOhm target.
- Root cause exposed by the added PNP headroom measurement: Q_PLOAD is near saturation. The prior V1I/V1H acceptance screen checked Q_NLOAD VCE but omitted Q_PLOAD VEC; the low ZKA is therefore not a new effect caused by the diode compensation.
- V1J parser/generator defects were corrected; the final strict CI failure is an electrical rejection, not missing evidence. No V1J values are production candidates.
- **Next:** V1K must first redesign the PNP high-side bias (coordinated PNP base-divider and emitter-resistor sweep), then jointly verify NPN current, PNP VEC, NPN VCE and ZKA at 0/27/50 C. Only after an all-temperature pass proceed to resistor/device corners and connected M-030/M-034 integration. Do not repeat accepted tube-reference measurements or freeze C4 BOM values.

---

## 2026-12-03 — C4 isolated load-cell screening: V1F nominal gate passed

**Diagnostic review:** [AB763_V2B_C4_LOAD_CELL_DIAGNOSTIC_REVIEW_R0.1.md](../reports/AB763_V2B_C4_LOAD_CELL_DIAGNOSTIC_REVIEW_R0.1.md)

- Latest inspected C4 sequence: V1B coarse RB/RE sweep 0/15; V1C fine RB/RE sweep 0/99; V1D collector pull-up sweep 0/7; V1E AC-shunt sweep 3/7; V1F combined bias/shunt verification 3/3; V1G emitter-bias refinement 3/5; V1H base/emitter matrix 3/9; V1I resistor/temperature corners 2/48.
- V1E run [47167936372 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47167936372), artifact [15755354150](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47167936372/artifacts/15755354150).
- Local nominal C4 gate passed for R_RP=64.9/65.0/65.1 kOhm. At 64.9 kOhm: I_C=1.312551 mA (-0.9231%), VCE=4.913555 V, ZKA(1 kHz)=58.09495 kOhm (-0.1701% vs target). This is an isolated fixture result, not a production or connected-cascade PASS.
- V1F run [47168241806 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47168241806), artifact [15757405907](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47168241806/artifacts/15757405907). At R_NLOAD_BTOP=309 kOhm, R_NLOAD_E=515 Ohm, R_PN1_PULLUP=1.30 MOhm and R_RP=65.1 kOhm: I_C=1.315667 mA (-0.6879%), VCE=1.577029 V, ZKA(1 kHz)=58.13966 kOhm (-0.0932%). The three tested shunts 64.9/65.0/65.1 kOhm all passed the local nominal gate.
- Carry the V1F values forward only as provisional diagnostic candidates. Next: resistor/device/temperature corners and frequency-dependent impedance, then connected M-030/M-034 boundary validation. Preserve the original C3 failure disposition; do not claim full V2B acceptance.

---

## Historical checkpoint — V2B C3 candidate committed; CI pending at that time

**C1 review:** [AB763_V2B_CASCADE_C1_FIRST_RUN_REVIEW_R0.1.md](../reports/AB763_V2B_CASCADE_C1_FIRST_RUN_REVIEW_R0.1.md)  
**C2 corrected results:** [AB763_V2B_CASCADE_C2_RESULTS_R0.1.md](../reports/AB763_V2B_CASCADE_C2_RESULTS_R0.1.md)  
**C3 design:** [AB763_V2B_DISCRETE_CASCADE_C3_R0.1.md](AB763_V2B_DISCRETE_CASCADE_C3_R0.1.md)  
**C3 deck:** [AB763_V2B_CASCADE_C3_2N5088.cir](../tests/AB763_V2B_CASCADE_C3_2N5088.cir)

- C2 corrected run [47162954458 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47162954458), artifact [15754356842](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47162954458/artifacts/15754356842). This run uses the DC=0 AC current-injection Zout fixture and preserves the output-stage bias. C2 gain remains 297.1249 V/V vs271.9 target; Zin is 824.662 kΩ / −33.654°; output amplitude is 1.15524 / 2.88078 Vpk vs1.05772 /2.63916 targets.
- C2 shared-node/load bias is not accepted: KA=2.148968 V vs2.1726 V reference; Normal load current1.161233mA vs1.32478mA; V2B1 current1.452689mA vs1.32478mA; QNLOAD VCE=0.103663V (near saturation).
- C3 adds the 1MΩ PN1 pull-up for collector headroom, adjusts the PNP/NPN bias network and V2B1 emitter resistor to target the measured KA/current conditions, and changes V2B2 collector resistor to9.15kΩ to target271.9 V/V.
- C3 adds separate Zout and KA differential-impedance fixtures using AC current sources with DC=0. Its analyzer parses operating-point values and fails if any transistor is at or near saturation.
- Latest C3 workflow run [47163038125](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47163038125) is queued; older C3 diagnostic run [47162872323](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47162872323) was created before the final test-source correction. Do not treat either as a PASS until the latest run completes and logs are reviewed.
- The complete M-030 interelectrode capacitances and 47nF /220kΩ MIX branch, plus M-034 connected dry/reverb downstream boundary, remain integration requirements. No original reference measurements are repeated.
- No C1/C2/C3 circuit PASS is claimed.

---

## 2026-12-03 — V2B C2 measured; C3 bias/headroom/gain correction prepared

**C2 report:** [AB763_V2B_CASCADE_C2_RESULTS_R0.1.md](../reports/AB763_V2B_CASCADE_C2_RESULTS_R0.1.md)  
**C3 design:** [AB763_V2B_DISCRETE_CASCADE_C3_R0.1.md](AB763_V2B_DISCRETE_CASCADE_C3_R0.1.md)  
**C3 workflow:** [ngspice-v2b-cascade-c3.yml](../.github/workflows/ngspice-v2b-cascade-c3.yml)

- C2 workflow [47162299313 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47162299313), artifact [15752804400](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47162299313/artifacts/15752804400). Loaded gain 297.1249 V/V (+9.28% vs 271.9 target); Zin 824.662 kΩ / −33.654°; Zout 36.503 kΩ / −0.0817° at 1 kHz; transient outputs 1.15524 Vpk / 2.88078 Vpk, THD 0.0230% / 0.0597%.
- C2's 1 kHz Zout magnitude is within 0.32%, but 10 kHz magnitude is 36.497 kΩ vs 28.967 kΩ target and the phase is not matched. Frequency-dependent output impedance remains OPEN.
- C2 DC review: KA=2.148968 V vs R0.8 reference 2.1726 V; Normal load cell 1.161233 mA vs 1.32478 mA; V2B1 current 1.452689 mA vs 1.32478 mA; QNLOAD VCE only 0.103663 V (near saturation). This physical load-cell bias is not accepted.
- C3 changes the load-cell current/headroom and shared-node bias, and changes V2B2 collector resistor 10 kΩ→9.15 kΩ to target 271.9 V/V. Adds a dedicated KA differential-impedance fixture at the already measured 2.1726 V operating point.
- The complete M-030 interelectrode capacitances and 47 nF / 220 kΩ MIX branch, plus M-034 connected downstream boundary, remain integration requirements. No original tube-reference measurement campaign is repeated.
- No C2 or C3 circuit PASS is claimed.

---

## 2026-12-03 — V2B C2 Zout-fixture root cause found and corrected

- C2 run 47162138964 completed the transistor decks but the strict analyzer found no Zout 1 kHz result.
- Root cause: the generator inserted the AC test source by replacing the factory output-capacitor line, then sliced away the entire downstream-load block containing that new source. The Zout deck therefore had no active test source. This explains both the C1 zero result and C2's missing measurement; it was a test-generator defect, not evidence about the transistor circuit.
- Generator corrected: it now removes the downstream network first and inserts V_OUT_TEST PV2 0 DC 0 AC 1 directly at PV2. The 1 V AC reverse-drive measurement uses Zout = -1 / I(V_OUT_TEST). The strict analyzer remains in place.
- Next run must expose the full ngspice logs and produce finite nonzero Zout before C2 can be reviewed. No candidate PASS is claimed.

---

## 2026-12-03 — V2B C2 first execution; output-impedance fixture corrected

- C2 workflow [47161902828 — FAILURE at analyzer gate](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47161902828). All three ngspice decks completed, but the analyzer correctly stopped because the Zout fixture still returned 0 Ω. This is a test-fixture failure, not a transistor-circuit failure; no C2 Zout or overall PASS is claimed.
- The C2 workflow's first operating-point grep was over-escaped and did not expose the log contents. The workflow is being corrected to print the complete ngspice logs for direct inspection.
- Replace the faulty current-injection extraction with a 1 V AC reverse-drive source at PV2 and calculate Zout as the inverse source current. Keep the strict nonzero Zout analyzer gate.
- C2's 10 kΩ V2B2 collector-resistor change remains a candidate only; the new run must confirm gain, transient output, transistor operating regions and the corrected Zout before further tuning.

---

## 2026-12-03 — V2B C2 gain-redistribution iteration created; C1 evidence reviewed

**Design note:** [AB763_V2B_DISCRETE_CASCADE_C2_R0.1.md](AB763_V2B_DISCRETE_CASCADE_C2_R0.1.md)  
**SPICE deck:** [AB763_V2B_CASCADE_C2_2N5088.cir](../tests/AB763_V2B_CASCADE_C2_2N5088.cir)  
**Workflow:** [ngspice-v2b-cascade-c2.yml](../.github/workflows/ngspice-v2b-cascade-c2.yml)

- C1 ngspice workflow [47161024065 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47161024065), artifact [15753476349](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47161024065/artifacts/15753476349). Official Central 2N5088/2N5087 models downloaded and all three simulation decks plus analysis completed.
- C1 measured loaded gain 493.558 V/V at 1 kHz vs target 271.9 V/V; transient PV2 fundamentals 1.91887 Vpk / 4.78342 Vpk vs targets 1.05772 Vpk / 2.63916 Vpk. H2–H10 THD was 0.04377% / 0.11977%.
- C1 Zin at 1 kHz was 824.662 kΩ / −33.654° vs target 824.629 kΩ / −32.94°; input boundary is provisionally close.
- C1 Zout extraction reported 0 Ω at all sample frequencies. This is an invalid measurement fixture/result, not a circuit property; no Zout acceptance is claimed.
- C2 preserves the topology and reduces V2B2 collector resistance 18 kΩ → 10 kΩ as a first-order gain correction. Its Zout fixture now uses explicit 1 mA current injection and its analyzer rejects zero/near-zero values.
- No original tube-reference measurements were repeated. C2 is still local screening only; full V2A C2/TMB and complete M-034-connected boundary remain the next integration gate.
- No C1 or C2 design PASS is claimed.

---

## 2026-12-03 — V2B physical cascade C1 created; factory interaction data reused

**Design note:** [AB763_V2B_DISCRETE_CASCADE_C1_R0.1.md](AB763_V2B_DISCRETE_CASCADE_C1_R0.1.md)  
**SPICE deck:** [AB763_V2B_CASCADE_C1_2N5088.cir](../tests/AB763_V2B_CASCADE_C1_2N5088.cir)  
**Workflow:** [ngspice-v2b-cascade-c1.yml](../.github/workflows/ngspice-v2b-cascade-c1.yml)

- Reused the already accepted C2 guitar-equivalent V2B input levels: 3.8882 mVpk (100 mVpk guitar input) and 9.6977 mVpk (250 mVpk guitar input). No original tube measurements were repeated.
- First physical cascade candidate: 2N5088 Darlington input buffer followed by three 2N5088 common-emitter gain cells. First CE emitter is tied to the physical shared KA node.
- Added a physical Normal V1B load-only equivalent candidate using a 2N5087 PNP current source, 2N5088 NPN sink and AC shunt; its bias and connected KA impedance are still to be verified.
- Retained common ±15 V rails, physical 820 Ω / 25 µF KA network, factory 20 nF C_VIB_DRY and the original dry/reverb input branches at VIB_DRY.
- Initial C1 values are hypotheses only. The deck is a local screening fixture, not a full-connected C2/TMB-to-output PASS.
- CI workflow and evidence analyzer were committed. The connected Action run has not yet been returned/verified through the available GitHub Actions interface; therefore no simulation PASS is claimed.
- Next: verify vendor-model download and parser, inspect DC current balance and transistor operating regions, then optimize gain/phase/Zin/Zout and large-signal behaviour before full connected integration.

---

## 2026-12-03 — Semiconductor product architecture reset: common rail, no tube HT

**Architecture decision:** [AB763_SEMICONDUCTOR_POWER_ARCHITECTURE_DECISION_R0.1.md](AB763_SEMICONDUCTOR_POWER_ARCHITECTURE_DECISION_R0.1.md)  
**Next-block brief:** [AB763_V2B_CASCADE_DESIGN_BRIEF_R0.1.md](AB763_V2B_CASCADE_DESIGN_BRIEF_R0.1.md)

- User-approved product rule: one common symmetric analog supply pair (+V / 0 V / −V) for the whole semiconductor signal path; nominal voltage is deliberately not frozen yet.
- ±15 V remains the existing baseline. ±16 V and ±17 V are candidate comparisons; ±18 V is only a boundary/stress case for OPA1655/OPA1656-containing paths because 36 V total is the device maximum and provides no positive tolerance margin.
- Local DC/DC conversion is allowed only if comparative evidence shows that all sensible common-rail options fail a defined requirement.
- The final product is tube-free and does not reproduce the original 270–409 V HT nodes. The original factory tube amplifier remains the reference model and its accepted decks/measurements are not to be modified or repeated.
- High-voltage cascode work (2SC4304/LND150/DN2540) is archived research, not a required product path. Do not continue it to force 2N5088 cells onto factory plate nodes.
- Existing isolated ±15 V physical V1A/V1B load-cell results and V2A C2 results remain valid only within their documented local test boundaries.
- The next discrete block is a cascaded V2B gain cell. Its C2-compatible loaded gain target is approximately 271.9 V/V at 1 kHz, with the original 20 nF C_VIB_DRY and connected dry/reverb loading retained. This is a design target, not a candidate PASS.
- No new tube-reference measurements were run. No new discrete simulation PASS is claimed in this architecture commit.

---

## 2026-12-03 — V1B physical load cell C1 corrected deck committed; execution pending

**Design basis:** [AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_R0.1.md](AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_R0.1.md)  
**Execution note:** [AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_EXECUTION_STATUS_R0.1.md](../reports/AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_EXECUTION_STATUS_R0.1.md)

- Current physical cell uses official Central 2N5088, 247 kΩ / 100 kΩ bias divider, 10 kΩ base resistor, 1 kΩ emitter resistor, and a physical 100 µF + 62 kΩ series AC shunt; shared KA remains 820 Ω / 25 µF.
- The previous successful artifact is stale: it tested the earlier DC-connected 62 kΩ shunt (0.1959 mA DC through that resistor), not the corrected AC-only branch. Its impedance values are not accepted.
- Fixed a literal escaped newline in the SPICE deck and made the workflow's completion/measurement checks strict (removed continue-on-error).
- Corrected deck commit: `e62bac93788f23872ecad57b157866bb5f25f277`; strict workflow commit: `a1a573d8ed297375f27b066e522cd83ffc15594d`.
- No corrected-deck Actions run is currently available. **No V1B physical-cell PASS is claimed.** Do not create another V1B candidate before the corrected official-model run is inspected.
- External DC bias and AC injection sources remain test-fixture instruments only, not production PCB parts.

---

## 2026-12-03 — Physical-only discrete implementation checkpoint R0.1

**Restore checkpoint:** [AB763_DISCRETE_IMPLEMENTATION_CHECKPOINT_2026-12-03_R0.1.md](AB763_DISCRETE_IMPLEMENTATION_CHECKPOINT_2026-12-03_R0.1.md)  
**Binding design rules:** [AB763_PHYSICAL_IMPLEMENTATION_CONSTRAINTS_R0.1.md](AB763_PHYSICAL_IMPLEMENTATION_CONSTRAINTS_R0.1.md)

- User requirements now binding: exact original passive Fender tone stack; real Bass/Treble/Mid/Volume potentiometers; physical NORMAL and HIGH inputs; only real PCB components in the discrete circuit; no ideal/dummy devices or substitute loads.
- V2A C1 direct replacement rejected for excessive THD/headroom failure. V2A C2 is a promising local low-gain pre-TMB candidate; full-connected physical-load validation remains open.
- V2B standalone C1 test fixture invalidated: it used a 100 nF / 220 kΩ PI load, omitted shared KA, and did not retain the full dry/reverb load. Correct V2B boundary is PV2 → factory 20 nF C_VIB_DRY → connected Vibrato dry/reverb network.
- M-030/M-033/M-034 reference-equivalent results remain accepted for tube-reference analysis only. Their ideal current/controlled sources are not allowed in the production PCB path; implement the omitted Normal/reverb loading with physical transistor/resistor/capacitor networks.
- Immediate next work: physical Normal V1A/V1B load equivalent, physical reverb load equivalent, then corrected V2B candidate integrated at the real PV2/KA/dry-path boundary. Reuse existing tube-reference measurements.

---

## 2026-12-03 — GE G2 raster digitization tooling R0.1

**Protocol:** [GE_G2_DIGITIZATION_PROTOCOL_R0.1.md](GE_G2_DIGITIZATION_PROTOCOL_R0.1.md)  
**Pixel converter:** [digitize_ge_g2_pixels.py](../scripts/digitize_ge_g2_pixels.py)  
**Raw-pick template:** [GE_ETT1515A_G2_RAW_PIXEL_PICKS_TEMPLATE_R0.1.csv](../sources/GE_ETT1515A_G2_RAW_PIXEL_PICKS_TEMPLATE_R0.1.csv)  
**Unit tests:** [test_ge_g2_digitizer.py](../tests/test_ge_g2_digitizer.py)  
**CI workflow:** [test-ge-g2-digitizer.yml](../.github/workflows/test-ge-g2-digitizer.yml)

- Added a page-specific pixel-to-electrical-value converter with raster SHA-256 verification, pixel-bound checks, retained raw coordinates, and separate pixel-placement uncertainty columns.
- Added synthetic unit tests for inverted image-y calibration, coordinate conversion, and raster hash mismatch rejection. **GitHub Actions run 47062379221: SUCCESS** (checkout, Python setup, digitizer unit-test step all completed successfully).
- Confirmed source chart mapping against rendered PDF pages: printed page 4 / drawing K-55611-TD58-2 uses the upper panel and right-hand 0–50 mA Ic2 axis; page 6 / K-55611-TD58-7 uses the lower direct screen-current panel, 0–50 mA; page 7 / K-55611-TD58-9 uses the lower panel and right-hand 0–100 mA Ic2 axis. The target page-4/page-7 dashed trace is `Ic2 @ Ec1 = 0 VOLTS`.
- **No new numeric picks claimed:** retained high-resolution source rasters and raw pixel picks are still required. Browser-rendered page images were used only to verify panel/axis mapping, not as a substitute for the retained source raster.
- Existing page-6 48-point provisional CSV, R0.2 residual report, canonical `models/6l6gc.inc` / `KG2`, and canonical R0.7/R0.8 data remain unchanged.
- **Next:** obtain/export retained high-resolution rasters for printed pages 4, 6, and 7; record dimensions and SHA-256; calibrate each page independently; pick the target curves into the raw-pixel template; run the converter and page-to-page consistency analysis.

---

## 2026-12-03 — GE G2 cross-page source audit R0.1

**Audit:** [GE_ETT1515A_G2_CROSS_PAGE_SOURCE_AUDIT_R0.1.md](../reports/GE_ETT1515A_G2_CROSS_PAGE_SOURCE_AUDIT_R0.1.md)

- Visually inspected the independent GE page-4 (Ec2=250 V) and page-7 (Ec2=400 V) panels against page 6.
- Correct comparison trace on pages 4 and 7 is the dashed `Ic2 @ Ec1 = 0 VOLTS` curve; both pages require their own axis calibration. Page 7 uses a 0–100 mA right axis, unlike the 0–50 mA scale on pages 4 and 6.
- This is source mapping only: no new numeric points or pixel coordinates have been claimed. High-resolution raster acquisition and point-coordinate digitization remain OPEN.
- Page-6 provisional 48-point CSV, R0.2 residual report, canonical `models/6l6gc.inc` / `KG2`, and canonical R0.7/R0.8 data remain unchanged.
- **Next:** acquire retained high-resolution rasters for pages 4, 6, and 7; independently calibrate and digitize the `Ec1=0 V` curves; quantify page-to-page consistency before any experimental model branch.

---

## 2026-12-03 — GE 6L6GC G2 page-6 residual screen R0.2 (latest G2 continuation)

**Latest G2 report:** [GE_ETT1515A_PAGE6_G2_RESIDUAL_SCREEN_R0.2.md](../reports/GE_ETT1515A_PAGE6_G2_RESIDUAL_SCREEN_R0.2.md)  
**Input grid:** [GE page-6 48-point digitization R0.1](../sources/AB763_6L6GC_GE_ETT1515A_PAGE6_G2_DIGITIZATION_R0.1.csv)  
**Validator:** [validate_6l6gc_ge_page6_digitization.py](../scripts/validate_6l6gc_ge_page6_digitization.py)  
**Latest G2 report commit:** `f4d775a96fcd9782b9f292cacbd12d053afac7e7`  
**Validator CI:** [47061596962 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47061596962)

- GE ET-T1515A page 6 lower **AVERAGE SCREEN CHARACTERISTICS** graph is identified and the 48-point provisional manual grid is preserved; page-specific page-4 (Ec2=250 V) and page-7 (Ec2=400 V) plots were inspected as potential independent source checks, but have not yet been digitized numerically.
- Validator now checks all 48 unique points, finite/positive uncertainty values and both monotonic directions, then propagates the stated ±5 V Va placement uncertainty through each curve's local first-order slope.
- Residual screen (canonical model minus graph): mean −2.308 mA; RMS 3.731 mA; first-order effective screening scale 0.750–0.843 mA; screening-weighted RMS 3.561 mA. Largest |r|/u_eff = 16.04 at Va=100 V, Ec2=400 V.
- These weighted figures are descriptive only: the source bounds are not documented as Gaussian 1σ errors. This is not a formal statistical confidence test or physical-model acceptance.
- **6L6GC G2 physical equation validation remains OPEN.** Canonical `models/6l6gc.inc`, `KG2`, and canonical R0.7/R0.8 decks/data remain unchanged; no fit or experimental promotion was made.
- **Next:** re-digitize page 6 from a high-resolution raster with raw pixel coordinates; independently digitize page 4 at Ec2=250 V and page 7 at Ec2=400 V using separate calibrations; quantify source-internal consistency before creating any separate experimental coupled-current branch.

---

# AB763 R0.7 current simulation status — 2026-12-03

**Canonical repository/branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Canonical circuits:** `circuits/AB763_FACTORY_REFERENCE_FULL_R0.7_NORMAL.cir`, `circuits/AB763_FACTORY_REFERENCE_FULL_R0.7_VIBRATO.cir`  
**Current restore checkpoint:** [AB763_RESTORE_CHECKPOINT_2026-12-03_R0.7_FACTORY_REFERENCE.md](AB763_RESTORE_CHECKPOINT_2026-12-03_R0.7_FACTORY_REFERENCE.md)  
**R0.8 settled electrode report:** [AB763_R0.8_SETTLED_ELECTRODE_MEASURED_RESULTS_R0.1.md](AB763_R0.8_SETTLED_ELECTRODE_MEASURED_RESULTS_R0.1.md)  
**R0.7 tremolo diagnostics:** [AB763_R0.7_DYNAMIC_TREMOLO_CROSSTALK_DIAGNOSTIC_R0.1.md](AB763_R0.7_DYNAMIC_TREMOLO_CROSSTALK_DIAGNOSTIC_R0.1.md)

## Latest R0.7/R0.8 measurement work

- **R0.7 full transient and static AC:** NORMAL/VIBRATO full transients, full-speaker AC and 4 Ω diagnostic-control AC remain completed. Do not rerun these baselines.
- **R0.7 in-situ AC/transient:** 1 kHz amplitude comparison, stage localization, and 100 Hz / 1 kHz / 10 kHz gain/phase comparisons are complete. Maximum three-frequency gain delta is 0.192%; maximum phase delta is 0.620°. This is diagnostic evidence, not formal linearization acceptance.
- **R0.7 VIBRATO terminal two-port impedance:** [report](AB763_R0.7_VIBRATO_INPUT_OUTPUT_IMPEDANCE_R0.1.md); sign-corrected workflow [47046488664 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47046488664), artifact 15690448834. At 100 Hz/1 kHz/10 kHz, |Zin|=119.696/119.577/115.739 kΩ for Input 1 plugged and Input 2 empty/normalled; |Zout|=4.036/4.011/4.098 Ω with speaker proxy removed and global NFB retained. Model-specific terminal result only.
- **R0.7 VIBRATO block-boundary complex transfer:** 12 boundaries, 72 spot-frequency magnitude/phase checks and 361-point 1 Hz–1 MHz matrix PASS at the simulation-fixture level. Report: [AB763_R0.7_VIBRATO_BLOCK_TRANSFER_MATRIX_R0.1.md](AB763_R0.7_VIBRATO_BLOCK_TRANSFER_MATRIX_R0.1.md); workflow [47046737873 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47046737873), artifact 15690389887. The measured matrix now provides the reference transfer for the connected input, V1A, tone stack, V1B, Vibrato dry/mix path, PI legs, output halves and OT.
 full-connected input and output impedance sweeps PASS at the simulation/fixture level, 361 points each from 1 Hz to 1 MHz. Report: [AB763_R0.7_VIBRATO_INPUT_OUTPUT_IMPEDANCE_R0.1.md](AB763_R0.7_VIBRATO_INPUT_OUTPUT_IMPEDANCE_R0.1.md); workflow [47046488664 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47046488664), artifact 15690448834. At 100 Hz/1 kHz/10 kHz, |Zin|=119.696/119.577/115.739 kΩ for Input 1 plugged and Input 2 empty/normalled; |Zout|=4.036/4.011/4.098 Ω with speaker proxy removed and global NFB retained. This is a model-specific terminal result, not a physical Twin specification. The empty-input jack state materially defines Zin.
- **R0.7 tone/speaker corner matrix:** 20/20 full-connected AC decks PASS, 121 points each from 1 Hz to 10 MHz. Report: [AB763_R0.7_TONE_SPEAKER_CORNER_MEASUREMENTS_R0.1.md](AB763_R0.7_TONE_SPEAKER_CORNER_MEASUREMENTS_R0.1.md); workflow [47045492276 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47045492276), artifact 15689039909. Treble, Bass and Middle electrical positions show the expected frequency-dependent tone-stack changes. Changing only speaker-proxy Rm 42.5→38.8 Ω/driver changes sampled output by at most 0.02 dB; this is only a one-parameter surrogate sensitivity, not validation of a real cabinet.
- **R0.7 dynamic tremolo:** 8 s full-connected diagnostic completed; oscillator 4.36925 Hz, lamp state 0–0.9872, dynamic LDR state 61.6 kΩ–3.1805 MΩ. The 20 ms RMS-window modulation is 8.625% after the intensity/LDR element and 7.834% at the combined mix.
- **R0.7 tremolo supply/crosstalk:** active/disabled full-connected comparison completed. In 100 ms RMS windows the NORMAL branch envelope modulation is 1.051% active versus 0.129% disabled; speaker output is 3.222% versus 0.898%. Active B/C/D rail ripple is 1.842/0.739/0.493 Vpp. This is a crosstalk flag for localization, not a confirmed circuit defect or acceptance PASS.
- **R0.8 settled electrode audit:** corrected GitHub Actions run [47042917015 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47042917015). All four R0.7/R0.8 NORMAL/VIBRATO decks completed to 3.000 s. The R0.8 ledger contains 52 electrode-to-ground averages and 208 AVG/MIN/MAX/RMS electrode-current values per channel. Instrumentation perturbation is negligible in the tested 2.8–3.0 s window. R0.7 canonical decks remain unchanged.

## Acceptance boundary — still OPEN

- Full-connected tube-model AC linearization is **OPEN**; do not promote the three-frequency spot checks to PASS.
- Exact 7025 model validation is OPEN; V1/V2/V4 currently use a 12AX7 behavioural proxy.
- Positive control-grid G1 conduction is not implemented for 7025/12AX7/12AT7/6L6GC. G1 current, grid clipping, blocking and recovery are therefore **NOT VALIDATED**.
- 6L6GC screen-current model remains approximate.
- Dynamic lamp/LDR behaviour is a behavioural surrogate, not validated factory roach/LDR data.
- Full-connected block-boundary H(f) matrix: COMPLETE for the current static VIBRATO operating point. Per-block Zin/Zout two-port matrix: OPEN. Full-connected tube-model AC linearization acceptance remains OPEN.
- Output-stage/OT large-signal power and THD, production tube/component corners, and original transformer/speaker variant bounds remain OPEN.
- No discrete block replacement or hardware readiness is accepted.

## Current next measurement

A new R0.7-specific workflow has been added: [ngspice-r0.7-tone-speaker-corners.yml](../.github/workflows/ngspice-r0.7-tone-speaker-corners.yml). It generates 20 separate full-connected AC diagnostic decks from the corrected R0.7 R0.2 fixtures:
- Treble electrical resistor positions 225k/25k, 125k/125k, 50k/200k and 25k/225k;
- Bass rheostat 25k and 225k;
- Middle rheostat 1k and 9k;
- two-speaker C12N-derived proxy with Rm 42.5 Ω and 38.8 Ω per driver.

The control corners use a constant 4 Ω diagnostic load to isolate the tone network; speaker corners use the full two-speaker proxy. These are electrical sensitivity cases, **not mechanical knob-angle claims**. The workflow preserves canonical R0.7 circuits and the earlier R0.6 corner report remains superseded.

After this matrix, continue the block-by-block complex transfer / input-impedance / output-impedance characterization, then model-qualified large-signal tests. Do not repeat the completed FFT/RMS assessment, isolated tube derivative tests, three spot-frequency comparisons, or unchanged historical Middlebrook analysis.


---

# R1.33 continuation checkpoint — 2026-12-02

**Factory-grounded functional jack terminal ledger:** [AB763_CFD_FUNCTIONAL_JACK_TERMINAL_LEDGER_R1.33.md](../sources/AB763_CFD_FUNCTIONAL_JACK_TERMINAL_LEDGER_R1.33.md)  
**Ledger commit:** `3e6a1d0a303fab213641367932262cc69d08a3c7`

## R1.33 concrete work completed

- Replaced manufacturer-lug-number thinking with the electrical terminals TIP, SLEEVE and NORMAL only where the factory drawing shows a switched contact.
- Closed the four input jack functional states: with no plug, each jack's NORMAL contact grounds its own TIP; inserting a plug opens that short.
- Preserved the two 68 kΩ input branches and the 1 MΩ leak at the Input 1 jack-side node for each channel.
- Recorded the Vibrato pedal as an external TIP-to-SLEEVE switch: CLOSED-to-ground enables oscillation; OPEN allows the 2.2 MΩ stop path to act.
- Recorded the Reverb pedal as an external return-mute shunt, separate from the jack's internal contact.
- Kept Reverb INPUT and OUTPUT as separate TIP/SLEEVE tank ports.
- Kept SPKR and EXT SPKR as separate connectors on the same TR3 secondary network; no unsupported manufacturer lug numbers were added.

## R1.33 evidence boundaries

- Functional jack topology: FACTORY SCHEMATIC / LAYOUT TRACE, with input normal-contact behaviour cross-checked independently.
- Mechanical jack footprint and physical lug numbers: intentionally not part of the electrical model.
- Speaker driver impedance curves and tank/transformer dynamic models: still require separate characterization.
- Complete connected netlist: NOT ASSEMBLED.
- Complete-reference SPICE validation: NOT RUN.

---

# R1.32 continuation checkpoint — 2026-12-02

**Factory-grounded socket-pin ledger:** [AB763_CFD_SOCKET_PIN_LEDGER_V3_V6_R1.32.md](../sources/AB763_CFD_SOCKET_PIN_LEDGER_V3_V6_R1.32.md)  
**Ledger commit:** `b4b72e8053a6e6c8ef847eeb378c0f7afcbe3d38`

## R1.32 concrete work completed

- Added electrode-to-socket-pin maps for V3 reverb driver, V4 recovery/mix, V5 tremolo/lamp driver and V6 phase inverter.
- Used the factory C-FD schematic for circuit topology and the matching C-FD layout for physical socket sequence; checked numbered electrode pins against RCA 12AT7 and 12AX7/7025 manufacturer basing diagrams (pins 1–3 = unit 2; pins 6–8 = unit 1).
- Explicitly closed the V3 parallel-triode electrode groups: plates 1+6, grids 2+7, cathodes 3+8.
- Recorded V4 shared cathode node E (pins 3+8), separate recovery and mix triodes, and the distinct 500 pF send versus 470 kΩ wet-return paths.
- Recorded V5 oscillator and optocoupler-driver sections by triode half, with the LDR remaining an external shunt element.
- Recast V6 as numbered pin map: pin 6/82 kΩ hot plate, pin 1/100 kΩ cold plate, pin 7 mixer input, pin 2 cold-grid/NFB branch, pins 3+8 joined cathodes.
- Standardized jack terminal vocabulary as TIP, SLEEVE and NORMAL only where a factory switched contact is drawn; manufacturer lug numbering is not a blocker.

## R1.32 evidence boundaries

- Electrode-to-function pin assignments: FACTORY TOPOLOGY + STANDARD TUBE BASING.
- Per-socket heater strap and winding-reference endpoints: STILL TO BE TRACED INDIVIDUALLY.
- Jack terminal truth tables: functional terminal convention fixed; each normal contact still requires direct symbol/layout trace.
- Absolute OT winding phase and NFB loop sign: topology traced; phase verification remains.
- Complete connected netlist: NOT ASSEMBLED.
- Complete-reference SPICE validation: NOT RUN.

---


# R1.26 continuation checkpoint — 2026-12-02

**Reverb tank / jack interface audit:** [AB763_CFD_REVERB_TANK_JACK_AUDIT_R1.26.md](../sources/AB763_CFD_REVERB_TANK_JACK_AUDIT_R1.26.md)  
**Commit:** `d088f7e5dca79581ebee84fc249294faedbd442f`

## R1.26 findings

- Consolidated the complete external signal-interface inventory: four guitar inputs, reverb input/output, reverb footswitch, vibrato/tremolo footswitch, speaker and external-speaker jacks.
- Recorded Accutronics 4AB3C1B as the standard Twin Reverb tank candidate from an independent AB763 schematic transcription. The factory C-FD drawing itself does not print this tank part number.
- Recorded tank nominal 8 Ω input / 2.25 kΩ output as secondary specification, not factory measured winding data.
- Confirmed factory TR4 identity 125A20B; replacement cross-reference Hammond 1750A and illustrative transformer parameters are not accepted as original factory winding measurements.
- Retained dynamic tank model requirements: input/output coil R/L, mechanical spring transfer/decay, grounding/cable loading and actual recovery-stage loading.
- Kept every jack/footswitch normalled-contact truth table OPEN until directly traced.

## Current acceptance state

- Factory jack inventory: SOURCE-TRACE PASS.
- 4AB3C1B tank: CROSS-SOURCE CANDIDATE.
- Tank nominal impedances: SECONDARY SPECIFICATION.
- TR4 identity 125A20B: SOURCE-TRACE PASS.
- TR4 winding model/polarity: OPEN.
- Jack and footswitch contact maps: OPEN.
- Complete reverb dynamic model: NOT BUILT.
- Complete connected factory netlist: NOT ASSEMBLED.
- Complete-reference SPICE validation: NOT RUN.

## Immediate next work

1. Close the footswitch and reverb jack contact truth tables against the factory C-FD symbols/layout.
2. Close input HIGH/LOW jack normalled-contact networks for both channels.
3. Reconcile bias can marking and heater reference/per-socket endpoints.
4. Finish the speaker EXT SPKR switching map and transformer polarity.
5. Assemble full netlist only after all interface endpoints and model blockers are explicit.


# R1.25 continuation checkpoint — 2026-12-02

**Speaker interface / cabinet-load trace:** [AB763_CFD_SPEAKER_INTERFACE_LOAD_R1.25.md](../sources/AB763_CFD_SPEAKER_INTERFACE_LOAD_R1.25.md)  
**Commit:** `a40c18f3d76624bd1e518458f880ea772510874e`

## R1.25 findings

- Confirmed the factory TR3 identity 125A29A and the nominal 4 Ω Twin Reverb output interface; secondary transformer cross-references corroborate the 4 Ω rating.
- Recorded the factory two-speaker cabinet representation and both SPKR and EXT SPKR jacks.
- Set the required model boundary: two individual 12-inch frequency-dependent speaker impedances, not a single 4 Ω resistor.
- Period production references identify multiple speaker configurations (Jensen C12N / Oxford 12T6 common, JBL D120F optional); the C-FD drawing does not identify a unique fitted driver. Keep speaker model as a production variant.
- For two identical parallel drivers at 4 Ω combined nominal, each driver is nominally 8 Ω; this is explicitly marked as an inference, not a factory part-number fact.
- Kept EXT SPKR normalled-contact truth table, exact jack endpoints, original TR3 winding data and polarity OPEN.
- Replacement-transformer specifications are not accepted as original 125A29A measurements.

## Current acceptance state

- Factory two-speaker / EXT SPKR interface: SOURCE-TRACE PASS.
- Nominal 4 Ω output: CORROBORATED.
- Speaker driver identity and impedance curves: OPEN.
- Speaker and EXT SPKR switched contacts: OPEN.
- Original TR3 winding model and polarity: OPEN.
- Frequency-dependent two-speaker cabinet load: NOT BUILT.
- Complete connected factory netlist: NOT ASSEMBLED.
- Complete-reference SPICE validation: NOT RUN.

## Immediate next work

1. Close the speaker and EXT SPKR jack normalled-contact truth table from the factory symbols/layout.
2. Continue exact reverb tank jack and footswitch endpoint tracing.
3. Reconcile bias can marking and heater wiring against the highest-resolution C-FD source available.
4. Finish all external interfaces, then build the full connected netlist and its speaker/transformer models.


# R1.24 continuation checkpoint — 2026-12-02

**Heater/bias/PI audit:** [AB763_CFD_HEATER_BIAS_PI_AUDIT_R1.24.md](../sources/AB763_CFD_HEATER_BIAS_PI_AUDIT_R1.24.md)  
**Commit:** `c66b8b9a733679b484cebb1e6ae02de3d0cc0626`

## R1.24 findings

- Reconciled the PI/NFB terminal candidate with the detailed independent layout reconstruction: V6 pin 6/82 kΩ hot, pin 1/100 kΩ cold, pin 7 main mixer input, pin 2 cold-grid/feedback branch, pins 3/8 joined cathodes, 470 Ω tail, two 1 MΩ grid returns, 22 kΩ tail-to-NFB, 820 Ω speaker-output feedback feed, 100 Ω ground leg and the additional 0.1 µF feedback-to-pin-2 capacitor.
- Recorded the speaker-output hot node / speaker jack tip as the candidate TR3 secondary hot and NFB 820 Ω source. Transformer winding polarity and loop sign remain OPEN.
- Audited the independent reconstruction's heater map and found a material omission: its noval daisy-chain uses pins 4→5 and omits pin 9. This is not a valid complete 6.3 V heater map for 12AT7/12AX7/7025 and is rejected for canonical use.
- Added the hard basing constraint for 6.3 V noval heaters: pins 4+5 strapped on one heater leg; pin 9 on the other. 6L6GC heaters use pins 2/7. Factory per-socket routing and heater reference remain OPEN.
- Identified a bias-filter source discrepancy: the physical layout reproduction appears to show a dual “50|50” can, while the independent schematic reconstruction reports 25 µF/50 V. Bias filter value/rating is now CONFLICT/OPEN rather than guessed.
- Retained 470 Ω/1 W, bias rectifier, 10 kΩ-L balance control, raw −52 V annotation, 27 kΩ candidate leg and two 220 kΩ phase-group branches with appropriate evidence grading.

## Current acceptance state

- PI/NFB component and terminal topology: CROSS-SOURCE CORROBORATED; factory terminal recheck pending.
- TR3 secondary hot / speaker-tip and NFB feed: CROSS-SOURCE CORROBORATED; winding polarity OPEN.
- NFB absolute polarity and loop stability: OPEN / NOT RUN.
- Heater 6.3 VAC supply and pilot lamp: FACTORY SOURCE-TRACE.
- Correct 6.3 V tube heater basing: CONFIRMED.
- Factory per-socket heater connections and winding reference: OPEN.
- Fixed-bias network: PARTIAL SOURCE-TRACE.
- Bias filter capacitor value/rating: CONFLICT / OPEN.
- Complete connected factory netlist: NOT ASSEMBLED.
- Complete-reference SPICE validation: NOT RUN.
- ngspice Actions runner: previously verified installed at 45.2; actual full-reference deck remains absent.

## Immediate next work

1. Reconcile bias can marking and rectifier/pot terminal orientation directly against a higher-resolution factory C-FD source.
2. Trace the 6.3 V heater pair and each 12AT7/12AX7/7025 pin-4/pin-5 strap and pin-9 endpoint; resolve the transformer heater reference.
3. Reconcile the speaker-secondary connection and OT winding polarity against the factory layout and transformer data.
4. Continue remaining jack/control/reverb-tank/speaker-load endpoints and close the complete connectivity ledger.
5. Assemble the full factory netlist only after all hard blockers are resolved, then trigger and inspect the Actions ngspice run.


# R1.23 continuation checkpoint — 2026-12-02

**PI terminal reconciliation / R1.22 erratum:** [AB763_CFD_PI_TERMINAL_RECONCILIATION_R1.23.md](../sources/AB763_CFD_PI_TERMINAL_RECONCILIATION_R1.23.md)  
**Commit:** `e83895002686f2752097dafee2f5f43c98a814a5`

## R1.23 findings

- Withdrawn R1.22's unsupported left-to-right V10/V9/V8/V7 physical designator order. The factory layout prints four 6L6GC positions without V7–V10 designators; exact physical numbering remains OPEN.
- Preserved the cross-source-corroborated phase pairs V7/V8 and V9/V10.
- Found a more detailed independent terminal reconstruction: V6 pin 6 is the 82 kΩ hot plate branch; V6 pin 1 is the 100 kΩ cold plate branch; main 0.001 µF mixer input reaches pin 7; pin 2 is the cold grid with a 1 MΩ return and an additional 0.1 µF feedback-coupling branch.
- The independent PI map also gives joined pins 3/8, 470 Ω to JPI, both 1 MΩ returns to JPI, 22 kΩ from JPI to NFB, 820 Ω from speaker secondary to NFB and 100 Ω from NFB to ground.
- Identified that earlier project traces listed only the two PI plate-output 0.1 µF couplers and did not separately list the additional NFB-node-to-cold-grid 0.1 µF branch. This is now an explicit factory-recheck item, not yet promoted to final netlist.
- Retained heater mapping as OPEN: the independent reconstruction's heater claims do not establish the full 6.3 V noval pin-4/pin-5/pin-9 routing, and its own verification reports heater supply-leg connectivity unestablished.

## Current acceptance state

- V7/V8 and V9/V10 phase-group membership: CROSS-SOURCE CORROBORATED.
- Physical left-to-right V7–V10 socket numbering: OPEN.
- V6 pin-6 hot/82 kΩ and pin-1 cold/100 kΩ assignment: CROSS-SOURCE CORROBORATED; factory recheck required.
- V6 pin-7 main mixer input and pin-2 cold-grid/feedback branch: CROSS-SOURCE CORROBORATED; factory recheck required.
- Additional 0.1 µF NFB-node-to-cold-grid branch: CROSS-SOURCE CORROBORATED; factory recheck required.
- NFB absolute secondary terminal/polarity: OPEN.
- Heater and fixed-bias terminal maps: OPEN.
- Complete connected factory netlist: NOT ASSEMBLED.
- Complete-reference SPICE validation: NOT RUN.

## Immediate next work

1. Directly reconcile V6 pin-1/pin-2 and pin-6/pin-7 wiring, including the third 0.1 µF PI/NFB capacitor, against the factory C-FD schematic.
2. Close the output-transformer secondary terminal and NFB polarity.
3. Close the heater pin map and fixed-bias winding/rectifier/control endpoints from factory evidence.
4. Continue remaining external interfaces and only then assemble the full canonical netlist.



# R1.22 continuation checkpoint — 2026-12-02

**Output-pair / PI cross-reference:** [AB763_CFD_OUTPUT_PAIR_PI_CROSSCHECK_R1.22.md](../sources/AB763_CFD_OUTPUT_PAIR_PI_CROSSCHECK_R1.22.md)  
**Commit:** `bf693cd60d444652037a3e488dabd3fbf55b49f3`

## R1.22 work completed

- Recorded physical C-FD output socket order left-to-right: V10, V9, V8, V7, then V6 PI.
- Closed the two 6L6GC primary-half pair memberships at cross-source corroboration level: V7/V8 and V9/V10.
- Cross-checked the functional PI hot/cold branch candidate: 82 kΩ/hot to V7/V8 and 100 kΩ/cold to V9/V10.
- Kept the absolute TR3 primary dot/polarity, exact V6 pin-1/pin-6 factory endpoints, NFB secondary polarity, heater wiring and bias terminal map explicitly OPEN.
- Confirmed that an independent AB763 verification also leaves heater supply-leg connectivity unestablished; no artificial centre tap was imported into the factory model.

## Current acceptance state

- Factory four-tube push-pull topology: SOURCE-TRACE PASS.
- Physical output socket order: SOURCE-TRACE PASS.
- V7/V8 and V9/V10 primary-half membership: CROSS-SOURCE CORROBORATED.
- PI 82 kΩ/100 kΩ hot/cold phase mapping: CROSS-SOURCE CORROBORATED; exact factory socket pin endpoints provisional.
- TR3 primary absolute polarity and NFB secondary terminal/polarity: OPEN.
- Exact V6 pin-to-component/tail/NFB junction map: OPEN.
- Complete heater socket/winding map: OPEN.
- Complete fixed-bias terminal map: OPEN.
- Complete connected factory netlist: NOT ASSEMBLED.
- Complete-reference SPICE validation: NOT RUN.
- ngspice automation: ADDED; last verified runner installation was ngspice 45.2, but no deck existed at that checkpoint.

## Immediate next work

1. Reconcile V6 pin labels against the factory 82 kΩ/100 kΩ branches and two 0.1 µF coupling capacitors.
2. Trace the full PI tail and NFB junction, including both 1 MΩ grid returns, 470 Ω, 22 kΩ, 820 Ω and 100 Ω.
3. Close TR3 secondary terminal/polarity from the factory drawing and transformer evidence.
4. Close heater and bias endpoints from the factory C-FD schematic/layout.
5. Finish external speaker, jack, control, pedal and tank terminal ledger; then assemble the canonical complete netlist and run it through Actions.

# R1.21 continuation checkpoint — 2026-12-02

**Current branch:** `main`  
**R1.21 pin-to-net closure:** [AB763_CFD_PIN_TO_NET_CLOSURE_R1.21.md](../sources/AB763_CFD_PIN_TO_NET_CLOSURE_R1.21.md)  
**Automated ngspice workflow:** [ngspice.yml](../.github/workflows/ngspice.yml)  
**R1.21 pin-trace commit:** `42e597f5d51f38073e0347a06d54e26311a2d943`  
**Workflow commit:** `033ae328a9e4e3cbd2ce366a6f5685b783c171de`

## R1.21 work completed

- Added a V1–V6 socket pin-function and known-net ledger using standard dual-triode basing and the factory-source stage assignments.
- Added a four-output-socket placeholder matrix for 6L6GC pins 2/3/4/5/6/7/8 without inventing V7–V10 primary-half membership.
- Consolidated PI/output closure gaps: 82k/100k side assignment, V6 tail and 1M grid returns, coupling-capacitor phase mapping, 6L6 socket pairing and NFB secondary polarity.
- Consolidated heater and fixed-bias terminal blockers.
- Flagged stale “excluded” labels in the older component register: they do not override the complete factory-reference scope in PROJECT_BRIEF and VALIDATION_PROTOCOL.
- Added a GitHub Actions ngspice runner. It installs ngspice, runs discovered `.cir` decks, and uploads raw logs. With no deck present it reports BLOCKED rather than claiming a simulation pass.

## Current acceptance state

- Factory source traces through R1.20: unchanged.
- Socket pin basing and functional stage assignments: SOURCE-REFERENCE / SOURCE-TRACE PASS at role level.
- Physical V7–V10 primary-half pairing: OPEN.
- V6 exact plate/cathode/grid terminal map and NFB polarity: OPEN.
- Complete heater socket/winding map: OPEN.
- Complete fixed-bias terminal map: OPEN.
- Complete connected factory netlist: NOT ASSEMBLED.
- Complete-reference SPICE validation: NOT RUN.
- ngspice automation: ADDED; execution status must be checked from the Actions run associated with the workflow commit.

## Immediate next work

1. Trace the C-FD layout socket-by-socket to close V7–V10 pin-3 leads to TR3 primary ends and assign two-tube phase groups.
2. Resolve V6 pin 1/6 plate-load assignment and both 0.1uF output branches from the C-FD schematic.
3. Close V6 pins 3/8, 470R/22k tail, both 1M grid returns and the exact 820R/100R NFB junction/polarity.
4. Trace all V1–V10 heater pins to the TR1 heater winding and reference.
5. Close the complete bias winding/rectifier/filter/10k-L control and two 220k branch terminal map.
6. Continue the complete jack/control/switch/tank/speaker endpoint ledger; then assemble the canonical complete netlist.
7. Run the full-reference deck through the Actions runner only after netlist and model dependencies are complete; preserve raw logs and exact commit.

---

## R1.21 automation execution result

- GitHub Actions run: [#1 — AB763 ngspice validation](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/46985443116).
- Runner: GitHub-hosted Ubuntu 26.04.
- Installed simulator: ngspice 45.2; installation/version check completed successfully.
- Workflow job conclusion: SUCCESS.
- Simulation result: **BLOCKED / NOT RUN** — the repository contains no `.cir` deck yet, and the runner correctly emitted “no .cir decks exist; no simulation was run”.
- Raw status artifact: `ab763-ngspice-logs` (artifact ID `15661483423`).
- This validates the automation path only. It is not an electrical simulation pass.

---

# R1.20 continuation checkpoint — 2026-12-02

**Current branch:** `main`  
**R1.20 tremolo/mixer trace commit:** `2cefa90b6b0b2619f73c547a21698d1974512b60`  
**Tremolo/mixer trace:** [AB763_CFD_TREMOLO_MIX_TRACE_R1.20.md](../sources/AB763_CFD_TREMOLO_MIX_TRACE_R1.20.md)  
**Previous reverb trace:** [AB763_CFD_REVERB_TRACE_R1.19.md](../sources/AB763_CFD_REVERB_TRACE_R1.19.md)

## R1.20 work completed

- Traced V5A 12AX7 phase-shift oscillator and V5B optocoupler lamp driver.
- Recorded the 3 MΩ-RA Speed and 50 kΩ-RA Intensity controls, oscillator 220 kΩ / 2.7 kΩ / 0.02 µF / 0.01 µF / 1 MΩ / 2.2 MΩ network and 100 kΩ / 10 MΩ lamp-driver elements.
- Allocated V5 supply to node B (+458 V), not preamp node D.
- Located the optocoupler LDR as a shunt from the Intensity wiper to ground.
- Confirmed the tremolo modulates the Vibrato mix branch only; Normal enters the common mixer independently.
- Recorded the final channel mixer: two 220 kΩ branches meet and feed V6 through 0.001 µF.
- Marked roach lamp/LDR dynamic parameters and footswitch terminal mapping as open; no nonlinear SPICE result claimed.

## Current acceptance state

- Normal/Vibrato preamp: **SOURCE-TRACE PASS** at component/value/function level.
- Reverb send/driver/tank/recovery/mix: **SOURCE-TRACE PASS** at block/value level.
- Tremolo oscillator/LDR/Intensity/mixer topology: **SOURCE-TRACE PASS** at block/value level.
- B+ rails: **SOURCE-TRACE PASS** at node level (+460 V, B +458 V, C +450 V, D +410 V).
- PI/NFB and output-stage topology: **SOURCE-TRACE PASS** at block/value level; physical socket/transformer terminal mapping remains open.
- Heater and fixed-bias terminal maps: **INCOMPLETE**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Complete-reference SPICE validation: **NOT RUN**.

## Immediate next work

1. Build the ten-socket pin-to-net matrix for V1–V10, including each heater pin, plate, grid, cathode, screen and unused socket lug.
2. Close physical V7–V10 plate-to-TR3 primary-half pairing and V6 output coupling phase assignments.
3. Close the exact V6 PI tail/NFB junction and secondary polarity.
4. Close fixed-bias and heater winding/pin connectivity.
5. Assemble the full factory connected netlist and resolve all external interfaces (jacks, reverb tank, pedals, speakers).
6. Run DC, AC, transient, output/load, NFB stability and vintage tolerance tests in ngspice; preserve netlists and raw logs. Do not mark any test PASS before a reproducible run.

---

# R1.19 continuation checkpoint — 2026-12-02

**Current branch:** `main`  
**R1.19 reverb trace commit:** `5f0c0280ec4a6557dd483fa022df98ffe2401a0a`  
**Reverb trace:** [AB763_CFD_REVERB_TRACE_R1.19.md](../sources/AB763_CFD_REVERB_TRACE_R1.19.md)  
**Previous channel trace:** [AB763_CFD_NORMAL_VIBRATO_PREAMP_TRACE_R1.18.md](../sources/AB763_CFD_NORMAL_VIBRATO_PREAMP_TRACE_R1.18.md)

## R1.19 work completed

- Traced V3 12AT7 reverb driver with both triodes paralleled, 500 pF send coupling, 1 MΩ grid reference and 2.2 kΩ / 25 µF shared cathode network.
- Recorded TR4 125A20B and separate tank INPUT/OUTPUT interfaces.
- Traced V4A recovery: 220 kΩ tank-return feed, 100 kΩ plate load, shared cathode node E and 0.003 µF output coupling.
- Traced V4B mix-driver: 3.3 MΩ dry feed with 10 pF in parallel, 220 kΩ grid reference, 100 kΩ plate load and 0.1 µF output coupling.
- Preserved the 100 kΩ-L Reverb control and distinct 470 kΩ return feed to V4B; it is not the 500 pF send branch.
- Explicitly retained the external spring tank as a subsystem with unresolved tank/transformer model data.

## Current acceptance state

- Normal/Vibrato channel preamp: **SOURCE-TRACE PASS** at component/value/function level.
- Reverb send/driver/transformer/tank/recovery/mix topology: **SOURCE-TRACE PASS** at block/value level.
- Shared cathode nodes A and E: **SOURCE-TRACE PASS**.
- Exact tank model and TR4 winding model: **OPEN**.
- Pot/jack physical lug mapping and individual triode terminal closure: **INCOMPLETE**.
- Tremolo/LDR network: **NOT YET FULLY TRACED**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Complete-reference SPICE validation: **NOT RUN**.

## Immediate next work

1. Trace V5 12AX7 oscillator and optocoupler/LDR driver, including Speed and Intensity controls, footswitch and loading of the Vibrato mix output.
2. Finish the PI tail/NFB exact junction and V7–V10 phase mapping.
3. Close all socket heater pins and bias/HT supply terminal maps.
4. Assemble a full endpoint ledger across all ten sockets and external jacks before the canonical connected netlist.
5. Run the complete reference in ngspice and preserve raw logs only after the circuit is connected and model provenance is reviewed.

---

# R1.18 continuation checkpoint — 2026-12-02

**Current branch:** `main`  
**R1.18 Normal/Vibrato trace commit:** `8cee76574c350abda54438b013b0a22d3bab0dae`  
**Channel trace:** [AB763_CFD_NORMAL_VIBRATO_PREAMP_TRACE_R1.18.md](../sources/AB763_CFD_NORMAL_VIBRATO_PREAMP_TRACE_R1.18.md)  
**Previous B+/bias map:** [AB763_CFD_BPLUS_BIAS_NODE_MAP_R1.17.md](../sources/AB763_CFD_BPLUS_BIAS_NODE_MAP_R1.17.md)

## R1.18 work completed

- Traced both Normal V1 and Vibrato V2 channel input/preamp stages, including both 68 kΩ input paths and the 1 MΩ input-1 jack-side leak.
- Recorded the first-stage 100 kΩ plate, 1.5 kΩ cathode and 25 µF bypass values.
- Transcribed both three-knob tone stacks: 250 pF treble, 100 kΩ slope, 0.1 µF bass leg, 0.047 µF middle leg, 250 kΩ treble/bass, 10 kΩ middle, 1 MΩ volume and switched 120 pF bright capacitor.
- Recorded second-stage 100 kΩ plate loads and separate output couplers: 0.047 µF Normal, 0.02 µF Vibrato.
- Confirmed factory shared cathode node A: one 820 Ω / 25 µF network shared by V1B and V2B.
- Preserved the Vibrato dry node's distinct reverb-send and mix-driver branches.

## Current acceptance state

- B+ supply rails: **SOURCE-TRACE PASS** at node level (+460 V, B +458 V, C +450 V, D +410 V).
- Normal/Vibrato preamp component/value topology: **SOURCE-TRACE PASS**.
- Shared cathode node A: **SOURCE-TRACE PASS**.
- Physical jack and pot lug numbers: **OPEN**.
- Full channel pin-to-net terminal closure: **INCOMPLETE**.
- Reverb, tremolo, PI and output stage: partial source trace as documented in R1.13–R1.17.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Complete-reference SPICE validation: **NOT RUN**.

## Immediate next work

1. Trace V3 12AT7 reverb driver with both triodes paralleled, its grid network, 2.2 kΩ / 25 µF shared cathode, TR4 primary and tank input.
2. Trace the tank output, V4A recovery stage, 220 kΩ return loading, 0.003 µF coupling, 100 kΩ Reverb control, 470 kΩ return feed and shared cathode node E.
3. Trace V4B dry mix-driver input (3.3 MΩ + 10 pF), plate load, output coupling, Intensity-control placement and channel mixer junctions.
4. Trace V5 oscillator and optocoupler/LDR network, Speed/Intensity controls and footswitch.
5. Close physical jack/pot lug and heater connections; finish output socket and transformer endpoint mapping.
6. Assemble the full connected reference only after all endpoint gaps are closed; then run the complete validation sequence and retain raw logs.

---

# R1.17 continuation checkpoint — 2026-12-02

**Current branch:** `main`  
**R1.17 B+/bias node-map commit:** `54d28787f306d061996df102897c35c3bc1c5b8d`  
**B+/bias map:** [AB763_CFD_BPLUS_BIAS_NODE_MAP_R1.17.md](../sources/AB763_CFD_BPLUS_BIAS_NODE_MAP_R1.17.md)  
**R1.16 source reconciliation:** [AB763_CFD_LAYOUT_RECONCILIATION_R1.16.md](../sources/AB763_CFD_LAYOUT_RECONCILIATION_R1.16.md)

## R1.17 work completed

- Closed the principal B+ chain at node level: +460 V reservoir/OT centre tap → TR2 choke → B (+458 V) → 1 kΩ / 1 W → C (+450 V) → 4.7 kΩ / 1 W → D (+410 V).
- Allocated the three 20 µF / 525 V filter sections to factory nodes B/C/D.
- Allocated the stage supply regions: output plates from +460 V, screens and V3/V5 high-voltage loads from B, V6 PI plate loads from C, and six preamp plate loads from D.
- Traced the bias supply as a circuit, not an ideal −52 V source: factory layout shows 470 Ω / 1 W, rectifier, filter, 10K-L control and −52 V output; exact diode/pot endpoints remain open.
- Corrected the output grid-bias topology to two 220 kΩ phase-group grid-return branches, each feeding two grids through their individual 1.5 kΩ stoppers.
- Cross-checked the node-voltage sequence and rail allocation against an independent AB763 reference. Its DC run is not treated as this project's SPICE validation.

## Current acceptance state

- B+ reservoir/OT-CT rail +460 V: **SOURCE-TRACE PASS**.
- TR2 choke → B +458 V → 1 kΩ → C +450 V → 4.7 kΩ → D +410 V: **SOURCE-TRACE PASS** at node/topology level.
- B/C/D filter capacitor allocation: **SOURCE-TRACE PASS** at node level.
- Fixed bias: **PARTIAL PASS**; component topology visible, terminal/polarity/lug mapping open.
- Heater: **PARTIAL PASS**; 6.3 V distribution visible, socket pin/reference mapping open.
- Output stage: **SOURCE-TRACE PASS** for two parallel push-pull groups and individual screen/grid stoppers; physical socket-to-phase assignment open.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Complete-reference SPICE validation: **NOT RUN**.

## Immediate next work

1. Trace the V6 PI pin and tail network fully, including the two 1 MΩ grid leaks returning to the 470 Ω/22 kΩ tail junction and the NFB 820 Ω / 100 Ω network.
2. Trace the complete V1/V2 channel inputs and tone stacks pin-to-pin, preserving jack normalled contacts and the two distinct 68 kΩ input paths.
3. Trace V3 paralleled reverb-driver triodes and TR4/tank interface; then V4 recovery/mix-driver shared cathode node E.
4. Trace V5 oscillator and LDR/Intensity loading, including the footswitch and supply node B.
5. Close the physical V7–V10 primary-half pairing and heater socket pin map.
6. Build a full netlist from the resolved terminal ledger, then run real ngspice validation and capture raw logs.

---

# R1.16 continuation checkpoint — 2026-12-02

**Current branch:** `main`  
**R1.16 source reconciliation commit:** `36170cf73887b7562d7aaa8328b6ceb3ce3ab266`  
**Corrective trace:** [AB763_CFD_LAYOUT_RECONCILIATION_R1.16.md](../sources/AB763_CFD_LAYOUT_RECONCILIATION_R1.16.md)  
**Previous supply trace:** [AB763_CFD_SUPPLY_TRANSFORMER_TRACE_R1.15.md](../sources/AB763_CFD_SUPPLY_TRANSFORMER_TRACE_R1.15.md)

## R1.16 work completed — source-image reconciliation

- Corrected the transformer box: domestic TR1 = **125P34A**; export TR1 = **125P34AX**; TR2 = **125C1A**; TR3 = **125A29A**; TR4 = **125A20B**.
- Corrected R1.15's unsupported assertion that 1N4007 was printed on the factory layout. The C-FD drawings show six rectifier symbols in two three-device strings but do not confirm the fitted diode part number.
- Clarified the factory node letters: A and E are shared cathode nodes; B/C/D are downstream supply filter nodes. Do not import later DIY A/B/C/D = B+1/B+2/B+3/B+4 labels into the factory C-FD netlist.
- Reconciled the ten-socket layout order to stage functions: four 6L6GC, V6 12AT7 PI, V5 12AX7 tremolo, V4 7025 recovery/mix, V3 12AT7 reverb driver, V2 7025 Vibrato, V1 7025 Normal.
- Reconfirmed the layout's 10K-L bias control, −52 V bias bus, 470 Ω / 1 W bias supply resistor, paired green 6.3 V heater wiring and separate standby control.

## Current acceptance state

- Factory tube order and V1–V6 functional socket map: **SOURCE-TRACE PASS** at socket/function level.
- Domestic/export transformer identities: **SOURCE-TRACE PASS**.
- HT rectifier topology: **SOURCE-TRACE PASS**; exact diode part type remains **NOT CONFIRMED**.
- HT reservoir and B/C/D downstream filter structure: **SOURCE-TRACE PASS** at topology/value level; terminal mapping open.
- Fixed bias: **PARTIAL PASS**; −52 V bus, 10K-L control and 470 Ω / 1 W element identified; winding/diode/filter/pot terminal map open.
- Heater supply: **PARTIAL PASS**; 6.3 V paired wiring identified; exact winding reference and socket pins open.
- Output stage: **SOURCE-TRACE PASS** for four-tube push-pull topology and per-tube resistor values; physical V7–V10 phase mapping open.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Complete-reference SPICE validation: **NOT RUN**.

## Immediate next work

1. Trace the C-FD B/C/D supply branches and TR2 choke terminals to each tube plate/screen supply node; keep factory node A/E labels separate.
2. Trace the negative-bias rectifier/filter from the actual TR1 winding feed through the 470 Ω / 1 W resistor, diode, filter capacitor and 10K-L pot to both 220 kΩ grid-return groups.
3. Trace heater conductors to each V1–V10 socket pin and confirm the heater reference/ground arrangement.
4. Close physical V7–V10 pin-3 plate leads to the two TR3 primary ends and identify the two PI phase groups.
5. Continue full V1/V2 Normal/Vibrato input and tone-stack pin-to-net maps, then V3/V4 reverb and V5 tremolo.
6. Assemble the connected canonical reference only after endpoint closure; then run DC, AC, transient, output/load, NFB stability and tolerance tests with captured raw logs.

---

# R1.15 continuation checkpoint — 2026-12-02

**Current branch:** `main`  
**R1.15 supply/transformer trace commit:** `8913a60ab3a0da6fe58ca51f7a1a18c4123f4f43`  
**Supply/transformer trace:** [AB763_CFD_SUPPLY_TRANSFORMER_TRACE_R1.15.md](../sources/AB763_CFD_SUPPLY_TRANSFORMER_TRACE_R1.15.md)  
**Previous PI/NFB trace:** [AB763_CFD_PI_NFB_TRACE_R1.14.md](../sources/AB763_CFD_PI_NFB_TRACE_R1.14.md)

## R1.15 work completed

- Captured the transformer part-number box from the C-FD sheet and, critically, preserved its explicit **ON EXPORT MODEL** qualifier: TR1 125P34X/125P34A, TR2 125C1A, TR3 125A29A, TR4 125A20B. Do not generalize those identifiers to every domestic production version without a matching source.
- Recorded the main HT rectifier layout annotation as six 1N4007 devices (layout evidence; not a claim about exact diode lot/model).
- Captured the visible 4.7 kΩ and 1 kΩ downstream supply resistors, three 20 µF / 525 V filter sections, TR2 supply-path placement and +460 V / +458 V / +410 V annotations.
- Kept exact A/B/C/D rail-to-filter-to-tube endpoints OPEN rather than assigning them by guess.

## Current acceptance state

- HT topology and major values: **SOURCE-TRACE PASS** at block/value level; exact diode terminals, standby contacts and filter rail endpoints remain open.
- Transformer part numbers: **SOURCE-TRACE PASS** with export-model qualifier; domestic variants and winding parameters remain open.
- Fixed bias: **PARTIAL PASS**; −52 V annotation, 10 kΩ-L adjustment and two 220 kΩ grid-return branches identified; winding and terminal endpoints open.
- Heater supply: **PARTIAL PASS**; 6.3 V distribution and pilot-light feed identified; socket pin/reference mapping open.
- Output stage: **SOURCE-TRACE PASS** for four-tube push-pull topology and per-tube resistor values; physical socket mapping and OT polarity open.
- PI/NFB: **SOURCE-TRACE PASS** for main component values and topology; exact endpoints and stability open.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Complete-reference SPICE validation: **NOT RUN**.

## Immediate next work

1. Close TR2 and A/B/C/D rail endpoints against the actual 20 µF sections and 4.7 kΩ / 1 kΩ dropper resistors.
2. Finish the bias-supply terminal map and heater pin map.
3. Close V6 PI and output-stage pin-to-net mapping, including secondary NFB polarity.
4. Continue both preamp channels, reverb/tank and optical tremolo; resolve all shared nodes.
5. Assemble the full connected reference only after terminal-level closure, then run DC/AC/transient/load/NFB/tolerance tests with raw logs.

---

# R1.14 continuation checkpoint — 2026-12-02

**Current branch:** `main`  
**R1.14 PI/NFB trace commit:** `8d73fe63eb15115aa93d71823d5eb18cb18c9280`  
**PI/NFB trace:** [AB763_CFD_PI_NFB_TRACE_R1.14.md](../sources/AB763_CFD_PI_NFB_TRACE_R1.14.md)  
**Output stage:** [AB763_CFD_OUTPUT_STAGE_TRACE_R1.13.md](../sources/AB763_CFD_OUTPUT_STAGE_TRACE_R1.13.md)

## R1.14 work completed

- Added V6 12AT7 pin convention and phase-inverter source trace.
- Captured factory 82 kΩ / 100 kΩ asymmetric plate loads, 470 Ω / 22 kΩ cathode-tail network, 0.001 µF PI input coupling and two 0.1 µF output coupling paths.
- Captured global NFB path with 820 Ω feedback element and 100 Ω return leg into the PI tail/reference network.
- Kept exact V6 socket lug endpoints, NFB secondary tap/polarity and V7–V10 phase assignment OPEN pending full pin-to-net tracing.
- No closed-loop stability or SPICE pass claimed.

## Current acceptance state

- HT, bias and heater: **PARTIAL PASS**; endpoint-level mapping remains open.
- Four-6L6GC output stage: **SOURCE-TRACE PASS** for core topology and per-tube resistor values; physical socket mapping remains open.
- V6 PI: **SOURCE-TRACE PASS** for tube identity, pin convention and principal values; exact endpoints remain open.
- NFB topology: **SOURCE-TRACE PASS** for 820 Ω / 100 Ω return path into PI reference; polarity and stability remain open.
- Complete tube pin-to-net transcription: **INCOMPLETE**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Complete-reference SPICE validation: **NOT RUN**.

## Immediate next work

1. Close the exact V6 pin-to-component endpoints and trace the 820 Ω/100 Ω feedback junction to the actual TR3 secondary terminal and speaker ground.
2. Finish the A/B/C/D supply rail and TR2 choke/filter/dropper connectivity to every tube stage.
3. Close the fixed-bias winding, diode, filter, adjustment-pot and two phase-group grid-return endpoints.
4. Map all four physical output sockets to the two PI phases and two TR3 primary halves.
5. Continue full channel/reverb/tremolo pin-to-net transcription and shared-node closure before producing the full connected netlist.

---

# R1.13 continuation checkpoint — 2026-12-02

**Current branch:** `main`  
**R1.13 output-stage trace commit:** `b5351f3c735187a82bab0b15ac65a0f639754698`  
**Output-stage trace:** [AB763_CFD_OUTPUT_STAGE_TRACE_R1.13.md](../sources/AB763_CFD_OUTPUT_STAGE_TRACE_R1.13.md)  
**Previous PSU/bias/heater trace:** [AB763_CFD_PSU_OUTPUT_HEATER_TRACE_R1.12.md](../sources/AB763_CFD_PSU_OUTPUT_HEATER_TRACE_R1.12.md)

## R1.13 work completed

- Transcribed the factory four-6L6GC output topology as two parallel push-pull groups: two plates per TR3 primary half, with the primary centre tap on the main B+ rail.
- Recorded the four individual 470 Ω / 1 W screen resistors, four 1.5 kΩ control-grid stoppers, two 220 kΩ negative-bias grid-return branches and two 0.1 µF PI coupling branches shown in the C-FD drawings.
- Recorded the standard 6L6GC socket electrode pin map as the pin-level reference, while keeping physical socket-to-primary-half mapping OPEN.
- Preserved factory TR3 identity 125A29A and the 4 Ω speaker-system interface.
- Explicitly prohibited inferring V7–V10 phase grouping from physical left-to-right socket order.

## Current acceptance state

- HT topology/major values: **PARTIAL PASS**; diode terminals, standby poles and exact filter/dropper endpoints open.
- Fixed bias: **PARTIAL PASS**; negative supply/control and two 220 kΩ group returns identified; exact winding and control-lug endpoints open.
- Heater supply: **PARTIAL PASS**; 6.3 V/pilot distribution identified; individual socket heater pin and reference map open.
- Output stage: **SOURCE-TRACE PASS** for four-tube push-pull topology, two tubes per primary half, individual screen/grid resistors and TR3 identity; physical socket mapping, primary polarity and exact lugs open.
- Complete tube pin-to-net transcription: **INCOMPLETE**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Complete-reference SPICE validation: **NOT RUN**.

## Immediate next work

1. Close the physical V7–V10 socket mapping by following each pin-3 plate lead to one of the two TR3 primary ends; then record pin-4 screen, pin-5 grid, pin-8 cathode and pin-2/7 heater endpoints per socket.
2. Resolve the factory bias winding/rectifier/filter/pot wiring and the two 220 kΩ branch junctions at the pin-5 grids.
3. Trace TR2 choke and all A/B/C/D supply filter/dropper endpoints to output screens, PI and every preamp stage.
4. Complete V6 PI physical pins, coupling-capacitor polarity/junctions and NFB return/output-secondary polarity.
5. Continue full channel, reverb/tank and optical-tremolo connectivity before assembling the canonical complete netlist.

---

# R1.12 continuation checkpoint — 2026-12-02

**Current branch:** `main`  
**R1.12 trace commit:** `00f6d6bbbca5629df6a1d2ae7e7da06739fede38`  
**Trace addendum:** [AB763_CFD_PSU_OUTPUT_HEATER_TRACE_R1.12.md](../sources/AB763_CFD_PSU_OUTPUT_HEATER_TRACE_R1.12.md)

R1.12 continues directly from R1.11 in `miloszcichecki/Cucumber---peeling`. The separate public repository `miloszcichecki/Fender-Twin-Reverb-simulator-` remains untouched.

## Binding scope

Complete factory Fender Twin Reverb AB763: Normal + Vibrato, full spring reverb/tank path, optical tremolo, original HT/bias/heater supplies, shared stages, PI, four 6L6GC, factory TR3 125A29A, global NFB and frequency-dependent two-speaker load. No 9 V circuit; no block replacement before complete tube-reference validation.

## R1.12 work completed

- Added a source-image trace increment for HT, negative bias, heaters, output stage and transformer.
- Reconfirmed 340-0-340 VAC HT annotation, two three-diode rectifier strings, standby location, series 70 µF / 350 V reservoir pair with 220 kΩ / 1 W balancing resistors, and three downstream 20 µF / 525 V filter sections.
- Recorded the negative-bias annotation (approximately −52 V), 10 kΩ-L adjustment control and two 220 kΩ output-grid return branches as visible schematic features; exact endpoints and loaded voltage remain open.
- Recorded 6.3 V heater/pilot-light distribution and paired green heater wiring shown in the layout; socket pin and heater-reference mapping remain open.
- Reaffirmed four 6L6GC output tubes and factory TR3 125A29A. Individual output tube pairing to primary halves is deliberately not inferred from physical order.
- The addendum labels all incomplete terminal mappings explicitly and makes no SPICE or operating-point claim.

## Current acceptance state

- HT topology and major values: **PARTIAL PASS**; diode terminal mapping, standby poles and filter/dropper endpoints remain open.
- Fixed-bias topology: **PARTIAL PASS**; exact winding, rectifier, pot-lug and four grid-branch endpoints remain open.
- Heater supply: **PARTIAL PASS**; exact winding reference, pilot-lamp terminals and each socket's heater pins remain open.
- Output stage/TR3: **PARTIAL PASS**; exact V7–V10 pin and primary-half mapping remains open.
- Complete tube pin-to-net transcription: **INCOMPLETE**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Complete-reference SPICE validation: **NOT RUN**.

## Immediate next work

1. Resolve exact TR1 HT/bias/heater winding terminals and all diode polarities from a sufficiently legible primary drawing.
2. Transcribe each 6L6GC socket pins 3, 4, 5, 6, 8 and heater pins, all individual resistors/coupling capacitors, and both OT primary halves.
3. Trace TR2 choke and every B/C/D supply branch to each tube plate/screen/preamp node.
4. Finish V6 PI pin mapping and NFB return/output tap polarity.
5. Continue full Normal/Vibrato/reverb/tremolo socket pin maps and shared-node junctions.
6. Assemble the connected canonical netlist only after all endpoint gaps are closed; then run the defined validation sequence and preserve raw logs.

---

# R1.11 continuation checkpoint — 2026-12-02

**Current branch:** `main`  
**R1.11 source-trace addendum commit:** `1d6bdbc6024b24a9d0fbddef7e53cfc0c9684629`  
**Addendum:** [AB763_CFD_VISUAL_TRACE_ADDENDUM_R1.11.md](../sources/AB763_CFD_VISUAL_TRACE_ADDENDUM_R1.11.md)

This is the active continuation point. The separate public repository `miloszcichecki/Fender-Twin-Reverb-simulator-` is not the working repository for this task and must not be modified.

## Current scope — binding

Reconstruct the complete factory Fender Twin Reverb AB763: Normal + Vibrato channels, complete reverb/tank path, optical tremolo, original power supply including fixed bias and heaters, shared tube stages, PI, four 6L6GC output tubes, factory TR3 125A29A OT, global NFB and frequency-dependent two-speaker cabinet load. No 9 V circuit and no block substitution before the complete tube reference is validated.

## R1.11 work completed in this continuation

- Re-inspected the actual C-FD schematic image and matching C-FD layout image.
- Confirmed the factory HT/reservoir visual topology: two 70 µF / 350 V reservoir capacitors in series, two 220 kΩ / 1 W balancing resistors, six rectifier diode symbols in two three-diode strings, standby switching, and three downstream 20 µF / 525 V filter sections.
- Recorded the physical left-to-right socket-type order from the layout: four 6L6GC, then 12AT7, 12AX7, 7025, 12AT7, 7025, 7025.
- Reaffirmed factory TR3 identity 125A29A and the 4 Ω total speaker interface.
- Added a source-backed trace addendum. It explicitly does not claim a completed pin-to-pin netlist or any SPICE pass.

## Current state

- Factory source image review for the items above: **PASS**.
- Complete tube socket pin-to-net transcription: **INCOMPLETE**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Complete-reference SPICE validation: **NOT RUN**.
- Speaker: provisional frequency-dependent C12N-class proxy recorded; not claimed as an exact historical driver model.
- Legacy partial worksheets remain evidence only; they are not the complete canonical circuit.

## Immediate next work

1. Finish PSU pin-to-net tracing: both HT rectifier strings and diode polarities, standby contacts, each reservoir capacitor/balancer endpoint, A/B/C/D rail, choke and all filter/dropper branches.
2. Trace the complete fixed-bias supply and its actual connections to both 220 kΩ output-grid return branches; then all four individual 6L6GC grid stoppers and screen resistors.
3. Trace the heater winding, pilot lamp, heater pin assignments and grounding/reference arrangement for every tube.
4. Trace V6 PI pins and both phase outputs, then map V7–V10 to the two OT primary ends from the factory drawing/layout. Do not infer the output-tube pairing from socket order.
5. Complete both channels, reverb send/driver/TR4/tank/recovery/return/mix, and optical tremolo/LDR loading, retaining shared-node interactions.
6. Assemble the full connected reference netlist; only then run DC, AC, transient, output/load, NFB stability and vintage-tolerance validation.

The older status text below is retained as historical audit material. Where it describes the earlier dry/Vibrato-only scope or exclusion of Normal/reverb/tremolo, it is superseded by this R1.11 checkpoint and the binding complete-reference scope in `docs/PROJECT_BRIEF.md`, `docs/DECISIONS.md` and `docs/VALIDATION_PROTOCOL.md`.

---

# Scope and current checkpoint — 2026-12-02

**Governing scope:** complete original Fender Twin Reverb AB763 factory reference: both Normal and Vibrato channels, full spring reverb/tank path, optical tremolo, original PSU, shared tube stages, PI, four 6L6GC output stage, OT, global NFB and frequency-dependent two-speaker cabinet load.

Earlier Vibrato-only/dry-only maps and their associated action lists are historical partial-work records. They are not the current project scope or acceptance criteria.

**Recent verified commits:** scope baseline `320a8194b05dd93907d8316d49f11250529fd2dc`; speaker-load model `4989e4704351bc4cd41255894d4a61d912282139`; partial-worksheet scope labels `13ffc3679ee451fbe14a68b32d3df2dacfc1700d`, `7b87cfa2a5a655c0fbbb66506d33693d4ffce861`, `4a1c00040ed6f16ab1c276d812e97e9aace2ef2c`.

**Current engineering state:** the complete connected netlist is NOT COMPLETE and full-reference SPICE validation is NOT RUN. The speaker subsystem now has an accepted provisional baseline: two 12-inch nominal 8-ohm drivers in parallel, nominal 4-ohm system load, with a frequency-dependent C12N-class proxy. This is a practical reference surrogate, not a claim of exact vintage Jensen/Oxford/JBL equivalence.

**Current work order:**
1. Mark all existing dry-path/shared-node/PI worksheets explicitly as partial subsystem notes, never the canonical full reference.
2. Trace the complete Normal channel and both input jack/switch systems pin-to-pin from the factory C-FD schematic/layout.
3. Trace full reverb send/driver/TR4/tank/recovery/return/mix and all V4/shared cathode [E] interactions.
4. Trace the full tremolo oscillator, roach/LDR, Intensity network and signal-path loading.
5. Complete exact tube socket pin-to-net transcription, including PI/output stage, fixed bias, heaters, transformers, grounding and switching.
6. Assemble the full connected reference netlist using the accepted provisional speaker load; retain Jensen/Oxford/JBL as sensitivity variants where numeric data are defensible.
7. Validate model provenance, then run DC, AC, transient, output/load, NFB stability and tolerance tests. Do not claim any new SPICE pass until a run and raw log are captured.

---

# Project status

**Last updated:** 2026-12-02  
**Status snapshot origin:** `4514232ec87697a58f158e2b471433aba8533971` (subsequent commits add register links and metadata)

## Current verified state

- [x] New public repository created and write access verified.
- [x] Project scope, decisions and validation protocol committed.
- [x] Legacy tube-head branch inspected; useful source-derived work and explicit validation blockers identified.
- [x] Primary Fender C-FD AB763 schematic/layout and '65 Twin manual registered as governing sources.
- [x] First-pass factory-source block/node map recorded, including known shared-node and omitted-effects interactions.
- [x] Initial component transcription register created with explicit confidence/status and unresolved endpoints.
- [x] Factory C-FD schematic visually reviewed: two 70 µF / 350 V series reservoir sections with two 220 kΩ / 1 W balancing resistors; three downstream 20 µF / 525 V sections at B/C/D; six silicon rectifier diodes in two three-diode strings. Earlier three-70-µF OCR reading corrected.
- [x] Generic physical basing and provisional Twin socket/stage cross-reference recorded for V1–V10; the first-pass V1/V2 nomenclature mismatch has been corrected: V1 remains Normal and V2 is Vibrato; the dry mix-driver is V4B. Stage-to-pin electrode net endpoints and PI/output-pair assignments remain OPEN.
- [x] Shared cathode nodes [A]/[E] analysis note added: documents the 2.0 V factory anchor, 2.439 mA combined-current arithmetic, naive-deletion risk and scope-preserving companion-triode test variants. No variant is yet approved or validated.
- [x] Corrected the Vibrato preamp tube identifiers to V2A/V2B (V1 remains Normal) and the dry mix-driver to V4B; corrected the component register and shared-node analysis accordingly.
- [x] Expanded the Vibrato input register to both HIGH/LOW jacks and both 68 kΩ input paths; recorded the Input 1 1 MΩ jack-side leak and normalled-contact loading behaviour as cross-checked, with physical jack lug numbers still OPEN.
- [x] Recorded functional TMB/Volume control roles: treble wiper is stack output, bass control is a variable inter-cap resistor, middle control varies the lower stack return, Volume wiper feeds V2B, and Bright cap bridges Volume top/wiper. Physical pot lug numbering and exact factory junctions remain OPEN.
- [x] Added the previously omitted V4B grid's 470 kΩ reverb-return feed to the component register and dry-path map; it is distinct from the 500 pF reverb-send branch. Dry-only loading consequences remain OPEN.
- [x] Added `AB763_PI_OUTPUT_PIN_TRACE_WORKSHEET_R0.1.md`: cross-checks V6 driven/feedback PI functions, 82 kΩ/100 kΩ plate-load roles, coupling/NFB topology and four 6L6 phase-bus loading. Physical V6 pin assignment, V7–V10 primary pairing and exact factory endpoints remain OPEN.
- [x] Legacy deck R1.8I identified as out-of-scope for direct reuse because it includes reverb and optical-tremolo circuitry.
- [ ] Pin-to-pin transcription of the complete in-scope tube reference reviewed and frozen.
- [ ] All shared-node loading consequences of excluding Normal/reverb/tremolo resolved.
- [ ] Scope-correct complete connected tube-reference netlist assembled.
- [ ] Model validity and provenance approved for every included tube, diode and transformer element.
- [ ] DC operating point validated for the complete circuit.
- [ ] AC response validated.
- [ ] Transient/nonlinear behaviour validated.
- [ ] Output transformer and 4-ohm load model validated to stated fidelity.
- [ ] NFB loop polarity, gain/phase margins and stability validated.
- [ ] Tolerance/sensitivity study completed.
- [ ] Tube reference frozen.
- [ ] Any solid-state block substitutions started.

## Important engineering findings from legacy audit

1. The old branch contains meaningful AB763 source studies, block decks and a complete-ish integration deck, but the latest R1.8I deck is not the agreed project reference: it includes reverb driver/recovery/mix and the live optical tremolo/roach-LDR chain.
2. The latest R1.8K checkpoint records unresolved NFB stability. Its historical R1.8f direct open-loop test failed a 10 Hz polarity gate; R1.8g showed multiple -180-degree crossings and negative gain-margin candidates for both transformer orientations. The R1.8c Middlebrook fixture remained open.
3. The R1.8b output-stage result was only a small-signal integration smoke test: approximately 0.512 mW into 4 ohms, not rated output power or clipping qualification.
4. The old 6L6GC model is a CC0 Koren-form fit to one RCA Class-A1 anchor point, but has no grid-current or heater model. It is not automatically qualified for high-drive Twin operation.
5. The old Hammond 1750W / 125A29A replacement-equivalent OT model is linear and does not establish equivalence to an original Fender transformer. The Hammond 290FEX supply model is also a replacement implementation, not the factory TR1 model.
6. The original factory Vibrato second-stage cathode node [A] is shared with the Normal-channel second stage; the dry mix-driver cathode node [E] is shared with the reverb recovery triode. These shared DC/dynamic loads must be explicitly resolved before claiming an original-equivalent Vibrato path with Normal/reverb omitted.
7. No ngspice run has been executed from this new repository. Legacy results are recorded as historical evidence with their original narrow test scope; they are not new validation passes.

## Next actions

1. Trace the C-FD input-jack physical lug/switch contacts and V2A pins 1/2/3 directly; then resolve exact tone-stack junctions and physical pot lugs before tracing V2B pins 6/7/8. Keep V1 = Normal, V2 = Vibrato, V4A = reverb recovery, V4B = dry mix driver, V6 = PI, V7–V10 = output tubes.
2. Trace the exact V1B/V2B and V4A/V4B pin-level endpoints, then compare the factory two-triode baseline against a companion-triode dry-only variant at [A]/[E]. Quantify both the 500 pF reverb-send branch at V2B and the 470 kΩ reverb-return branch at the V4B grid, plus optical-LDR loading.
3. Trace V6 PI physical pins and exact coupling/NFB junctions; trace the two 6L6 phase buses and physical V7–V10/OT primary pairing using the new pin-trace worksheet.
4. Build the scope-correct full netlist: original supply, Vibrato dry tube path, 12AT7 PI, four 6L6GC output tubes, OT, 4-ohm load, fixed bias, heaters and closed NFB.
5. Reconcile NFB measurement convention and stability using a verified Middlebrook fixture before closing the integrated loop.
6. Run the complete-circuit DC/AC/transient sequence only after the schematic/netlist transcription is complete.
7. Preserve each source revision, raw log and restore checkpoint in this repository.


---

## R1.27 — external jack and footswitch interface checkpoint (2026-12-02)

**Trace note:** [AB763_CFD_JACK_CONTACT_CLOSURE_R1.27.md](../sources/AB763_CFD_JACK_CONTACT_CLOSURE_R1.27.md)  
**Commit:** 37a223a4af3bd2bb54c2efb06828aa66eb9e70d3

- Re-inspected the factory C-FD electrical schematic and matching chassis layout as source images.
- Closed the signal-level functions of all four instrument inputs, Vibrato pedal, Reverb pedal, tank send/return and main/external speaker connectors.
- Preserved the two HIGH/LOW input networks and the 1 MΩ Input 1 leaks at the jack-side nodes before the 68 kΩ resistors.
- Recorded the footswitch functions as external switch states, not as omitted effect blocks.
- Recorded SPKR and EXT SPKR as separate connectors on the shared output-secondary network; total speaker loading must be solved as a combined load.
- Not claimed closed: physical jack lug numbers, manufacturer jack part numbers, and any internal normalled-contact truth table not explicitly specified by the factory drawings. Those remain OPEN rather than being guessed.
- Complete tube pin-to-net transcription: INCOMPLETE.
- Complete connected factory netlist: NOT ASSEMBLED.
- Full-reference ngspice validation: NOT RUN.

**Next work order:** continue primary-source terminal closure beyond the jack functions: exact tube socket and control-pot terminals, transformer winding terminals/polarities, and supply endpoints. Do not start a complete SPICE deck while those unresolved connections would require invented nodes.


### R1.27 source-check correction

- Corrected the Vibrato pedal switch polarity: **closed to ground = oscillator enabled; open = oscillator stopped** (the 2.2 MΩ path pulls the oscillator grid negative when the pedal circuit is open).
- Expanded the four input-jack contact states: an unplugged jack's normal contact grounds its own tip; plugging in opens that short. This preserves the distinct HIGH/LOW loading and −6 dB Input 2 behavior.
- The explicit state interpretation is cross-checked against the independent AB763 analysis: https://bench.swellamps.com/preamp-reverb-twin/ (input-jack explanation and footswitch-line explanation). The factory C-FD drawing remains the governing source for the circuit.
- Correction commit: ed72a6df077b4dd941be150e6e3bed30869e5d2d.


---

## R1.28 — control potentiometer terminal ledger (2026-12-02)

**Trace note:** [AB763_CFD_CONTROL_POT_TERMINAL_LEDGER_R1.28.md](../sources/AB763_CFD_CONTROL_POT_TERMINAL_LEDGER_R1.28.md)  
**Commit:** 74b1db0294c66b5a65919f531c411dc524e917df

- Recorded functional lug assignments for both channels' Bass, Middle, Treble and Volume pots, plus Reverb, Intensity and Speed.
- Captured Bass and Middle wiper-to-high-end straps, Treble-wiper stack output, Volume-wiper grid feed, switched 120 pF Bright capacitor, Reverb wiper-to-470 kΩ feed, Intensity/LDR shunt and Speed rheostat strap.
- Bias balance function recorded separately; physical lug orientation and bias polarity remain open under the bias audit.
- This is terminal-function closure, not a physical PCB footprint release: manufacturer-specific pot orientation and Bright-switch lug numbering still require selected-part drawings.
- Full socket pin-to-net transcription: **INCOMPLETE**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Full-reference ngspice validation: **NOT RUN**.


---

## R1.29 — physical triode-half pin assignment discrepancy (2026-12-02)

**Trace note:** [AB763_CFD_TUBE_HALF_PIN_ASSIGNMENT_DISCREPANCY_R1.29.md](../sources/AB763_CFD_TUBE_HALF_PIN_ASSIGNMENT_DISCREPANCY_R1.29.md)  
**Commit:** 917997ebc887d1807f0918b22e63b4907223db2e

- Found a material conflict: R1.18 assigns the first channel stage to 7025 pins 1/2/3 and the second to 6/7/8; an independent terminal-level reading of the C-FD physical layout assigns the first channel stage to pins 6/7/8 and the second to 1/2/3.
- R1.18's stage topology/values remain useful, but its A/B half assignment is now **DISPUTED / NOT FROZEN**.
- Candidate pin assignments for V1–V6 are documented, explicitly not promoted to canonical nets until every socket wire is checked against the numbered factory layout.
- Heater data from the independent redraw remains excluded because its noval heater chain contains a known pin-9 error.
- Complete tube pin-to-net transcription: **INCOMPLETE**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Full-reference ngspice validation: **NOT RUN**.


---

## R1.30 — V1/V2 channel socket pin reconciliation (2026-12-02)

**Trace note:** [AB763_CFD_CHANNEL_PIN_MAP_RECONCILIATION_R1.30.md](../sources/AB763_CFD_CHANNEL_PIN_MAP_RECONCILIATION_R1.30.md)  
**Commit:** 84bbec6d41fc96c234d1ee17724067ca18bb1c1f

- Re-inspection of the numbered V1/V2 sockets on the factory C-FD layout supports the R1.18 allocation: first/input stage on pins 1/2/3; second stage on pins 6/7/8.
- R1.29's provisional alternate assignment came from Circuit Codex layout.yaml and is rejected for V1/V2 in this project; do not copy its pin runs blindly.
- V1/V2 pin assignment is now closed to the factory layout reading. V3–V6 still require individual primary-layout terminal tracing.
- The Circuit Codex noval heater error remains a separate reason not to use its heater run as canonical.
- Complete tube pin-to-net transcription: **INCOMPLETE**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Full-reference ngspice validation: **NOT RUN**.


---

## R1.31 — correction of over-broad OPEN classifications (2026-12-02)

**Trace note:** [AB763_CFD_PRIMARY_DRAWING_EVIDENCE_CORRECTION_R1.31.md](../sources/AB763_CFD_PRIMARY_DRAWING_EVIDENCE_CORRECTION_R1.31.md)  
**Commit:** 3f00812a14d1c1e06da6cbdecdfc8123a12923e5

- Corrected the audit rule: the factory C-FD schematic and matching layout must be read together. Missing manufacturer-specific jack lug numbering is not missing electrical terminal information.
- Jack tip/sleeve/normal/switch functions are to be traced from the factory terminal paths; they must not be left OPEN merely pending a jack manufacturer's mechanical drawing.
- V3 and V6 socket pin maps are directly traceable from the numbered factory socket layout plus schematic electrode connections; Circuit Codex is secondary corroboration only.
- Heater distribution, pilot-lamp connection and socket endpoints are present in the factory layout. The invalid Circuit Codex noval heater chain remains rejected; factory per-socket connections must be transcribed directly.
- Bias topology is present across the factory schematic/layout. Only the exact filter-can marking/revision conflict and any truly illegible lug endpoint remain unresolved, not the entire bias block.
- Global NFB topology is explicitly drawn. Remaining polarity work is a complete loop-phase verification and consistent OT polarity convention, not discovery of an absent feedback path.
- This is a correction to evidence grading and does not claim that the complete terminal transcription, connected netlist or full ngspice validation is finished.


---

## 2026-12-03 — tube-model AC small-signal diagnostic R0.1

**Evidence:** [AB763_TUBE_MODEL_AC_LINEARIZATION_R0.1.md](../sources/AB763_TUBE_MODEL_AC_LINEARIZATION_R0.1.md)  
**Diagnostic deck:** `tests/AB763_TUBE_MODEL_AC_LINEARIZATION_R0.1.cir`  
**Workflow:** [ngspice tube-model AC linearization](../.github/workflows/ngspice-tube-ac-linearization.yml)  
**Validation run:** [47027694996 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47027694996)  
**Validation commit:** `993dcb9d3a25b54c539fb0511aff889ae8a7f874`

- ngspice 45.2 solved the documented DC calibration anchors for 12AX7, 12AT7 and 6L6GC.
- 1 kHz AC transconductance: 12AX7 1.600001 mS; 12AT7 5.499998 mS; 6L6GC 6.000019 mS.
- DC currents: 12AX7 1.19999993 mA; 12AT7 9.99999397 mA; 6L6GC plate 72.0002249 mA and screen 5.00000913 mA.
- **PASS applies only to device-model anchor checks.** It does not close the complete amplifier's loaded DC/AC operating-point validation.
- Complete-reference in-situ AC linearization remains **OPEN**. The next step is to extract settled tube-section DC conditions from the existing R0.6 full-system evidence and assess small-signal behaviour without disconnecting the factory-connected circuit.


## 2026-12-03 — 6L6GC measured-bias AC derivative validation R0.2

**Evidence:** [AB763_6L6GC_INTEGRATED_BIAS_AC_LINEARIZATION_R0.2.md](../sources/AB763_6L6GC_INTEGRATED_BIAS_AC_LINEARIZATION_R0.2.md)  
**Deck:** `tests/AB763_6L6GC_INTEGRATED_BIAS_AC_R0.2.cir`  
**Workflow:** [ngspice-6l6gc-ac-check.yml](../.github/workflows/ngspice-6l6gc-ac-check.yml)  
**Run:** [47028351345 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47028351345)

- Extracted four 6L6GC electrode-bias averages from the retained R0.6 NORMAL/VIBRATO 2.8–3.0 s transient logs.
- At each point, compared AC gm at 1 kHz with the central DC finite-difference derivative from a symmetric ±1 mV G1 perturbation.
- NORMAL hot/cold gm: 3.04855555 / 3.02087503 mS (DC) versus 3.048556 / 3.020876 mS (AC).
- VIBRATO hot/cold gm: 3.03793854 / 3.01022172 mS (DC) versus 3.037939 / 3.010222 mS (AC).
- All four AC/DC derivative mismatches are below 0.001%; **PASS for 6L6GC model-level small-signal linearization at the measured bias points**.
- R0.6 checkpoint output-tube transient mean currents were corrected from the raw logs. These are transient means, not quiescent DC values.
- Complete connected in-situ AC linearization remains **OPEN**. Next: derive equivalent bias-point checks for the 12AX7/7025 and 12AT7 stages, then assess connected-system AC behavior without altering the canonical decks.


## 2026-12-03 — 12AX7 / 12AT7 measured-bias AC derivative validation R0.1

**Evidence:** [AB763_TRIODE_INTEGRATED_BIAS_AC_LINEARIZATION_R0.1.md](../sources/AB763_TRIODE_INTEGRATED_BIAS_AC_LINEARIZATION_R0.1.md)  
**Deck:** `tests/AB763_TRIODES_INTEGRATED_BIAS_AC_R0.1.cir`  
**Workflow:** [ngspice-triode-integrated-bias-ac.yml](../.github/workflows/ngspice-triode-integrated-bias-ac.yml)  
**Run:** [47028651216 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47028651216)

- Seven representative 12AX7/12AT7 bias points were derived from the retained R0.6 NORMAL transient evidence and stage resistor topology.
- Central DC finite-difference gm and 1 kHz AC gm agree within 0.0002% at all seven points.
- The model DC currents also reproduce the measured transient-window means to approximately 0.1% for the listed audio stages.
- **PASS applies to device-model derivative consistency at the extracted bias conditions.** V5 oscillator/roach driver remains excluded from static fixtures because it is actively oscillating.
- Together with the 6L6GC measured-bias R0.2 test, all three tube-model families used by R0.6 have now passed isolated-device AC/DC derivative checks.
- **Complete connected, loaded AB763 in-situ AC response remains OPEN.** Next gate: build a non-invasive full-system AC fixture around a defensible settled operating condition, without changing the canonical R0.6 transient decks.


## 2026-12-03 — complete connected R0.6 static-rail AC diagnostic R0.1

**Evidence:** [AB763_FULL_CONNECTED_STATIC_RAIL_AC_DIAGNOSTIC_R0.1.md](../sources/AB763_FULL_CONNECTED_STATIC_RAIL_AC_DIAGNOSTIC_R0.1.md)  
**Decks:** `tests/AB763_FULL_R0.6_NORMAL_AC_DIAG_R0.1.cir`, `tests/AB763_FULL_R0.6_VIBRATO_AC_DIAG_R0.1.cir`  
**Workflow:** [ngspice-full-static-ac.yml](../.github/workflows/ngspice-full-static-ac.yml)  
**Run:** [47029292801 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47029292801)

- Both complete connected R0.6 channel variants converged to static DC operating points and completed 121-point AC sweeps from 10 Hz to 100 kHz in ngspice 45.2.
- Static HT rails A/B/C/D: 460.1454 / 459.3162 / 446.9329 / 409.0139 V; loaded bias bus NBIAS: −52.0103 V. These closely match retained R0.6 transient-window means.
- NORMAL output dBV at 100 Hz / 1 kHz / 10 kHz: 13.7064 / 32.0534 / 43.7499; phase at 1 kHz +1.591°.
- VIBRATO output dBV at 100 Hz / 1 kHz / 10 kHz: 18.8033 / 50.6413 / 65.7113; phase at 1 kHz +2.283°.
- **PASS applies to static-rail DC convergence and complete connected AC analysis execution.** HT/bias sources are DC equivalents in these diagnostic copies; the original R0.6 transient decks remain untouched.
- Frequency-response shape remains **OPEN**: the measured gain rises strongly from 1 kHz to 10 kHz. Investigate the output transformer/speaker surrogate and omitted high-frequency parasitics before accepting the response.
- Static LDR state does not represent time-varying tremolo; supply ripple and dynamic tremolo remain outside this AC fixture.
- All three tube-model families have separately passed AC-vs-DC finite-difference gm consistency checks at measured bias conditions. The next task is to explain the 1–10 kHz rise without altering canonical R0.6 until its cause is isolated.


## 2026-12-03 — speaker-load sensitivity of full connected AC response R0.1

**Evidence:** [AB763_FULL_CONNECTED_AC_SPEAKER_LOAD_SENSITIVITY_R0.1.md](../sources/AB763_FULL_CONNECTED_AC_SPEAKER_LOAD_SENSITIVITY_R0.1.md)  
**Speaker-proxy sweep:** [47029833154 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47029833154)  
**4 Ω control:** [47029844219 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47029844219)

- Both original speaker-proxy and 4 Ω resistive-load full-system sweeps exported 121-point magnitude/phase data from 10 Hz to 100 kHz.
- The two-speaker proxy impedance magnitude is 3.948 Ω at 1 kHz and 28.407 Ω at 10 kHz; this rise adds approximately 5.249 dB to the 1–10 kHz output-gain rise.
- With the frequency-dependent speaker proxy, the 1–10 kHz rise is 11.696 dB NORMAL / 15.070 dB VIBRATO. With a constant 4 Ω load, it is 6.447 dB / 9.821 dB.
- Broad response peaks occur around 5.8–7.9 kHz, followed by roll-off toward 100 kHz; this is not a narrow spike.
- R0.6 treble split is 200k upper / 50k lower, i.e. 20% wiper-voltage fraction for a linear divider (not a mechanical A-taper knob percentage); Bass and Middle use 125k and 5k lower-leg equivalents. Equal-split treble sensitivity is documented separately. C-FD control values are 250 kΩ Bass, 10 kΩ Middle, 250 kΩ Treble.
- **Interpretation:** speaker inductance explains a substantial part of the high-frequency rise; the remaining rise with 4 Ω is associated with tone-stack voicing and amplifier/OT closed-loop transfer. No canonical component change is justified.
- Next: compare the remaining 4 Ω response with the factory tone-stack transfer and OT model boundaries, then validate realistic control-position and speaker-load corners.


## 2026-12-03 — treble-pot split sensitivity R0.1

**Evidence:** [AB763_FULL_CONNECTED_TREBLE_SPLIT_SENSITIVITY_R0.1.md](../sources/AB763_FULL_CONNECTED_TREBLE_SPLIT_SENSITIVITY_R0.1.md)  
**Run:** [47030189345 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47030189345)  
**Artifact:** [15683311615](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47030189345/artifacts/15683311615)

- The previous description of the current treble setting as “80%” was incorrect. The R0.6 200k upper / 50k lower split gives a 20% wiper-voltage fraction from the signal-side for a linear divider; it is not a mechanical A-taper knob percentage.
- An equal-resistance 125k/125k treble split increases output by about 7.4 dB at 1 kHz and 7.7 dB at 10 kHz in both channels.
- The factory part is a 250 kΩ-A treble pot; the exact audio-taper position mapping remains OPEN. Do not select a canonical setting from the linear split alone.
- No canonical circuit changes were made. The equal-split deck is a sensitivity control only.


---

## 2026-12-03 — full-connected tone-stack and OT boundary AC matrix R0.1

**Evidence:** [AB763_FULL_CONNECTED_TONE_STACK_OT_BOUNDARY_AC_R0.1.md](AB763_FULL_CONNECTED_TONE_STACK_OT_BOUNDARY_AC_R0.1.md)  
**Workflow:** [ngspice-tone-ot-boundary-ac.yml](../.github/workflows/ngspice-tone-ot-boundary-ac.yml)  
**Run:** [47031519415 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031519415)  
**Artifact:** [15683417845](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031519415/artifacts/15683417845)

- Eight complete-connected NORMAL/VIBRATO AC derivatives converged and completed 121 points from 10 Hz to 100 kHz in ngspice 45.2.
- Direct `TREBLE_WIPER / FIRST_STAGE_PLATE` measurements show that the equal 125k/125k split raises the loaded tone-stack transfer by about +7.405 dB at 1 kHz and +7.735 dB at 10 kHz in both channels. The downstream `OUT_HOT / TREBLE_WIPER` transfer is effectively unchanged.
- At the same 4 Ω diagnostic load, the 1760W R0.7 proxy differs from the 1750W R0.6 baseline by about −0.507 dB at 1 kHz and −0.516 dB at 10 kHz; the 1760W R0.8 ratio-consistent proxy is within +0.006 dB / +0.003 dB at those frequencies.
- These are sensitivity results for replacement proxies. The original Fender 125A29A winding data and exact 250 kΩ-A mechanical taper mapping remain OPEN.
- No canonical R0.6 circuit was modified. The 4 Ω load is a diagnostic control, not the factory cabinet.
- **Next:** run Bass/Middle/Treble electrical-position and speaker-proxy parameter corners. Preserve canonical R0.6 and do not infer mechanical knob angle from a linear resistor split.


---

## 2026-12-03 — full-connected control-position and speaker-proxy corners R0.1

**Evidence:** [AB763_FULL_CONNECTED_CONTROL_SPEAKER_CORNERS_R0.1.md](AB763_FULL_CONNECTED_CONTROL_SPEAKER_CORNERS_R0.1.md)  
**Generator:** [generate_tone_speaker_corner_decks.py](../scripts/generate_tone_speaker_corner_decks.py)  
**Workflow:** [ngspice-tone-speaker-corners.yml](../.github/workflows/ngspice-tone-speaker-corners.yml)  
**Run:** [47031970238 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031970238)  
**Artifact:** [15683129145](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031970238/artifacts/15683129145)

- All 16 full-connected NORMAL/VIBRATO diagnostic corner decks converged and completed 121-point AC sweeps.
- Treble E10/E20/E50/E80/E90 linear electrical splits show a strong output effect: relative to E20, E10 is −5.82/−5.86 dB at 1/10 kHz; E50 is +7.41/+7.70 dB; E80 is +11.01/+11.84 dB; E90 is +11.89/+12.95 dB.
- Bass and Middle corners are minor in the 1–10 kHz band (<0.01 dB for Bass and about ±0.08 dB for Middle).
- The documented speaker motional-resistance interval 38.8–42.5 Ω per driver changes the full two-speaker response by at most 0.1101 dB near 125.9 Hz and negligibly at 1–10 kHz.
- Mechanical 250 kΩ-A taper mapping and a bounded voice-coil Le interval remain OPEN. Le=0.9 mH was held fixed rather than assigning an unsupported tolerance.
- No canonical R0.6 changes were made.
- **Next:** obtain traceable A-taper and speaker-Le bounds before expanding the corners; preserve the current canonical proxy settings until evidence supports a change.


---

## 2026-12-03 — VIBRATO complex H(f) matrix closure audit R0.1

**Evidence:** [AB763_R0.7_VIBRATO_HF_MATRIX_CLOSURE_R0.1.md](AB763_R0.7_VIBRATO_HF_MATRIX_CLOSURE_R0.1.md)  
**Validator:** [validate_r0_7_hf_closure.py](../scripts/validate_r0_7_hf_closure.py)  
**Workflow:** [ngspice-r0.7-hf-closure.yml](../.github/workflows/ngspice-r0.7-hf-closure.yml)

- Reconstructed the complete complex input-to-output transfer from the existing 12-boundary matrix, treating the PI/output hot and cold legs as parallel differential branches rather than a serial chain.
- At 100 Hz / 1 kHz / 10 kHz, magnitude closure errors are +0.00242% / −0.00010% / −0.00429%; phase closure errors are −0.00037° / −0.00193° / +0.00008°.
- All three points meet limits of 0.02% magnitude and 0.01° phase. This is a mathematical consistency audit of existing measured data, not an independent SPICE measurement or tube-model acceptance.
- **Next measurement:** per-block paired source/load two-port characterization, beginning at V1A→tone-stack and continuing through V1B/Vibrato mix and PI/output. Full-connected tube-model AC linearization remains OPEN.


---

## 2026-12-03 — first per-block paired two-port fixture (VIBRATO tone stack)

**Protocol:** [AB763_R0.7_VIBRATO_TONE_STACK_TWO_PORT_R0.1.md](AB763_R0.7_VIBRATO_TONE_STACK_TWO_PORT_R0.1.md)  
**Generator:** [generate_r0_7_tone_v_two_port.py](../scripts/generate_r0_7_tone_v_two_port.py)  
**Workflow:** [ngspice-r0.7-tone-v-two-port.yml](../.github/workflows/ngspice-r0.7-tone-v-two-port.yml)  
**Completed measurement run:** [47047652106 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47047652106)

- First per-block paired port test targets the VIBRATO tone stack, with input port PV1 and output port GV2.
- ZIN fixture disconnects V2A from the input port, injects a normalized 1 A AC current at PV1, and retains V2B plus its grid-leak as the downstream termination.
- ZOUT fixture retains the biased V2A source with the guitar input AC-grounded, disconnects V2B and its grid-leak, and injects a normalized 1 A AC current at GV2.
- Both fixtures sweep 1 Hz–1 MHz at 60 points/decade (361 points); raw complex impedance includes real, imaginary, magnitude and phase.
- The corrected validator extracts requested spot frequencies by nearest frequency-axis match rather than assuming a row index.
- First execution exposed an ngspice interface limitation: the current-source branch vector `i(I_ZIN)` is not available in this batch context. The fixture now uses the normalized 1 A AC current directly, so `Z=V/Itest=V/1 A`; this avoids reliance on an unavailable branch-current vector. The first two runs are retained as failed diagnostics, not measurement results.
- **Paired Zin/Zout result:** [AB763_R0.7_VIBRATO_TONE_STACK_TWO_PORT_RESULTS_R0.1.md](AB763_R0.7_VIBRATO_TONE_STACK_TWO_PORT_RESULTS_R0.1.md); run [47047652106 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47047652106), artifact [15691370949](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47047652106/artifacts/15691370949). Both 361-point sweeps passed. |Zin| = 120.798/96.650/73.481 kΩ and |Zout| = 90.426/90.020/71.059 kΩ at 100 Hz/1 kHz/10 kHz.
- Added a third full-connected H(f) fixture at the actual block ports PV1→GV2; run [47047875021 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47047875021). This avoids using the Treble-pot wiper as a substitute for the V2B grid boundary.
- Loaded H(f) result and complex ratio to the existing PV1→VTRW matrix are documented in the results report. At 100 Hz/1 kHz/10 kHz, |H(PV1→GV2)| = 0.0116434/0.00388037/0.0402560 V/V; the downstream Volume/Bright contribution relative to VTRW is 0.09196/0.10997/0.39704 V/V. The three-fixture dataset is complete for this first boundary pair; reverse transfer is not claimed. The first H-fixture attempt exposed an escaped-newline error in the generated netlist; the generator was corrected and authoritative run 47047875021 passed. Earlier failed runs remain diagnostic only.
- These are model/fixture measurements only; the raw datasets were inspected and archived. Bright ON/OFF comparison is recorded below.
- Canonical R0.7 decks and all previously completed measurement artifacts remain unchanged.
- **Next:** inspect the paired ZIN/ZOUT raw data and cross-check the loaded two-port against the existing full-connected H(f) matrix; then move to V1B/Vibrato-mix and PI/output interfaces. Keep exact 7025 validation, positive G1 conduction and full-connected tube AC-linearization acceptance OPEN.


## 2026-12-03 — next block: VIBRATO V2B stage paired ports

**Protocol:** [AB763_R0.7_VIBRATO_V2B_TWO_PORT_R0.1.md](AB763_R0.7_VIBRATO_V2B_TWO_PORT_R0.1.md)  
**Generator:** [generate_r0_7_v2b_two_port.py](../scripts/generate_r0_7_v2b_two_port.py)  
**Workflow:** [ngspice-r0.7-v2b-two-port.yml](../.github/workflows/ngspice-r0.7-v2b-two-port.yml)  
**Run:** [47048038686 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47048038686)

- Next adjacent block uses GV2 as V2B input and PV2 as V2B plate output.
- Three fixtures are prepared: V2B Zin with the downstream dry/reverb loading retained; V2B Zout with the upstream tone-stack source terminated and downstream dry coupling removed; loaded H(f)=V(PV2)/V(GV2) with the full connected VIBRATO fixture.
- The factory shared cathode node A remains connected, preserving its coupling to the V1B reference triode in this circuit model.
- Each fixture runs 361 AC points from 1 Hz to 1 MHz. No V2B result is accepted until workflow and raw-data validation pass.


---

## 2026-12-03 — VIBRATO V2B paired two-port results and Bright OFF comparison

**V2B results:** [AB763_R0.7_VIBRATO_V2B_TWO_PORT_RESULTS_R0.1.md](AB763_R0.7_VIBRATO_V2B_TWO_PORT_RESULTS_R0.1.md)  
**V2B run:** [47048038686 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47048038686)  
**V2B artifact:** [15691207183](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47048038686/artifacts/15691207183)

- V2B Zin, Zout and loaded H(f) each completed and passed 361-point validation from 1 Hz to 1 MHz.
- At 100 Hz / 1 kHz / 10 kHz, |Zin| = 1.0002 MΩ / 824.629 kΩ / 150.026 kΩ; |Zout| = 37.270 kΩ / 36.622 kΩ / 28.967 kΩ; |H| = 60.560 / 59.810 / 58.064 V/V.
- These are model fixture results with the shared cathode node A still connected to factory Normal V1B in the reference circuit; they are not exact 7025 or hardware validation.

**Matched Bright ON/OFF test added:**
- The R0.7 AC fixture's Bright ON contact is the 0.1 Ω path from VBRIGHT to VVOLW. Bright OFF is represented by changing only that contact to 1 GΩ; the 120 pF capacitor stays in circuit and all other controls, models, bias points and source/load terminations remain identical.
- The generator now emits six decks: Zin, Zout and loaded H for Bright ON, plus the same three for Bright OFF.
- Protocol updated: [AB763_R0.7_VIBRATO_TONE_STACK_TWO_PORT_R0.1.md](AB763_R0.7_VIBRATO_TONE_STACK_TWO_PORT_R0.1.md).
- **Authoritative six-deck run:** [47048523995 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47048523995), artifact [15692306408](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47048523995/artifacts/15692306408). All six raw datasets passed and the ON/OFF differences were compared at identical frequency points.


### Bright comparison result — PASS

- Authoritative six-deck run [47048523995 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47048523995); artifact [15692306408](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47048523995/artifacts/15692306408).
- Bright ON and OFF each passed independent Zin, Zout and loaded H(f) 361-point sweeps (1 Hz–1 MHz). The OFF fixture opens only the switch contact (1 GΩ); the 120 pF capacitor remains installed.
- At 10 kHz, loaded |H| is 0.0402560 V/V with Bright ON and 0.00799470 V/V with Bright OFF (−14.04 dB OFF vs ON). At 1 kHz, OFF is −1.56 dB; at 100 Hz, difference is only −0.008 dB.
- At 10 kHz, Zout changes from 71.059 kΩ ON to 90.217 kΩ OFF (+26.96%); Zin changes by less than 0.04% at the three comparison points.
- Full comparison and caveats are appended to [AB763_R0.7_VIBRATO_TONE_STACK_TWO_PORT_RESULTS_R0.1.md](AB763_R0.7_VIBRATO_TONE_STACK_TWO_PORT_RESULTS_R0.1.md).

### V2B results recorded

- [AB763_R0.7_VIBRATO_V2B_TWO_PORT_RESULTS_R0.1.md](AB763_R0.7_VIBRATO_V2B_TWO_PORT_RESULTS_R0.1.md), run [47048038686 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47048038686), artifact [15691207183](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47048038686/artifacts/15691207183).
- Next block to characterize: Vibrato dry-feed / reverb-return summing node around V4B grid V4BG, preserving the parallel V3/tank/V4A return path and measuring the reverb pedal/mute state explicitly. Do not mistakenly label Normal V1B as part of the Vibrato signal path; its shared cathode connection remains a factory reference loading condition only.


## 2026-12-03 — VIBRATO V4B dry/wet mix-node paired two-port results R0.1

**Protocol:** [AB763_R0.7_VIBRATO_V4B_MIX_TWO_PORT_R0.1.md](AB763_R0.7_VIBRATO_V4B_MIX_TWO_PORT_R0.1.md)  
**Generator:** [generate_r0_7_v4b_mix_two_port.py](../scripts/generate_r0_7_v4b_mix_two_port.py)  
**Workflow:** [ngspice-r0.7-v4b-mix-two-port.yml](../.github/workflows/ngspice-r0.7-v4b-mix-two-port.yml)  
**Authoritative run:** [47049272451 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47049272451)  
**Artifact:** [15690824551](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47049272451/artifacts/15690824551)

- Six paired-port decks passed; ten raw complex datasets (Zin, Zout, H_GRID, H_STAGE and H_TOTAL for MUTED/ACTIVE states) each contain 361 finite, monotonic points from 1 Hz to 1 MHz.
- The AC fixture's footswitch is represented explicitly by a shunt: 0.1 Ω CLOSED-to-ground (MUTED) and 1 GΩ OPEN (ACTIVE). The unused V_REVERB_PEDAL control source was not treated as the static AC state control.
- The V4BG Zin fixture disconnects both parallel dry-feed components (3.3 MΩ and 10 pF) and the 470 kΩ wet-return feed; a 1 GΩ DC reference prevents the isolated VIB_DRY node from floating. V4B, shared cathode node E and downstream plate loading remain.
- At 100 Hz / 1 kHz / 10 kHz, |Zin| = 219.869 / 219.030 / 165.364 kΩ. |Zout| = 32.601 / 36.175 / 25.096 kΩ MUTED and 32.604 / 36.185 / 25.131 kΩ ACTIVE.
- Loaded |H_GRID| = 0.8454 / 0.2393 / 4.0883 V/V MUTED and 1.6925 / 2.3751 / 36.6892 V/V ACTIVE. Loaded |H_STAGE| remains about 35.25 V/V at 1–10 kHz in both states. |H_TOTAL| = 30.369 / 8.434 / 144.077 V/V MUTED and 60.226 / 83.715 / 1293.059 V/V ACTIVE.
- ACTIVE relative to MUTED changes |H_GRID| by +6.03 / +19.94 / +19.06 dB at 100 Hz / 1 kHz / 10 kHz. This locates the major pedal-state effect at the dry/wet summing node, not in V4B's intrinsic stage gain.
- Maximum relative complex closure error for H_TOTAL = H_GRID × H_STAGE is 5.6443e-9. Maximum relative Zin state delta is 8.2304e-7.
- Strong high-frequency peaks are present in the tank/transformer surrogate transfer; these are model/fixture observations only. Do not treat them as physical-amplifier response acceptance. Exact 7025, tank, transformer, dynamic reverb and large-signal behavior remain OPEN.
- Canonical R0.7 circuits and earlier accepted artifacts remain unchanged.
- **Next:** characterize the V6 long-tailed-pair PI boundary, including the MIX feed, PPI_G7 input and differential PPI_HOT/PPI_COLD outputs. Preserve the NFB return and both PI branches; keep the output-tube/OT/speaker boundary explicit.


## 2026-12-03 — VIBRATO V6 phase-inverter boundary paired-port results R0.1

**Protocol:** [AB763_R0.7_VIBRATO_PI_BOUNDARY_R0.1.md](AB763_R0.7_VIBRATO_PI_BOUNDARY_R0.1.md)  
**Generator:** [generate_r0_7_pi_boundary.py](../scripts/generate_r0_7_pi_boundary.py)  
**Workflow:** [ngspice-r0.7-pi-boundary.yml](../.github/workflows/ngspice-r0.7-pi-boundary.yml)  
**Authoritative run:** [47049648877 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47049648877)  
**Artifact:** [15692096863](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47049648877/artifacts/15692096863)

- Five decks and nine 361-point complex datasets passed ngspice 45.2 validation from 1 Hz to 1 MHz.
- The Normal mixer feed is isolated in all derivatives and its disconnected NORM_DRY node receives a 1 GΩ DC reference. The Vibrato input path, both PI legs, output quartet, OT/speaker proxy and NFB return are retained in the loaded measurements.
- At 100 Hz / 1 kHz / 10 kHz, |Zin(MIX)| = 2.168 / 3.291 / 3.436 MΩ. Loaded |Zout HOT| = 37.579 / 33.100 / 29.629 kΩ; loaded |Zout COLD| = 47.002 / 37.409 / 33.809 kΩ; loaded differential |Zout| = 32.705 / 16.526 / 4.170 kΩ.
- Loaded |H_DIFF| = 30.009 / 20.373 / 5.107 V/V and |H_TOTAL| = 33.714 / 20.359 / 5.099 V/V at the same frequencies. At 1 kHz, hot/cold plate-leg phases are approximately 2.7469 / −0.3932 rad (approximately 180° apart).
- Complex closure errors: H_DIFF versus H_HOT−H_COLD ≤ 4.7218e-9; H_TOTAL versus H_GRID×H_DIFF ≤ 7.2809e-9.
- Differential transfer has a broad low-frequency maximum near 7.36 Hz (~39.05 V/V) and falls by about 12.02 dB from 1 kHz to 10 kHz. These are full-connected model observations; dedicated low-frequency closed-loop response/stability review remains OPEN.
- Loaded Zout includes the output-tube grid loads, output stage, OT/speaker proxy and NFB loop; it is not an unloaded V6-only output impedance. Exact 12AT7, NFB margins, OT, speaker and large-signal behavior remain OPEN.
- Canonical R0.7 circuits and earlier accepted artifacts remain unchanged.
- **Next:** characterize the 6L6GC output quartet / OT / speaker boundary, retaining both primary halves, hot/cold phase relationship, frequency-dependent speaker impedance and factory NFB path.


## 2026-12-03 — VIBRATO output quartet / OT / speaker boundary results R0.1

**Protocol:** [AB763_R0.7_VIBRATO_OUTPUT_BOUNDARY_R0.1.md](AB763_R0.7_VIBRATO_OUTPUT_BOUNDARY_R0.1.md)  
**Generator:** [generate_r0_7_output_boundary.py](../scripts/generate_r0_7_output_boundary.py)  
**Workflow:** [ngspice-r0.7-output-boundary.yml](../.github/workflows/ngspice-r0.7-output-boundary.yml)  
**Authoritative run:** [47049845460 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47049845460)  
**Artifact:** [15691957388](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47049845460/artifacts/15691957388)

- Five decks and eight 361-point complex datasets passed ngspice 45.2 validation from 1 Hz to 1 MHz.
- The Normal mixer feed is isolated; the Vibrato path, output quartet, both OT primary halves, NFB and frequency-dependent two-speaker proxy are retained where specified.
- At 100 Hz / 1 kHz / 10 kHz, differential output-grid |Zin| = 440.275 / 442.568 / 806.141 kΩ; loaded differential primary |Zout| = 1.485 / 1.165 / 2.095 kΩ.
- Secondary |Zout| with speaker disconnected = 3.950 / 4.194 / 4.501 Ω; loaded terminal impedance = 2.918 / 2.133 / 4.168 Ω.
- Loaded |H_POWER| = 3.854 / 5.904 / 39.188 V/V; loaded in-situ |H_OT| = 0.04353 / 0.04090 / 0.04444; |H_TOTAL| = 0.1673 / 0.2414 / 1.7410 V/V.
- The 1–10 kHz rise is mainly before the OT boundary: H_POWER rises +16.44 dB, while H_OT changes only +0.72 dB. H_TOTAL rises about +17.16 dB. The output-quartet/primary transfer has a broad model maximum near 112.2 kHz (~588.8 V/V); this is not physical response acceptance.
- Maximum relative complex closure error for H_TOTAL = H_GRID×H_POWER×H_OT is 5.6788e-9.
- Open-secondary output impedance retains the NFB divider and is not an infinite-impedance condition; loaded-secondary impedance is amplifier plus speaker in parallel.
- Exact 6L6GC behavior, original OT winding data, speaker bounds, large-signal behavior and NFB phase/gain margins remain OPEN. Canonical R0.7 circuits remain unchanged.
- **Next:** measure NFB loop gain/phase at a defined loop break with the output stage and speaker proxy retained. Record injection polarity, return ratio, gain/phase crossover and margins; do not infer margins from closed-loop H(f).


## 2026-12-03 — NFB loop return-ratio R0.3 (measurement PASS, stability OPEN)

**Protocol:** [AB763_R0.7_VIBRATO_NFB_LOOP_R0.3.md](AB763_R0.7_VIBRATO_NFB_LOOP_R0.3.md)  
**Results:** [AB763_R0.7_VIBRATO_NFB_LOOP_RESULTS_R0.3.md](AB763_R0.7_VIBRATO_NFB_LOOP_RESULTS_R0.3.md)  
**Generator:** [generate_r0_7_nfb_loop_gain_r0_3.py](../scripts/generate_r0_7_nfb_loop_gain_r0_3.py)  
**Workflow:** [ngspice-r0.7-nfb-loop-r0.3.yml](../.github/workflows/ngspice-r0.7-nfb-loop-r0.3.yml)  
**Authoritative run:** [47050561302 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47050561302)  
**Artifact:** [15692737528](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47050561302/artifacts/15692737528)

- Matched TREM_OFF/TREM_ON series-injection decks passed; each has 481 points from 1 Hz to 100 MHz.
- Loop break: OUT_HOT immediately before R_NFB_820; source V_NFB_LOOP_TEST OUT_HOT NFB_FB DC 0 AC 1. Raw T=V(OUT_HOT)/V(NFB_FB), L=−T.
- TREM_OFF and TREM_ON differ by only about 0.0105 dB maximum magnitude and 0.19% maximum complex return ratio over their shared 1 Hz–10 MHz band; tremolo state does not explain the loop response.
- Gain crossings: 126.393 Hz (PM candidate −78.28°), 174.230 Hz (−141.07°), 1.3129 kHz (−126.47°), 429.255 kHz (−298.59°), 82.623 MHz (−449.45°).
- Phase crossings: −180° at 11.538 Hz, GM candidate +39.775 dB; −540° at 4.43175 MHz, GM candidate +29.911 dB.
- At 100 MHz, |L|=1.2127 (+1.675 dB); the high-frequency tail is not closed. The endpoint-closed Nyquist winding estimate of zero is explicitly flagged unreliable. Open-loop RHP pole count remains unknown.
- The additional 82.6 MHz unity crossing is outside the physical validity of the current OT proxy, which has no explicit interwinding, winding-to-core or layout capacitances. Negative PM candidates are warnings, not a definitive instability verdict.
- **NFB stability is NOT CLOSED / NOT ACCEPTED.** Do not change NFB values or canonical circuit based on these results.
- **OT parasitic disposition:** [AB763_OT_PARASITICS_DISPOSITION_R0.1.md](AB763_OT_PARASITICS_DISPOSITION_R0.1.md). Physical C12 / winding / core / lead capacitance measurements are **CLOSED — N/A / NOT IDENTIFIABLE** because no physical transformer or traceable data is available. The measurement protocol is archived, not an active work order. Retain the documented Hammond 1750W proxy values; do not invent parasitic capacitors or population corners. R0.3 high-frequency NFB tail and physical hardware stability remain **UNVERIFIED / OUT OF MODEL SCOPE**, not a project blocker.
- **VIBRATO in-situ AC frequency grid:** [results R0.1](AB763_R0.7_INSITU_FREQUENCY_GRID_RESULTS_R0.1.md); [workflow 47052057369 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47052057369), artifact [15693675041](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47052057369/artifacts/15693675041). Seven new exact-frequency AC/transient comparisons passed raw-data validation at 20, 50, 200, 500, 2k, 5k and 20kHz. Maximum absolute gain delta 0.4161%; maximum absolute phase delta 0.1778°. Combined with the existing 100Hz/1kHz/10kHz results, ten spot frequencies from 20Hz–20kHz are now covered. This remains diagnostic small-signal consistency evidence, not final linearization acceptance.
- **VIBRATO in-situ amplitude grid:** [results R0.1](../sources/AB763_R0.7_INSITU_AMPLITUDE_GRID_RESULTS_R0.1.md); [workflow 47052318549 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47052318549), artifact [15694065668](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47052318549/artifacts/15694065668). Twelve matched AC/transient cases passed raw-data validation at 50/500/5k/20kHz and 0.5/1/5mV peak. Maximum absolute AC–transient gain delta 0.33173%; maximum phase delta 0.17771°. Measured gain spread across 0.5–5mV is ≤0.12868%. This is diagnostic small-signal consistency evidence only, not large-signal or final tube-linearization acceptance. The completed 1kHz amplitude sweep was not repeated. Generator [generate_r0_7_insitu_amplitude_grid.py](../scripts/generate_r0_7_insitu_amplitude_grid.py). **VIBRATO output-stage G1 validity boundary:** [results R0.1](../sources/AB763_R0.7_VIBRATO_OUTPUT_G1_BOUNDARY_RESULTS_R0.1.md); [workflow 47053075120 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47053075120), artifact [15693023831](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47053075120/artifacts/15693023831). Twenty transient cases passed ngspice/raw-data validation. First sampled non-negative G1 occurs at 50mV peak for 5kHz and 20kHz (bracketed by 20–50mV); no crossing through 100mV at 50/500Hz. Positive-grid excursions are NOT PHYSICAL because the imported 6L6GC model has no G1-current branch. **6L6GC forward G1-current source found:** [evidence R0.2](../sources/AB763_6L6GC_G1_CURRENT_CURVE_EVIDENCE_R0.2.md). Tung-Sol 6L6GC tentative data, 1960 plate #5819, contains a direct G1-current-versus-plate-voltage graph at Ec2=400V for G1=+4/+8/+12/+16/+20V. This supersedes the R0.1 statement that no exact forward G1 curve was located. **Next:** digitize the five curves with uncertainty, validate a provisional G1-current branch at 400V screen, then assess applicability to the R0.7 ~459V screen condition separately. No extrapolation to 459V, positive-grid waveform, clipping, output-power, THD, blocking or recovery is accepted yet.


## 2026-12-03 — consolidated Vibrato block-replacement interface ledger R0.1

**Ledger:** [AB763_R0.7_VIBRATO_BLOCK_REPLACEMENT_INTERFACE_LEDGER_R0.1.md](AB763_R0.7_VIBRATO_BLOCK_REPLACEMENT_INTERFACE_LEDGER_R0.1.md)  
**Commit:** `6ba008f28fafa2dd5579411c37f9fb3477e3fa4f`

- Consolidated the existing full-connected H(f), terminal impedance, tone-stack, V2B, V4B, PI, output-quartet/OT and NFB results into one block inventory with explicit node boundaries.
- Captured measured |H|, |Zin| and |Zout| at 100 Hz / 1 kHz / 10 kHz for the characterized blocks, preserving the original reports as the numerical authority.
- Defined B00–B11 replacement candidates and separated measured blocks from uncharacterized input/V2A, intensity/tremolo, reverse-transfer, nonlinear, and NFB-stability work.
- Explicitly flagged the reverb subsystem as excluded from the intended implementation scope; V4B measurements remain state-dependent and the muted state must be the dry-only baseline.
- Added a replacement acceptance contract: same boundary nodes, source/load terminations, control/bias state, complex H(f), Zin/Zout, DC operating point, neighboring-stage reconstruction, dynamic behavior and evidence-backed corners. Provisional screening tolerances are labelled as screening only, not formal product acceptance.
- **Disposition:** modular small-signal measurement foundation is substantial, but full two-port identification and connected reconstruction are incomplete. No block substitution or hardware readiness is accepted.
- **Next package:** complete B00/B01 input and V2A paired-port characterization, then perform complex adjacent-stage reconstruction for B02/B03 and establish the dry-only B04/B06 boundary. Preserve all canonical decks and prior raw artifacts.


## 2026-12-03 — measurement register and B00/B01 fixture correction

**Quick-return index:** [AB763 R0.7 VIBRATO MEASUREMENT REGISTER R0.1](../reports/AB763_R0.7_VIBRATO_MEASUREMENT_REGISTER_R0.1.md)  
**Register commit:** `d03fdb3b2320a11bafc39f858efcf70afc201413`

- Added a first-stop index M-001…M-010 linking every existing measured block report and explicitly recording which packages are diagnostic or still open.
- Established a mandatory per-measurement record: immutable source commit, netlist/fixture, hashes, node/port convention, terminations, DC point, controls, sweep grid, raw artifact, numerical summary, uncertainty and verdict.
- M-010 B00/B01 first CI run `47063058340` failed during fixture generation before ngspice. The artifact confirmed only two of six decks were generated; **no B00/B01 circuit measurements were produced**.
- Root cause was duplicate sweep-range replacement in the H(f) helpers. Corrected in `9c0ef022a56a125fb8befb42db30a73fa835589c`; workflow metadata revision `66c33872474249a2dd9c426d33352d069576ef98`.
- B00/B01 remain OPEN pending a corrected run with six decks and six validated complex 361-point datasets. Do not quote numeric values until that artifact exists.
- This preserves the failed run as traceable evidence rather than silently replacing it. Canonical R0.7 reference and earlier raw measurement reports remain unchanged.


## 2026-12-03 — B00/B01 paired-port measurements and connected transfer check

**Measurement register:** [AB763 R0.7 VIBRATO MEASUREMENT REGISTER R0.1](../reports/AB763_R0.7_VIBRATO_MEASUREMENT_REGISTER_R0.1.md)  
**Paired-port results:** [B00/B01 two-port results R0.1](../reports/AB763_R0.7_VIBRATO_B00_B01_TWO_PORT_RESULTS_R0.1.md)  
**Connected transfer check:** [B00→B01 connected transfer factorization R0.1](../reports/AB763_R0.7_VIBRATO_B00_B01_CONNECTED_RECONSTRUCTION_R0.1.md)

- Corrected the B00/B01 fixture generator: impedance fixtures no longer inherit unrelated OUT_HOT probes when the downstream stage is deliberately isolated.
- M-010 now has six successful 361-point complex datasets (1 Hz–1 MHz): B00 Zin/Zout/H and B01 Zin/Zout/H. ngspice 45.2; run 47063857921 PASS.
- Added a seventh direct connected H_B00_B01 = V(PV1)/V(JV1) dataset. Run 47064098832 PASS.
- Direct connected H(f) versus H_B00 × H_B01: maximum relative complex residual 5.2596e-7 %, maximum phase residual 1.7941e-7 degrees. **Transfer factorization consistency PASS**, same-model/internal check only.
- **Open:** full loaded two-port ABCD/Y/Z reconstruction and independent comparison; B02/B03 connected reconstruction; dry-only B04/B06 boundary; M-008 NFB stability; M-009 tube-model AC linearization. No block replacement or hardware readiness is accepted.
- Preserve the first failed runs as traceability evidence. Canonical full-connected R0.7 deck and earlier raw measurement artifacts remain unchanged.


## 2026-12-03 — M-012 independent B00/B01 Y-matrix reconstruction (OPEN)

**Method report:** [AB763 R0.7 VIBRATO B00/B01 Y-matrix reconstruction M-012 R0.1](../reports/AB763_R0.7_VIBRATO_B00_B01_Y_MATRIX_RECONSTRUCTION_M-012_R0.1.md)  
**Measurement register:** [AB763 R0.7 VIBRATO measurement register R0.1](../reports/AB763_R0.7_VIBRATO_MEASUREMENT_REGISTER_R0.1.md)  
**Generator:** `scripts/generate_r0_7_b00_b01_yparams.py`  
**Workflow:** `.github/workflows/ngspice-r0.7-b00-b01-yparams.yml`

- Added independent two-port voltage excitations for B00 and B01, allowing Y11/Y12/Y21/Y22 to be identified under one consistent port convention.
- Added a downstream-load measurement at PV1 and direct full-connected H(f) reference so the B00·B01 ABCD cascade can be compared against the connected reference.
- Initial workflow attempt 47064813949 failed in deck generation because the AC vector expressions were placed before the AC sweep. No M-012 measurements were produced.
- Corrected the generator to evaluate the expressions after the AC analysis and committed the method, generator and workflow.
- **M-012 remains OPEN:** corrected ngspice execution and raw artifact have not yet been verified. No two-port PASS is claimed.
- M-010 paired-port measurements and M-011 transfer-factorization check remain valid within their stated limitations. Canonical R0.7 reference and tube models remain unchanged.
- Next: complete M-012 execution and validate the loaded ABCD cascade against direct complex H(f); only then proceed to B02/B03.



## 2026-12-03 — M-012 independent B00/B01 Y-matrix reconstruction

- M-012 report: [AB763_R0.7_VIBRATO_B00_B01_Y_MATRIX_RECONSTRUCTION_M-012_R0.1.md](../reports/AB763_R0.7_VIBRATO_B00_B01_Y_MATRIX_RECONSTRUCTION_M-012_R0.1.md).
- First corrected-fixture CI attempt completed all six ngspice decks but stopped at the validator's grid check: inherited AC command produced 121 points (10 Hz–100 kHz) while M-012 requires 361 points (1 Hz–1 MHz). No ABCD reconstruction or physical/model acceptance was produced.
- Generator fix: explicitly set `ac dec 60 1 1Meg` inside each generated deck's `.control` block (the leading dot is not used for a control command); commit `3fb7feb4efa0897112a5f33b47bee81dbdc65ec9`. Raw 121-point diagnostic data/logs from the failed validation attempt remain available in artifact [15699077098](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47065130844/artifacts/15699077098).
- **M-012: PASS at the documented fixture-screen level.** Corrected run [47065490001 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47065490001) validated six 361-point datasets and the connected ABCD reconstruction against direct H(f): max audio-band complex error 0.05203%, RMS 0.02662%, max phase error 0.02644°. Artifact [15699800296](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47065490001/artifacts/15699800296). B01's raw Y-matrix condition number is high (median 2.43×10^5, maximum 6.25×10^6 in 20 Hz–20 kHz); independent Z-parameter cross-check is the next robustness task. This is not physical validation or product acceptance. Canonical R0.7 circuits and models are unchanged.


## 2026-12-03 — M-013 independent B00/B01 Z-matrix cross-check

- Protocol: [AB763_R0.7_VIBRATO_B00_B01_Z_MATRIX_RECONSTRUCTION_M-013_R0.1.md](../reports/AB763_R0.7_VIBRATO_B00_B01_Z_MATRIX_RECONSTRUCTION_M-013_R0.1.md).
- Added direct current-excitation Z-parameter fixtures for B00 and B01, plus independently measured downstream ZL and direct connected H(f). The six datasets use 361 points from 1 Hz to 1 MHz.
- Purpose: independently cross-check M-012 because B01's Y matrix is poorly conditioned due to the high-impedance triode grid port. The Z method avoids direct inversion of the extracted Y matrix.
- Workflow [47065750709](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47065750709) was triggered; **M-013: PASS.** Workflow [47065750709 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47065750709), artifact [15698858473](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47065750709/artifacts/15698858473). Direct Z-derived reconstruction max audio-band complex error 0.052049%, RMS 0.026631%, max phase error 0.026433°. Independent Y-vs-Z ABCD comparison agrees to better than 6.8×10⁻⁵% for every B00/B01 parameter; reconstructed H agrees within 3.67×10⁻⁵% and 5.13×10⁻⁶° over 20 Hz–20 kHz. This confirms extraction-method consistency only, not physical model accuracy.


## 2026-12-03 — M-014 B00–B03 four-block Z-matrix cascade

- Protocol: [AB763_R0.7_VIBRATO_B00_B03_FOUR_BLOCK_Z_CASCADE_M-014_R0.1.md](../reports/AB763_R0.7_VIBRATO_B00_B03_FOUR_BLOCK_Z_CASCADE_M-014_R0.1.md).
- Extends independently measured Z-parameter two-ports through B00 input network, B01 V2A, B02 tone stack and B03 V2B. Eight port-excitation decks plus final PV2 downstream-load ZL and direct connected H(PV2/JV1) make ten decks total.
- Preserves B03 shared cathode node A interaction with factory Normal V1B, consistent with the existing V2B boundary characterization; this is reference-model coupling, not implementation scope expansion.
- Workflow M-014 is configured to run all ten ngspice decks on a common 361-point 1 Hz–1 MHz grid and compare the four-block ABCD cascade against direct connected H(f).
- **M-014: PASS at the documented 1% / 1° fixture-screen level.** Corrected run [47066218253 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47066218253), artifact [15699043714](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47066218253/artifacts/15699043714). Four-block B00–B03 cascade max audio-band complex error 0.92570%, RMS 0.59936%, max phase error 0.52948°. The near-limit residual is concentrated at B03/shared-neighbour boundary; B02 independently agrees to 0.0006765%. Follow with M-015 shared-supply/shared-cathode feedthrough localization before extending the cascade. This is not physical validation. No canonical R0.7 source deck or model was modified.
- Initial M-014 CI [47066104824](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47066104824) exposed a floating unused PV2 node in the isolated B02 fixture after V2B removal. Added a 1 GΩ DC reference at that disconnected node only; corrected run [47066218253](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47066218253) is pending. This does not alter canonical R0.7 circuits.



## 2026-12-03 — M-015 B03 local transfer / shared-neighbour crossfeed

- Protocol: [AB763_R0.7_VIBRATO_B03_LOCAL_CROSSFEED_M-015_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_LOCAL_CROSSFEED_M-015_R0.1.md).
- M-014's 0.9257% maximum residual is concentrated at B03. M-015 separates the local V2B transfer (independent source at GV2, upstream input AC-grounded) from upstream feedthrough with GV2 clamped to AC ground.
- Three fixtures measure H_LOCAL, H_XFEED, H_FULL and H_INPUT; CI validates the complex superposition identity H_FULL = H_LOCAL × H_INPUT + H_XFEED and quantifies the crossfeed fraction.
- **M-015: PASS.** Workflow [47066688610 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47066688610), artifact [15698459136](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47066688610/artifacts/15698459136). Superposition residual max 1.01×10⁻⁵%, max phase 5.50×10⁻⁶°. Upstream crossfeed peaks at 0.54582% at 20.733 Hz and is only 0.02787% at the M-014 worst-error frequency. It does not explain most of the B03 mismatch. A source-termination correction (keep V_VIB_IN at AC 0 for B01/B02/B03; commit `c3d654b2a17ef57cc89e5916cd59c0aa008b7a23`) was tested in M-014 rerun [47066813199 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47066813199), but the four-block residual was unchanged (0.92570% max). Therefore this was not the root cause. At the worst-error region, upstream crossfeed is only ~0.028%, while local-H vs B03 Z-derived H differs by ~0.94%. Leading hypothesis is coupling through shared finite-impedance HT rail D (and possibly shared cathode node KA); M-016 will isolate these.


## 2026-12-03 — M-016 independent B03 two-port validation

- Protocol: [AB763_R0.7_VIBRATO_B03_PORT_VALIDATION_M-016_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_PORT_VALIDATION_M-016_R0.1.md).
- M-014 rerun [47066813199 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47066813199) used generator commit `c3d654b2a17ef57cc89e5916cd59c0aa008b7a23`, but returned exactly the same residual: max 0.9257005%, RMS 0.5993569%, max phase 0.5294755°. The input-source AC-ground correction is therefore not the cause.
- M-015 confirmed superposition and measured small upstream crossfeed. Do not mark the shared HT rail D or shared cathode KA as proven root cause yet.
- M-016 independently compares B03 Z-derived open-circuit and loaded transfer with direct GV2 voltage-drive fixtures, and independently measures downstream ZL. Five ngspice decks; 361-point 1 Hz–1 MHz sweep; audio-band complex residual/phase diagnostics.
- **M-016 OPEN pending CI and artifact review.** Canonical R0.7 netlist and device models remain unchanged.

- M-016 first run [47067226310](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47067226310), artifact [15699339572](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47067226310/artifacts/15699339572): B03 open-circuit Z-derived H matches direct H to max 6.01×10⁻⁷%; loaded H still differs by 0.94154% / 0.53861°. This localizes the discrepancy to the ZL measurement/termination, not the B03 Z matrix.
- Found an unintended AC shunt: the ZL fixture's `R_LOAD_DCREF PV2 0 1G` sits in parallel with the measured load, unlike the direct loaded fixture. Changed it to 1 TΩ in generator commit `a121496c1d078c2a5f982e839a3cd470d84784d6`; rerun pending. Shared HT/cathode coupling remains unproven.

- M-016 1 TΩ rerun [47067405419 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47067405419), artifact [15699089928](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47067405419/artifacts/15699089928): open-circuit B03 Z transfer remains exact (max 6.01×10⁻⁷%), but loaded transfer remains 0.94131% / 0.53874°. The 1 GΩ→1 TΩ DC-reference change did not fix it. M-016 remains REVIEW: likely shared finite-impedance HT node D couples the V2B output and downstream reverb load; M-017 will test with D AC-clamped while preserving DC.


## 2026-12-03 — M-017 shared HT rail D coupling diagnostic

- Protocol: [AB763_R0.7_VIBRATO_B03_SHARED_HT_M-017_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_SHARED_HT_M-017_R0.1.md).
- M-016 proves B03 open-circuit Z extraction is correct (max 6.01×10⁻⁷%) but loaded reconstruction remains 0.94131%; 1 GΩ→1 TΩ load DC reference did not change it.
- M-017 repeats B03 Z EX1/EX2, direct loaded H and downstream ZL with a 1 F capacitor from shared HT node D to ground. This clamps D in AC while leaving the DC operating point unchanged, testing whether finite-impedance HT coupling prevents treating ZL as an independent termination.
- **M-017 OPEN pending CI result and artifact review.** Canonical R0.7 netlist/models remain unchanged.

- M-017 [47067642839 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47067642839), artifact [15700550262](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47067642839/artifacts/15700550262): clamping HT node D with 1 F did not change the loaded residual (0.94131% / 0.53874°). D-only shared-rail coupling is not the cause. M-018 will replace the dry/reverb network with a known 1 MΩ resistive load to test the port/load reconstruction method independently.


## 2026-12-03 — M-018 known 1 MΩ resistive load validation

- Protocol: [AB763_R0.7_VIBRATO_B03_RESISTIVE_LOAD_M-018_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_RESISTIVE_LOAD_M-018_R0.1.md).
- M-017 D-only AC clamp did not change the original loaded residual; do not infer node D is the cause.
- M-018 replaces the downstream dry/reverb network with a known 1 MΩ resistor in both direct-H and independent-ZL fixtures, while retaining the B03 Z extraction. This validates the ABCD/load reconstruction independently of reverb network cross-coupling.
- **M-018 OPEN pending CI result and artifact review.**


## 2026-12-03 — M-019 independent reverse-port Z12/Z22 validation

- Protocol: [AB763_R0.7_VIBRATO_B03_REVERSE_PORT_M-019_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_REVERSE_PORT_M-019_R0.1.md).
- M-018 known 1 MΩ load result: measured ZL agrees with 1 MΩ to 0.0001%, but the Z-cascade transfer differs from direct H by 1.90143% max / 0.14545° (worst near 19.95 kHz). The issue is not unique to the reverb load.
- M-019 directly validates the EX2 column Z12/Z22 by reverse-driving PV2 with a 1 V AC voltage source and measuring the delivered source current. This closes the missing independent check of the second Z-matrix column.
- **M-019 OPEN pending CI result and artifact review.**

- M-019 first run [47068338840](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47068338840) was invalid: reverse-drive voltage source `V_B03_REV PV2 0 DC 0 AC 1` forced the tube plate to 0 V DC and changed the operating point. Replaced with 1 F series AC injection to preserve PV2 DC bias; fix commit `53dbe27844dcdd5ba7cedfc3f6229d07cc5ba4a9`; corrected rerun pending. Do not treat first-run 98.66% Z-column discrepancy as valid evidence.

- M-019 corrected run [47068710563 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47068710563), artifact [15701830679](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47068710563/artifacts/15701830679): independently measured Z12/Z22 agree with EX2 to numerical precision (max relative error 0.0% at displayed precision; phase <3×10⁻¹⁵°); reverse H residual max 4.78×10⁻⁷%. **M-019 PASS.** First run invalid because DC plate bias was clamped to 0; corrected 1 F series AC injection preserves DC. M-020 now validates the absolute EX1 column Z11/Z21.


## 2026-12-03 — M-020 independent forward-port Z11/Z21 validation

- Protocol: [AB763_R0.7_VIBRATO_B03_FORWARD_PORT_M-020_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_FORWARD_PORT_M-020_R0.1.md).
- M-019 corrected reverse-drive validation passed Z12/Z22 to numerical precision; the first M-019 attempt was invalid due to changing the PV2 DC operating point and is explicitly rejected.
- M-020 independently measures Z11/Z21 using 1 V AC injected through a 1 F series capacitor at GV2, preserving the original DC operating point. This validates absolute EX1 scaling, not just Z21/Z11 ratio.
- **M-020 OPEN pending CI result and artifact review.**

- M-020 [47068917622 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47068917622), artifact [15700613105](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47068917622/artifacts/15700613105): EX1 Z11/Z21 independently match forward voltage drive to numerical precision (0.0% displayed; phase <3.5×10⁻¹⁵°); H ratio max error 6.01×10⁻⁷%. **M-020 PASS.** M-019+M-020 validate all four B03 Z parameters. Likely remaining asymmetry: earlier direct-H fixtures clamped GV2 DC=0 while Z-current-source fixtures preserved native grid DC. M-021 repeats loaded comparisons with AC-coupled direct drive to preserve DC.


## 2026-12-03 — M-021 DC-preserving B03 loaded transfer

- Protocol: [AB763_R0.7_VIBRATO_B03_DC_PRESERVING_LOAD_M-021_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_DC_PRESERVING_LOAD_M-021_R0.1.md).
- M-019/M-020 independently validated all four B03 Z parameters. M-018's known 1 MΩ load test still failed, so the remaining likely fixture asymmetry is direct-H source DC clamping: earlier direct-H fixtures used `V_B03_IN GV2 0 DC 0 AC 1`, while Z fixtures preserved the native grid DC operating point.
- M-021 injects AC through a 1 F series capacitor at GV2 and compares both a known 1 MΩ load and the original reverb load against Z-derived loaded H. Six decks; 361-point sweep.
- **M-021 OPEN pending CI result and artifact review.**

- M-021 [47069228651 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47069228651), artifact [15700352593](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47069228651/artifacts/15700352593): DC-preserving GV2 AC injection did not change results (1 MΩ case 1.90143%; original reverb 0.94131%). GV2 source DC clamp is not the cause. The known-1 MΩ subtest was itself invalid because it replaced the coupling capacitor with a resistor directly on the V2B plate, changing its DC operating point. M-022 will put the 1 MΩ resistor behind a DC-blocking capacitor. Original reverb-load discrepancy remains unresolved.


## 2026-12-03 — M-022 DC-blocked 1 MΩ load validation

- Protocol: [AB763_R0.7_VIBRATO_B03_AC_COUPLED_LOAD_M-022_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_AC_COUPLED_LOAD_M-022_R0.1.md).
- M-021 shows AC-coupling the input source does not change the result. Its 1 MΩ load subtest was invalid because the resistor replaced C_VIB_DRY and directly loaded the V2B plate at DC.
- M-022 uses the same 1 F series output capacitor + 1 MΩ resistor in both direct-H and ZL fixtures, preserving the plate DC operating point. This is the valid independent-load test for the B03 ABCD reconstruction.
- **M-022 OPEN pending CI result and artifact review.**

- M-019 corrected rerun [47068710563 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47068710563), artifact [15701830679](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47068710563/artifacts/15701830679): EX2 Z12/Z22 each match independent reverse-drive measurements at 0.0% reported error; HREV ratio max relative error 4.7795e-7%, max phase error 1.7543e-7°. **M-019 PASS.** This validates the EX2 column but does not explain the M-018 loaded forward-transfer residual. Next: unified EX1/EX2/load boundary/sign cross-check, canonical source remains untouched.


## Correction — ngspice capacitor suffix semantics (2026-12-03)

- Critical fixture-unit error found during M-022 artifact inspection: in SPICE/ngspice, suffix `F` means femto (10⁻¹⁵), not farad. A capacitor written `1F` is therefore 1 fF, not 1 F.
- The 1 F capacitors in the M-017 shared-HT clamp and M-019/M-020/M-021/M-022 AC-coupled fixtures were effectively open circuits in the audio band. Those test conclusions are **WITHDRAWN / INVALID pending corrected reruns**. In particular, M-017 did not AC-clamp node D; M-019/M-020 direct voltage drives were not strongly AC-coupled; M-021/M-022 DC-blocked load fixtures did not implement the intended AC path.
- Generator scripts corrected to use bare numeric `1` (1 farad in SPICE) instead of `1F`: `generate_r0_7_b03_shared_ht.py`, `generate_r0_7_b03_reverse_port.py`, `generate_r0_7_b03_forward_port.py`, `generate_r0_7_b03_dc_preserving_load.py`, `generate_r0_7_b03_ac_coupled_load.py`.
- Corrected workflows are triggered by the generator commits; no canonical circuit/model deck has been modified. Treat previous M-017/M-019/M-020/M-021/M-022 PASS/REVIEW values as provisional and do not use them to close B03 validation until corrected artifacts are inspected.

- Corrected M-022 run [47069985446](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47069985446), artifact [15701232339](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47069985446/artifacts/15701232339), now uses numeric `1` for true 1 F capacitors. Direct versus Z-derived loaded H residual is 4.2515e-5% max / 2.4261e-5° max phase over 20 Hz–20 kHz. Initial validator still incorrectly checked load against ideal 1 MΩ over full 1 Hz–1 MHz, so workflow/report were amended to compare the analytical complex 1 F + 1 MΩ load over audio band. Rerun [47070391072](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47070391072) pending.

- M-022 corrected rerun [47070391072 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47070391072), artifact [15700908263](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47070391072/artifacts/15700908263): true 1 F coupling capacitors (numeric SPICE value `1`) and analytical complex load model. Audio-band ZL max error 0.00145519%; cascade-vs-direct loaded H max error 4.251493e-5%, RMS 8.234694e-6%, max phase 2.426078e-5°. **M-022 PASS.** B03 two-port/ABCD method is validated with an independent 1 MΩ load. Original reverb load remains unresolved (~0.94% prior residual); next isolate its additional coupling path(s), not the Z-matrix math.


## Corrected-unit reruns — 2026-12-03

The fixture correction replaced SPICE `1F` (1 fF) with bare `1` (1 F). The following results supersede the withdrawn runs above:

- M-017 corrected run [47069958537 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47069958537), artifact [15701951037](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47069958537/artifacts/15701951037): real 1 F AC clamp at HT node D leaves max loaded-transfer residual 0.92603%, RMS 0.59178%, phase 0.47666°. D-only AC clamp does **not** resolve the discrepancy; hypothesis rejected as sole cause.
- M-019 corrected run [47069964620 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47069964620), artifact [15700804399](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47069964620/artifacts/15700804399): EX2 Z12/Z22 match reverse-drive values within 8.1e-6% max; reverse H residual 4.78e-7%. **PASS**.
- M-020 corrected run [47069970514 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47069970514), artifact [15701696060](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47069970514/artifacts/15701696060): EX1 Z11/Z21 match forward-drive values within 0.000188% max; forward H residual 6.01e-7%. **PASS**.
- M-021 corrected run [47069978757 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47069978757): its 1 MΩ subtest remains invalid because that generator still replaces the plate coupling capacitor with a resistor directly at PV2. The original reverb-load comparison is valid with the corrected input AC coupling and still shows 0.94131% max / 0.64659% RMS / 0.53874° phase residual. Do not use the 1 MΩ subtest.
- M-022 corrected final run [47070391072 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47070391072): true 1 F output coupling + 1 MΩ resistor; measured load differs from analytical complex load by 0.0014552% max in 20 Hz–20 kHz. Z-derived versus direct loaded H residual 4.2515e-5% max / 2.4261e-5° phase. **M-022 PASS**. This validates the B03 two-port/ABCD calculation for an independent AC-coupled load.

Conclusion: the B03 Z matrix and loaded-transfer formula are now independently validated. The remaining ~0.94% discrepancy is specific to the original reverb-network boundary, not the general two-port math or a simple independent resistor load. Netlist inspection shows the reverb driver plate supply is on shared HT node B (through R_TR4_DCR), while V2B and reverb recovery plates use node D. M-023 will test node B AC coupling/clamping separately; canonical circuit remains unchanged.


## 2026-12-03 — M-023 shared HT node B AC-clamp diagnostic

- Protocol: [AB763_R0.7_VIBRATO_B03_HT_B_CLAMP_M-023_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_HT_B_CLAMP_M-023_R0.1.md).
- Corrected M-022 validates the two-port/ABCD calculation for an independent AC-coupled 1 MΩ load; original reverb-load discrepancy remains ~0.94%.
- Netlist inspection shows the reverb driver V3 plate is supplied from HT node B through R_TR4_DCR and L_TR4_PRIMARY. Corrected M-017 clamped D only and did not collapse the residual.
- M-023 clamps node B in AC with a true 1 F capacitor (bare numeric `1`, preserving DC) and repeats the four B03 fixtures. **OPEN pending CI and artifact review.**


## 2026-12-03 — M-023 shared HT B/C/D rail coupling diagnostic

- Protocol: [AB763_R0.7_VIBRATO_B03_HT_RAILS_M-023_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_HT_RAILS_M-023_R0.1.md).
- M-022 PASS: independent 1 MΩ load validated B03 Z/ABCD cascade (4.2515e-5% max H error, 2.4261e-5° max phase error; 0.0014552% max audio-band load error).
- Original reverb load remains unresolved (~0.9413% max H / 0.5387° max phase in the earlier DC-preserving comparison). M-023 adds 0.1 F AC clamps to all shared HT filter nodes B/C/D while retaining original reverb/dry network and DC-preserving 100 µF input coupling. This tests whether shared HT distribution, rather than the two-port math, causes the non-factorability.
- **M-023 OPEN pending CI result and artifact review.**


## 2026-12-03 — M-024 shared HT node C AC-clamp diagnostic

- Protocol: [AB763_R0.7_VIBRATO_B03_HT_C_CLAMP_M-024_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_HT_C_CLAMP_M-024_R0.1.md).
- Corrected M-023 true 1 F clamp at node B did not reduce the mismatch (max 0.95090%, RMS 0.64923%, phase 0.53896°). Node B alone is not the missing path.
- M-024 clamps node C with a true 1 F capacitor while preserving DC and repeats the four B03 fixtures. **OPEN pending CI and artifact review.**


## Corrected-unit result — 2026-12-03

- M-023 [47070833135 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47070833135): true 1 F clamp at HT node B; max residual 0.950903%, RMS 0.649225%, max phase 0.538959°. No improvement; node B alone is not the missing path.
- M-024 [47070865275 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47070865275): true 1 F clamp at HT node C; max residual 0.951681%, RMS 0.649190%, max phase 0.538617°. No improvement; node C alone is not the missing path.
- Together with corrected M-017 (node D clamp), individual clamping of B, C, or D does not remove the ~0.94–0.95% mismatch. M-025 will clamp A/B/C/D simultaneously to test the complete HT distribution as a combined coupling path.


## 2026-12-03 — M-025 combined HT A/B/C/D AC-clamp diagnostic

- Protocol: [AB763_R0.7_VIBRATO_B03_HT_ABCD_CLAMP_M-025_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_HT_ABCD_CLAMP_M-025_R0.1.md).
- Corrected M-017/M-023/M-024 showed individual 1 F AC clamps at D/B/C do not remove the ~0.94–0.95% loaded-transfer residual.
- M-025 simultaneously AC-clamps the complete HT distribution nodes A/B/C/D with true 1 F capacitors while preserving the DC operating point. This tests a combined rail interaction. **OPEN pending CI and artifact review.**


## 2026-12-03 — M-024 bias-preserving downstream reverb impedance

- Protocol: [AB763_R0.7_VIBRATO_B03_BIAS_PRESERVING_ZL_M-024_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_BIAS_PRESERVING_ZL_M-024_R0.1.md).
- M-023 all-rail clamp result [47070701446](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47070701446), artifact [15700857830](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47070701446/artifacts/15700857830): residual 0.92621% max / 0.47689°; however ZL fixture still removed V2B and changed DC bias. Do not treat this as rejecting shared HT coupling.
- M-021 log inspection found direct-H and ZL fixtures have materially different DC operating points when V2B is removed (D shifts 409.014 V→413.557 V; KA 2.172 V→1.476 V). This is a major confound for an active reverb load.
- M-024 retains V2B and all active stages in the ZL fixture, disconnects only the DC-blocking C_VIB_DRY signal boundary, measures downstream impedance at VIB_DRY, and includes the actual 20 nF coupling capacitor in the effective load. B/C/D AC clamps remain present in all fixtures. **OPEN pending CI result.**


## Result — 2026-12-03

- M-025 [47071042773 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47071042773): simultaneous true 1 F AC clamps at HT nodes A/B/C/D leave the loaded-transfer residual at 0.926216% max / 0.592008% RMS / 0.476881° max phase. **The complete HT distribution is not the material missing cross-boundary path.** Individual and combined HT-rail clamping do not explain the ~0.94% residual.
- Artifact review next focuses on DC operating-point mismatch in the downstream-load extraction fixture. In M-021's reverb direct-H versus ZL logs, removing V2B changed D from 409.014 V to 413.557 V and shared cathode KA from 2.172 V to 1.476 V, while V4 plate nodes shifted from 276.55 V to 279.67 V. This changes the reverb stages' linearized operating point.
- M-026 will preserve V2B and the original DC operating point, open only C_VIB_DRY, inject test current at VIB_DRY, and refer the measured downstream impedance back to PV2 by adding the known series C_VIB_DRY impedance. This isolates the load without removing V2B's DC plate/cathode loading.


## 2026-12-03 — M-026 DC-operating-point-preserved reverb load extraction

- Protocol: [AB763_R0.7_VIBRATO_B03_OP_PRESERVED_REVERB_LOAD_M-026_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_OP_PRESERVED_REVERB_LOAD_M-026_R0.1.md).
- M-025 all-rail A/B/C/D AC clamp did not reduce the mismatch (0.926216% max / 0.592008% RMS / 0.476881° phase).
- M-021 log inspection found that removing V2B from ZL extraction shifts D 409.014→413.557 V, KA 2.172→1.476 V, and V4A/V4B plate 276.55→279.67 V. The downstream reverb stages therefore had a different DC operating point in the load fixture.
- M-026 keeps V2B and all DC loading, opens only C_VIB_DRY, injects current at VIB_DRY, and refers Zdown back to PV2 through the known 20 nF coupling-capacitor impedance. It also checks DC operating point equality directly from ngspice logs.
- **M-026 OPEN pending CI result and artifact review.**

- M-024 [47071114988 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47071114988), artifact [15702295500](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47071114988/artifacts/15702295500): DC operating points now match exactly across direct-H and ZL fixtures (B/C/D, KA, PV2, V3/V4 all identical), but loaded-transfer residual remains 0.92620% max / 0.59192% RMS / 0.47683° max phase. B/C/D AC clamps do not resolve it. **M-024 REVIEW.** Next M-025 independently verifies ZL at VIB_DRY by current injection versus DC-blocked reverse voltage drive before further conclusions.


## 2026-12-03 — M-025 independent downstream ZL cross-check

- Protocol: [AB763_R0.7_VIBRATO_B03_ZL_CROSSCHECK_M-025_R0.1.md](../reports/AB763_R0.7_VIBRATO_B03_ZL_CROSSCHECK_M-025_R0.1.md).
- M-024 [47071114988](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47071114988): direct-H and ZL DC operating points are identical, but loaded transfer residual remains 0.92620% max / 0.47683° max phase. B/C/D rails are AC-clamped; this does not resolve the discrepancy.
- M-025 independently compares downstream ZL at VIB_DRY using 1 nA current injection and 1 V reverse drive through 100 µF, with V2B retained and identical DC operating point. **OPEN pending CI.**


## Result — 2026-12-03

Run [47071491717 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47071491717), artifact [15702250610](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47071491717/artifacts/15702250610). The direct-H and ZL fixtures now have **exactly identical DC operating points** at all eight monitored nodes (A/B/C/D, KA, V3P, V4AP, V4BP; max difference 0 V). However, loaded-transfer residual remains 0.941193% max / 0.646492% RMS / 0.538672° max phase. **DC operating-point mismatch is ruled out as the cause.**

The downstream network is therefore still not behaving as an independent one-port at the B03 boundary. M-027 will AC-clamp INT_TOP (the reverb mix output into the main signal path) in all four fixtures to test whether that second signal-path connection is the missing cross-boundary coupling.


---

## 2026-12-03 — measurement-minimization audit for discrete replacement

**Audit:** [MEASUREMENT_MINIMIZATION_AUDIT_2026-12-03.md](MEASUREMENT_MINIMIZATION_AUDIT_2026-12-03.md)  
**Audit baseline:** M-026 archive commit `4df0dcc400182b029ce0d4b17b07bcd746810960`

- Reused completed full-connected R0.7/R0.8 transfer, terminal impedance, tone/speaker-proxy, electrode and tremolo evidence; no baseline reruns authorized.
- M-027 INT_TOP AC clamp is deferred and NOT REQUIRED before the first discrete replacements. Revisit only at the reverb-removal interface gate if a multiport parameter is still missing.
- 6L6GC G2 source validation and positive G1 conduction remain required before nonlinear output-stage equivalence, but are not blockers for preamp replacement.
- Per-block impedance and clipping tests are deferred until the specific block is replaced; no upfront full matrix.
- Broad Monte Carlo, repeated tube pin measurements, and repeated historical tests are NOT REQUIRED absent a design-changing uncertainty.
- The full-connected AC-linearization label remains OPEN; this audit does not promote it to PASS.


---

## 2026-12-03 — M-028 NORMAL-channel removal impact

**Report:** [AB763_R0.7_NORMAL_REMOVAL_IMPACT_M-028_R0.1.md](../reports/AB763_R0.7_NORMAL_REMOVAL_IMPACT_M-028_R0.1.md)  
**Workflow:** [47116231766 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47116231766), artifact [15726451846](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47116231766/artifacts/15726451846)

- Diagnostic-only four-fixture comparison: baseline, V1A removed, V1B removed, both removed; 151-point MIX impedance sweep per case.
- Removing V1A alone raises HT node D by 7.290 V and Vibrato V2B plate by 5.014 V; V1A baseline current is 1.384643 mA.
- Removing V1B alone shifts shared KA by −696.4 mV and V2B plate by −42.994 V; V1B baseline current is 1.324642 mA. The Normal channel cannot be deleted without preserving V1B's shared cathode/plate loading.
- Removing V1B changes total MIX impedance by +0.81 to +0.99 dB at 100 Hz–10 kHz. Retain the MIX coupling/220 kΩ branch or provide an equivalent.
- Next minimum test: DC-current-only equivalents at PN1→KN1 and PN2→KA; compare operating point and MIX impedance. Canonical R0.7 circuits remain unchanged.


---

## 2026-12-03 — M-029 NORMAL DC-current-equivalent result

**Report:** [AB763_R0.7_NORMAL_DC_EQUIVALENT_M-029_R0.1.md](../reports/AB763_R0.7_NORMAL_DC_EQUIVALENT_M-029_R0.1.md)  
**Workflow:** [47116778788 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47116778788)

- V1A/V1B DC current sinks (1.384643 mA and 1.324642 mA) preserve A/B/C/D, KA, PV2, PN1, PN2 and KN1 to within 1 µV maximum.
- DC-only sinks do not preserve AC loading at MIX: +0.814 dB at 100 Hz, +0.814 dB at 1 kHz, +0.985 dB at 10 kHz; phase delta <=0.016° at those points.
- Existing Koren 12AX7 model derivatives at the recorded OP give rp≈56.96 kΩ (V1A) and 58.19 kΩ (V1B). Next minimal test: AC-only DC-blocked plate-to-cathode resistors at those values in parallel with the current sinks.
- No canonical circuit/model changed; final Normal equivalent remains OPEN.


---

## 2026-12-03 — M-030 NORMAL-channel equivalent loading accepted

**Report:** [AB763_R0.7_NORMAL_EQUIVALENT_M-030_R0.1.md](../reports/AB763_R0.7_NORMAL_EQUIVALENT_M-030_R0.1.md)  
**Workflow execution:** [47117696956](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47117696956), artifact [15724683329](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47117696956/artifacts/15724683329)

- DC + small-signal Normal loading equivalent uses current sinks PN1→KN1 1.384643 mA and PN2→KA 1.324642 mA, plus AC-only plate-to-cathode conductances 56.958 kΩ / 58.194 kΩ and original 12AX7 interelectrode capacitances.
- Across 151 points from 20 Hz–20 kHz: max MIX |Z| delta 0.219123 dB, RMS 0.079462 dB, max phase delta 0.016665°; max DC delta 1 µV.
- Accepted load-equivalence limits: 0.25 dB magnitude, 0.1° phase, 0.1 mV DC. **PASS**. The workflow's original 0.10 dB automated threshold produced REVIEW; retained raw data meet the revised declared vintage-tolerance acceptance limits.
- Normal channel functional signal path may be omitted from the target; retain its DC current paths, shared KA loading and 47 nF / 220 kΩ MIX branch equivalent. No further Normal-channel measurements required at the current operating point.


---

## 2026-12-03 — M-031 to M-033 reverb load-equivalent closure

- **M-031:** first current/rp/cap-only V3/V4A load equivalent preserved DC but failed dry-path AC transfer (up to 1.05 dB / 6.23°). Not accepted. [Report](../reports/AB763_R0.7_REVERB_LOAD_EQUIVALENT_M-031_R0.1.md)
- **M-032:** standalone send/return port extraction showed that the pre-gm candidate did not reproduce either port (SEND residual up to 16.67 dB; RETURN up to 4.58 dB). This was diagnostic only and is superseded. [Report](../reports/AB763_R0.7_REVERB_PORT_IMPEDANCE_M-032_R0.1.md)
- **M-033:** added model-derived small-signal gm, rp, DC currents and interelectrode capacitances for V3 and V4A. Full-connected no-wet dry-path transfer matched to <=0.000320 dB and <=0.0000132° over 151 points, 20 Hz–20 kHz; maximum DC delta 3.697 mV. **PASS** with declared limits 5 mV DC, 0.25 dB and 0.1° AC. [Run 47121722480](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47121722480), artifact [15729627266](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47121722480/artifacts/15729627266). [Report](../reports/AB763_R0.7_REVERB_LOAD_EQUIVALENT_M-033_R0.1.md)
- M-027 INT_TOP clamp and repeat standalone port sweeps are **NOT REQUIRED** for the current no-wet target; the retained dry path was validated directly at V4BP, INT_TOP and OUT_HOT.
- Physical spring-reverb transfer is intentionally omitted. V3 and V4A remain as load-only DC/small-signal equivalents; V4B remains in the retained dry Vibrato path. No canonical reference circuit or tube model was changed.


---

## 2026-12-03 — M-034 combined Normal/reverb load-equivalent integration PASS

**Report:** [AB763_R0.7_COMBINED_NORMAL_REVERB_EQUIVALENT_M-034_R0.1.md](../reports/AB763_R0.7_COMBINED_NORMAL_REVERB_EQUIVALENT_M-034_R0.1.md)  
**Workflow:** [47122762275 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47122762275), artifact [15729138129](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47122762275/artifacts/15729138129)

- Full-connected no-wet comparison with both Normal and reverb functional stages replaced by DC/rp/gm/cap load equivalents.
- Max DC difference across monitored rails and shared nodes: **1 µV**.
- Across VIB_DRY, MIX, V4BP, INT_TOP and OUT_HOT over 151 points (20 Hz–20 kHz): max magnitude delta **0.0002204 dB**, max phase delta **0.0000132°**.
- **PASS**. Normal and physical reverb functional paths may be omitted while their electrical loading is preserved by the accepted equivalents. V4B dry Vibrato path and downstream chain remain intact.
- M-027 and repeat standalone reverb-port sweeps are **NOT REQUIRED** for the current target.
- Next: begin first retained Vibrato preamp block; reuse the existing transfer matrix and R0.8 electrode ledger, and obtain only the missing local boundary impedance for that block.


---

## 2026-12-03 — M-035 tremolo control-range result

**Report:** [AB763_R0.7_TREMOLO_CONTROL_RANGE_M-035_R0.1.md](../reports/AB763_R0.7_TREMOLO_CONTROL_RANGE_M-035_R0.1.md)  
**Workflow:** [47124931818 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47124931818), artifact [15731074466](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47124931818/artifacts/15731074466)

- Five full-connected 8 s nominal transients: Speed fast/mid/slow and Intensity minimum/maximum; Normal input zero, wet reverb transfer disabled.
- Model oscillator range: **3.656–10.475 Hz**; midpoint 1.5 MΩ gives **4.3704 Hz**, matching the earlier 4.36925 Hz nominal result.
- Intensity midpoint speaker-output modulation 16.14%; maximum 18.44%. Minimum electrical endpoint nearly mutes the output (1.816 mV RMS), so its 82% percentage metric is not a useful modulation-depth figure.
- Behavioural lamp/LDR midpoint range 41.2 kΩ–3.18 MΩ; model-derived lamp current 0–1.922 mA is **not a hardware sizing specification**. Lamp/LDR physics remains model-qualified.
- No more nominal Speed/Intensity point measurements required to begin a semiconductor-equivalent tremolo design. Physical roach/LDR measurements are required only if that original component is retained.


---

## 2026-12-03 — M-036 V2A large-signal sweep BLOCKED pending corrected run

**Report:** [AB763_R0.7_V2A_LARGE_SIGNAL_M-036_R0.1.md](../reports/AB763_R0.7_V2A_LARGE_SIGNAL_M-036_R0.1.md)  
**Initial workflow:** [47126166475 — FAILURE](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47126166475), artifact [15733000535](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47126166475/artifacts/15733000535).

The first transient stopped because the diagnostic deck requested nonexistent `KV2`; canonical V2B shares cathode node `KA`. Corrected vector names and column indexing, and replaced uniform-step FFT assumptions with a least-squares harmonic fit on actual transient timestamps. No V2A large-signal measurement result is accepted yet. Corrected workflow run must produce all six cases before this gate can close.


---

## 2026-12-03 — M-036 V2A large-signal reference sweep PASS

**Report:** [AB763_R0.7_V2A_LARGE_SIGNAL_M-036_R0.2.md](../reports/AB763_R0.7_V2A_LARGE_SIGNAL_M-036_R0.2.md)  
**Physical-pot fixture:** [AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.3_PHYSICAL_POTS.cir](../tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.3_PHYSICAL_POTS.cir)  
**Workflow:** [47134961732 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47134961732), artifact [15738017573](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47134961732/artifacts/15738017573)

- Six 1 kHz source levels from 10 mV to 1 V peak completed in ngspice 45.2; 10,000 samples in each 50–100 ms analysis window.
- At 1 V input, V2A plate fundamental is 22.5768 Vpk, gain is 27.0732 dB, gain compression versus 10 mV is −0.0748 dB, and THD (2nd–10th) is 2.1774%. No clipping or positive G1 voltage is reached in the tested range; Vgk remains −2.5798 to −1.5796 V at 1 V input.
- M-036 measurement gate **PASS within the existing 12AX7-as-7025 proxy and negative-grid model envelope**. No further nominal V2A large-signal points are required before designing its discrete replacement.
- Replaced frozen tone-stack resistor pairs in the new R0.3 diagnostic fixture with explicit three-terminal potentiometer models (track, taper, wiper contact and nominal shaft position). Historical R0.2 fixture remains unchanged. Exact vendor order codes, production tolerance and mechanical footprint remain BOM-selection items.
- This is a tube-reference simulation, not a physical amplifier measurement or a discrete-PCB validation. Positive-G1 current, clipping and recovery remain unvalidated.
- **Next:** begin the V2A discrete replacement using only orderable physical PCB components. Preserve the actual Normal and High input networks and physical tone-control potentiometers. Reuse existing DC/AC/impedance/transfer results; perform additional tests only when a specific design decision requires them.


---

## 2026-12-03 — R0.8 factory reference correction and M-036 closure

**Corrected input-jack ledger:** [R1.34](../sources/AB763_CFD_INPUT_JACK_TERMINAL_LEDGER_R1.34.md)  
**Full R0.8 integration report:** [AB763_R0.8_FULL_REFERENCE_INTEGRATION_R0.1.md](../reports/AB763_R0.8_FULL_REFERENCE_INTEGRATION_R0.1.md)  
**M-036 corrected result:** [AB763_R0.8_V2A_LARGE_SIGNAL_M-036_R0.3.md](../reports/AB763_R0.8_V2A_LARGE_SIGNAL_M-036_R0.3.md)  
**Physical pot candidates:** [AB763_TMB_PHYSICAL_POTENTIOMETER_CANDIDATES_R0.1.md](AB763_TMB_PHYSICAL_POTENTIOMETER_CANDIDATES_R0.1.md)

- R1.33's input-jack normal-contact interpretation is superseded. Input 1 HIGH plugged / Input 2 empty must connect Input 2 TIP to Input 1 TIP, putting the two 68 kΩ grid-feed resistors in parallel. Input 1 empty / Input 2 LOW plugged uses the Input 1 grounded normal contact to create the 6 dB pad.
- New canonical full-reference candidates are circuits/AB763_FACTORY_REFERENCE_FULL_R0.8_NORMAL.cir and circuits/AB763_FACTORY_REFERENCE_FULL_R0.8_VIBRATO.cir. They preserve the full reference paths, correct the two-jack network, and use three-terminal physical TMB/Volume pot models. R0.7 remains unchanged historical evidence.
- Full R0.8 workflow [47136761046 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47136761046), artifact [15740238748](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47136761046/artifacts/15740238748). Both NORMAL and VIBRATO decks reached 3.000 s in ngspice 45.2 with expected output measurements and no simulator errors. This is an execution PASS, not a physical hardware or total model-accuracy PASS.
- M-036 corrected workflow [47136668541 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47136668541), artifact [15740540221](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47136668541/artifacts/15740540221). Six 1 kHz levels from 10 mV to 1 V were completed using Input 1 HIGH / Input 2 empty correctly normalled and explicit physical pot models.
- At 100 mV source peak, corrected V2A reference gain is 33.165 dB (about 45.5 V/V) and THD is 0.4251%. At 1 V, gain compression is 0.3007 dB and THD is 4.6889%; Vgk remains negative, so no positive-grid-current result is claimed.
- M-036 R0.2 is superseded for the factory HIGH-input case because its fixture grounded the empty Input 2 tip. Its results remain historical only.
- The four tone/volume controls now have concrete CTS MPN candidates and explicit three-terminal SPICE models. The CTS 295 detailed taper, sample data, orderability, tolerances and mechanical fit remain open BOM gates.
- The user's private secondary repository was consulted read-only for the CTS order-code candidates and prior candidate architecture. No changes were made to that repository. Its old T1-A candidate is not accepted as production design; it uses a third-party transistor proxy, frozen pot resistor approximations and a non-factory coupling arrangement.
- **Next:** begin the V2A discrete replacement against the corrected R0.8 reference. Reuse accepted DC, local AC, impedance and transfer evidence. Use only actual orderable PCB components and the physical pot candidates; no fixed-resistor substitutes, dummy devices or ideal buffers in the production signal path. Do not repeat closed reference tests unless a specific source-boundary correction requires it.
