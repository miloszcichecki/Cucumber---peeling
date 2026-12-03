# AB763 V1R C5 — isolated architecture comparison R0.1

Date: 2026-12-03
Branch: `work/c5-architecture-comparison-r0.1`
Parent: `4adcb92884ed8f692a6de03a269f5e6487e98d10`

## Purpose and scope

This is a new, isolated experiment plan following the completed C5 PNP/NPN load-line crossover. It does not modify the canonical C3 deck, C4 evidence, or any prior C5 sweep. No component value from a failed sweep is promoted.

The measured port-impedance reference remains 58.194 kΩ. The fixed comparison fixture must preserve the same KA bias, current-test direction/magnitude, transistor models, temperature, AC measurement method, and physical port definition used by the corrected C4/C5 runs. A candidate is not comparable if its KA operating point or source/sink current balance changes materially.

**Important project boundary:** this V1R/C5 discrete cascade experiment is not the complete factory Fender Twin Reverb AB763 reference. The private reference repository's R1.15 restore point requires the full C-FD tube topology, both channels, reverb, optical tremolo, PI, 4×6L6GC, OT/speaker, complete PSU, heaters and physical wiring. Do not describe this C5 experiment as completion or validation of that full reference. Keep the two workstreams clearly separated.

## Evidence that closes the previous experiment

The 1 kΩ R_PLOAD_BBOT sweep (115–124 kΩ) found no simultaneous acceptable operating point:
- 115–120 kΩ: both NPN devices can remain forward-active, but the PNP source has only about 0.317–0.417 V VEC and is near saturation.
- 121–124 kΩ: PNP compliance recovers, but Q_NCAS is saturated; at 121 kΩ VCE is about 0.142 V and VCB is negative.
- At 120 kΩ ZKA is 20.34 kΩ, still well below 58.194 kΩ.
- The PNP source's isolated Rout rises to about 0.93–0.97 MΩ when its compliance is restored. The full-port limitation therefore cannot be attributed to PNP source Rout alone.

Disposition: stop resistor-only trimming of the existing fixed-divider PNP/NPN cascode. Preserve all old sweeps as diagnostic evidence. C5 remains FAIL.

## Candidate architectures — hypotheses only, not selected solutions

| ID | Architecture | What it is intended to test | Principal risks |
|---|---|---|---|
| A | High-side PNP source with a single NPN sink; remove the upper NPN cascode | Establish the simplest valid source/sink load line and determine whether the single sink has sufficient intrinsic Rout and headroom | May not reach 58.194 kΩ; source/sink interaction and Early-effect dependence |
| B | High-side PNP source with buffered/rebiased base drive, feeding a single NPN sink | Separate PNP base-divider loading from source current and check whether source compliance can be maintained without forcing a cascode | Added driver current, extra poles, bias drift and additional component spread |
| C | Two-NPN sink cascode with an independent, tracking cascode-bias reference; retain a compliant PNP source | Test a cascode whose base bias tracks the lower device's collector/emitter boundary instead of relying on the failed fixed divider | Bias-reference loading, tracking error, startup/temperature behavior and loss of headroom |

These are comparison candidates only. Do not choose nominal resistor values by fitting ZKA. Any reference/bias element must be represented by a physically realizable circuit and included in current, loading, startup and corner checks; no ideal behavioral source may conceal a missing bias circuit.

## Fixed fixture and required observations

For each candidate, record:
- `V(KA)`, `V(PN1)`, all source/sink transistor terminal voltages and currents;
- PNP `VEC` and `VCB`; each NPN `VCE` and `VCB`;
- PNP source current, NPN sink current, absolute mismatch and percentage mismatch;
- all bias-reference currents and loading;
- complex `ZKA` (magnitude and phase) at 100 Hz, 1 kHz and 10 kHz;
- the same-fixture baseline result alongside every candidate result.

Do not infer a transistor's operating region from VCE alone. Check collector-base polarity and the model's actual terminal currents as well.

## Sequential acceptance gates

1. **Fixture equivalence:** same KA bias, port polarity, test current, models, temperature and measurement definition as the corrected baseline.
2. **DC operating point:** all source and sink devices in forward-active operation with positive collector-base margin and meaningful collector-emitter headroom; no saturation or cutoff.
3. **Current balance:** source/sink mismatch recorded and within the previously established comparison tolerance; do not hide mismatch by changing the KA bias.
4. **AC port impedance:** only after gates 1–3 pass, measure complex ZKA at all three frequencies. Compare against 58.194 kΩ without changing the acceptance target.
5. **Transient behavior:** startup and settling must reach the same valid operating region without latch-up, rail pinning or unacceptable overshoot.
6. **Corners:** only after a physically valid nominal candidate exists, run temperature and device-parameter corners. Keep the prior 0 °C / 50 °C plan unless the project source explicitly changes it.

A successful CI run means only that the deck executed. It is not a circuit PASS. A candidate passes only when every required DC, current-balance, AC, transient and corner gate is supported by retained logs/artifacts.

## Implementation order

1. Create a separate generator and deck for each architecture; do not edit the C3 source deck or overwrite previous C4/C5 files.
2. Treat the already measured C4 single-NPN-sink / PNP-source result as candidate A's baseline; do not rerun or relabel it as a new pass. First verify that its fixture and measurement definition match the corrected C5 fixture.
3. Proceed to candidate B or C only as a genuinely new topology, keeping C4 as the immutable same-fixture control.
4. Build candidate C with an explicit tracking-bias network and its own loading/startup checks; do not reuse the failed fixed 100 kΩ / 49.9 kΩ divider as if it were a valid bias reference.
5. Run identical CI/ngspice checks and retain per-candidate decks, logs, measurements, model hashes and workflow metadata.
6. Select no architecture until the evidence table contains a simultaneous valid DC operating point and the subsequent AC/transient/corner results.

## Protected baselines and source-of-truth rules

- Canonical C3: `tests/AB763_V2B_CASCADE_C3_2N5088.cir` — immutable.
- C4: FAIL; preserve prior evidence unchanged.
- C5 fixed-divider cascode: FAIL; preserve all sweep artifacts unchanged.
- Keep the 58.194 kΩ measured reference and all acceptance gates unchanged.
- Use the private `Fender-Twin-Reverb-simulator-` repository's `tube-head/ab763-reference-r0.6` R1.15 transcription register for factory AB763 boundaries only. Do not transplant values into this discrete test fixture without a matching circuit boundary.
- The full factory AB763 reference remains incomplete and must continue independently from the C-FD component/node/pin transcription register.

## Status

R0.1 records the controlled comparison protocol and candidate hypotheses. It is not a simulation result and does not change C5 from FAIL.


## Candidate C implementation record — first executable deck

A first executable candidate-C deck and generator have been added:
- Generator: `scripts/generate_v1r_c5_tracking_cascode.py`
- CI workflow: `.github/workflows/ab763-v1r-c5-tracking-cascode.yml`
- Generated deck path: `build/v1r_c5_tracking_cascode/C5_C_TRACKING_CASCODE.cir`

The fixed cascode divider has been replaced by a PNP 2N5087 emitter follower:
- Q_PCAS_TRACK: collector = PCAS_C, base = NLOAD_C, emitter = NCAS_B (SPICE order C-B-E);
- R_PCAS_E = 47 kΩ from +15 V to the emitter;
- R_PCAS_C = 47 kΩ from collector to −15 V;
- Q_NCAS remains the upper 2N5088, with emitter at NLOAD_C and base driven by NCAS_B.

This creates a physical tracking bias of approximately one PNP base-emitter drop above the lower NPN collector, subject to actual device current, beta, Early effect and loading. It is not an ideal bias source. The two 47 kΩ values are exploratory starting values only, not selected production values.

The generator was checked after correcting its manufacturer-model name parser. The workflow installs ngspice, downloads the same Central 2N5088/2N5087 models, records their SHA-256 hashes, generates the deck, runs OP/AC/transient analyses and uploads logs. The first review found that the initial generator had the PNP collector/emitter pins reversed in SPICE's C-B-E instance order. This was corrected in a follow-up commit before treating any simulation as valid. The corrected push should trigger CI; candidate C remains **SIMULATION PENDING**, not PASS, until the corrected deck's log is inspected.

Next gate: inspect the CI ngspice log from the corrected generator, first checking model parsing and DC operation. If Q_PCAS_TRACK, Q_NCAS, Q_NLOAD or Q_PLOAD is saturated/cut off, do not interpret ZKA as a valid result. Only a valid DC point permits evaluation of ZKA and transient settling.


## Candidate C — corrected-pinout first simulation evidence (run #3)

Workflow run: [47186624899](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47186624899)
Generator commit: `91538562df29469b64abc6b347597ea9634fd156`
Artifact: `ab763-v1r-c5-tracking-cascode-evidence` (ID `15765542573`)
Ngspice: 45.2; model temperature: 27 °C.

The workflow completed successfully and produced OP, AC and transient outputs. This confirms deck generation and execution only. The DC operating point fails the cascode forward-active gate:

| Quantity | Result |
|---|---:|
| V(KA) | 2.172600 V (forced fixture bias) |
| V(PN1) | 8.275555 V |
| V(NLOAD_C) | 8.236636 V |
| V(NCAS_B) | 8.872065 V |
| Q_NLOAD current magnitude | 1.337997 mA |
| Q_NCAS current magnitude | 1.295382 mA |
| Q_PLOAD source current magnitude | 1.290209 mA |
| Q_NCAS VCE = V(PN1)-V(NLOAD_C) | 38.920 mV |
| Q_NCAS VCB = V(PN1)-V(NCAS_B) | -596.510 mV |
| Q_NLOAD VCE | 5.233137 V |
| Q_NLOAD VCB | 4.605997 V |
| Q_PLOAD VEC = V(PLOAD_E)-V(PN1) | 3.495138 V |
| Q_PCAS_TRACK VEB | 0.635429 V |
| Q_PCAS_TRACK VEC | 19.747043 V |
| ZKA magnitude @100 Hz | 30.674 kΩ |
| ZKA magnitude @1 kHz | 30.664 kΩ |
| ZKA magnitude @10 kHz | 29.739 kΩ |
| ZKA phase @1 kHz | -0.02433° |

The lower NPN and PNP source current mismatch is approximately 3.57% relative to Q_NLOAD current. More importantly, Q_NCAS has only 38.9 mV collector-emitter headroom and its collector is 596.5 mV below its base: it is saturated. Therefore the AC impedance values are diagnostic only and MUST NOT be compared as a valid candidate result against the 58.194 kΩ acceptance reference.

The tracking PNP itself is forward biased in the intended direction, but that does not rescue the upper NPN's collector compliance. The immediate next experiment is a new, bounded sweep of the lower NPN emitter resistor around the existing 620 Ω starting value, keeping all other topology, KA fixture, model files and measurement definitions fixed. This is a new candidate-C sweep, not a repetition of the old fixed-divider C5 sweep. No value is promoted until the DC gate passes.

Model SHA-256:
- 2N5088.LIB: `b1c2a377017142e78dc7d2c3318c888617c82341055f91227471782ec4e6a7c0`
- 2N5087.LIB: `d8bc7b1771d656a0971c894515b070459a28289930c44edd7c17603d579fab09`

Disposition: **CANDIDATE C — DC FAIL (upper NPN saturation); AC impedance not qualified; emitter-resistor sweep required.**


## Candidate C — R_NLOAD_E sweep result (workflow run #4)

Workflow run: [47187280154](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47187280154)
Sweep generator: `scripts/generate_v1r_c5_tracking_re_sweep.py`
Sweep: 14 values from 620 Ω to 1 kΩ; all other candidate-C circuit values, model files, temperature (27 °C), KA fixture and analysis commands held fixed.

Selected results:

| R_NLOAD_E | Q_PLOAD VEC | Q_NCAS VCE | Q_NCAS VCB | ZKA @1 kHz |
|---:|---:|---:|---:|---:|
| 620 Ω | 3.495 V | 0.039 V | -0.597 V | 30.664 kΩ |
| 645 Ω | 0.669 V | 0.081 V | -0.548 V | 31.827 kΩ |
| 650 Ω | 0.669 V | 0.184 V | -0.444 V | 49.132 kΩ |
| 680 Ω | 0.304 V | 0.541 V | -0.085 V | 2.888 kΩ |
| 750 Ω | 0.260 V | 0.603 V | -0.021 V | 2.536 kΩ |
| 820 Ω | 0.235 V | 0.638 V | +0.016 V | 2.474 kΩ |
| 1 kΩ | 0.195 V | 0.684 V | +0.066 V | 2.430 kΩ |

The sweep demonstrates a compliance crossover with no overlap:
- At lower R_NLOAD_E, Q_NCAS is deeply saturated (negative VCB), even though the PNP source has useful VEC headroom.
- At higher R_NLOAD_E, Q_NCAS approaches/enters forward-active operation, but Q_PLOAD loses collector-emitter headroom and becomes near-saturated (VEC falls below 1 V).
- The apparent ZKA peak near 650 Ω is invalid because Q_NCAS remains saturated and the PNP source has only 0.669 V VEC.
- Once Q_NCAS's VCB becomes positive, ZKA collapses to roughly 2.4–2.5 kΩ while the PNP source remains non-compliant.

No value in this sweep meets simultaneous source and cascode compliance, and no ZKA value is qualified. This confirms that adjusting only the lower NPN emitter resistor cannot rescue candidate C. Stop the R_NLOAD_E sweep; do not extend it to finer steps or promote a resistor value.

**Candidate C disposition: FAIL — no simultaneous active-region operating point in the tested range.** The next topology experiment should address the source/sink compliance interaction directly (candidate B: buffered/rebiased high-side PNP drive/current-balanced single-NPN sink), using the preserved C4 result as the same-fixture control. Do not start another broad resistor-only sweep.


## Candidate B — PNP current-mirror source / single NPN sink (workflow run #5)

Workflow run: [47187697625](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47187697625)
Generator: `scripts/generate_v1r_c5_candidate_b_mirror.py`
The candidate uses a physical 2N5087 PNP current mirror: diode-connected reference Q_PLOAD_REF, a 2.5 kΩ reference emitter resistor, a 2.5 kΩ output emitter resistor, and R_PLOAD_SET to ground. The output PNP drives PN1; the sink is one 2N5088 NPN with the same C4-derived 340 kΩ / compensated 100 kΩ base network and 620 Ω emitter resistor. No ideal source is used inside the current mirror. The ideal KA bias and AC test current are retained only as the common measurement fixture.

Nine R_PLOAD_SET values (7.5–9.1 kΩ) were simulated at 27 °C. Only two values meet the nominal DC forward-active/headroom and current-balance gates:

| R_PLOAD_SET | PNP Q_PLOAD VEC | PNP VBC | NPN Q_NLOAD VCE | NPN VCB | source/sink mismatch | ZKA @1 kHz |
|---:|---:|---:|---:|---:|---:|---:|
| 8.06 kΩ | 1.947 V | 1.103 V | 6.699 V | 6.072 V | 0.304% | 59.043 kΩ |
| 8.20 kΩ | 6.831 V | 5.990 V | 1.865 V | 1.237 V | 0.587% | 58.892 kΩ |

At 8.06 kΩ, Q_PLOAD current is 1.337801 mA and Q_NLOAD current is 1.341874 mA. At 8.20 kΩ, the corresponding currents are 1.320968 mA and 1.328766 mA. Both are within the 1% current-balance limit, and all four transistor voltage margins are positive and exceed the nominal DC limits (NPN VCE ≥0.5 V; PNP VEC ≥1.0 V).

However, ZKA at 1 kHz is +1.459% (8.06 kΩ) and +1.200% (8.20 kΩ) above the 58.194 kΩ reference. Both miss the strict ±1% impedance gate. Values outside this pair fail DC compliance: at lower R_SET the PNP source loses VEC/VBC; at higher R_SET the single NPN sink loses VCE/VCB. Therefore no candidate-B value is yet a complete PASS.

The 8.06 kΩ point is the best current-balance candidate; 8.20 kΩ has more PNP compliance but less NPN headroom. Neither is promoted to production. No temperature corners are started because the nominal AC gate is not yet met.

Disposition: **CANDIDATE B — NOMINAL DC PASS AT 8.06/8.20 kΩ; AC ZKA FAIL BY 1.20–1.46%; NO CORNER PASS.** This is the first topology in the comparison to produce a simultaneous nominal active-region point with acceptable current balance. The next controlled task is to inspect the small-signal model/port contribution to the remaining 1–1.5% impedance error without changing the fixed fixture or fitting component values blindly.


## Candidate B — output mirror-ratio refinement (workflow run #6)

Workflow run: [47188013295](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47188013295)
Generator: `scripts/generate_v1r_c5_candidate_b_output_ratio.py`
Fixed comparison point: R_PLOAD_SET = 8.20 kΩ; reference PNP emitter resistor = 2.5 kΩ; single-NPN sink and all other fixture/model settings unchanged. The output PNP emitter resistor was varied from 2.47 to 2.53 kΩ to adjust the mirror ratio/current balance, not to fit impedance.

| Output PNP R_E | PNP VEC | PNP VBC | NPN VCE | NPN VCB | source/sink mismatch | ZKA @1 kHz |
|---:|---:|---:|---:|---:|---:|---:|
| 2.47 kΩ | 2.581 V | 1.738 V | 6.111 V | 5.484 V | 0.337% | 59.023 kΩ |
| 2.48 kΩ | 4.030 V | 3.188 V | 4.663 V | 4.036 V | 0.422% | 58.982 kΩ |
| 2.49 kΩ | 5.447 V | 4.605 V | 3.248 V | 2.620 V | 0.505% | 58.939 kΩ |
| 2.50 kΩ | 6.831 V | 5.990 V | 1.865 V | 1.237 V | 0.587% | 58.892 kΩ |
| 2.51 kΩ | 8.184 V | 7.344 V | 0.514 V | -0.114 V | 0.329% | 58.805 kΩ |

At 2.52 kΩ and 2.53 kΩ, the NPN sink is clearly saturated. At 2.51 kΩ, NPN VCB is already negative, so that point is rejected despite its VCE being close to 0.5 V. The four lower-resistance points are DC-valid, but their ZKA values remain +1.20% to +1.42% above the 58.194 kΩ reference. Lowering the output emitter resistor improves current balance but does not close the AC impedance gate; raising it consumes NPN compliance and eventually saturates the sink.

Disposition: output mirror-ratio refinement does not produce a complete candidate-B PASS. The best current-balance point is 2.47 kΩ (0.337% mismatch) with positive device margins, but ZKA is +1.42%. The 2.50 kΩ baseline has more PNP headroom and remains DC-valid, with ZKA +1.20%. Do not promote either value or start corners. Candidate B remains **NOMINAL DC VALID / AC IMPEDANCE FAIL**.
