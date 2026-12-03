# AB763 V1R C5 cascode diagnostic checkpoint — 2026-12-03

## Repository
- Branch: `main`
- C5 corrected-fixture run commit: `9a8f0d09adbfe597ba3468e25758dadabb7e4062`
- C5 result documentation commit follows this checkpoint.
- C3 canonical deck remains unchanged: `tests/AB763_V2B_CASCADE_C3_2N5088.cir`
- C4 failure evidence remains preserved in artifact `15761390830`.
- C5 corrected evidence is preserved in artifact `15761692223`.

## Verified C4 evidence
Artifact `ab763-v1r-c4-selected-nominal-evidence` was downloaded and inspected directly.
At 27 °C, one representative low-corner case:
- KA = 2.172600 V
- PN1 = 3.158048 V
- Q_NLOAD current = 1.334602 mA
- Q_PLOAD current = 1.325401 mA
- Q_NLOAD VCE = 0.164696 V
- Q_PLOAD VEC = 8.032404 V
- ZKA at 1 kHz = 5.7135 kΩ

This confirms the NPN sink is close to saturation and the measured port impedance is far below the 58.194 kΩ reference. Current mismatch is only about 9.2 µA in this particular case, so matching DC currents alone cannot repair the output impedance.

## C5 candidate
- C5 uses an NPN common-base cascode above the existing NPN sink.
- Cascode base divider: 100 kΩ / 49.9 kΩ from +15 V to ground.
- PNP emitter-resistor nominal trim sweep: 2.860 kΩ, 2.865 kΩ, 2.870 kΩ, 2.875 kΩ, 2.880 kΩ.
- The generator starts from C3 but writes separate candidate decks; it does not overwrite C3.
- Uses the same KA test bias and 1 kHz ZKA measurement method as C4.
- The corrected generator reproduces the C4 bias-helper devices and nominal fixture values before inserting the cascode.

## Corrected C5 CI run and measured results
- Corrected workflow run: `47177952230`, status completed / success.
- Job: `nominal-cascode`; all seven steps completed successfully.
- Evidence artifact: `15761692223`.
- The earlier run `47177604697` is invalid for topology comparison because its deck omitted the C4 bias-helper transistors. Do not use its numerical results.

All five corrected-fixture nominal cases completed at 27 °C:

| R_PLOAD_E | Q_NLOAD VCE | Q_NCAS VCE | Q_PLOAD VEC | ZKA @ 1 kHz |
|---:|---:|---:|---:|---:|
| 2.860 kΩ | 1.2996 V | 6.5757 V | 0.3384 V | 4.020 kΩ |
| 2.865 kΩ | 1.2996 V | 6.5661 V | 0.3419 V | 4.230 kΩ |
| 2.870 kΩ | 1.2996 V | 6.5559 V | 0.3461 V | 4.509 kΩ |
| 2.875 kΩ | 1.2995 V | 6.5449 V | 0.3511 V | 4.905 kΩ |
| 2.880 kΩ | 1.2995 V | 6.5327 V | 0.3574 V | 5.503 kΩ |

- Q_NLOAD current: approximately 1.32717 mA.
- Q_PLOAD current: approximately 1.32185–1.32188 mA.
- Q_NCAS current: approximately 1.32505 mA.
- The PNP/NPN source-sink mismatch is approximately 5.3 µA (about 0.4%); gross DC current imbalance is not the cause.
- ZKA is only 4.02–5.50 kΩ, i.e. 6.9–9.5% of the 58.194 kΩ reference (error −93.1% to −90.5%). The small 100 Hz–10 kHz variation confirms this is not a narrow single-frequency issue.
- The NPN sink now has about 1.30 V VCE and the cascode device about 6.53–6.58 V VCE, so the original NPN saturation problem is materially relieved.
- However, Q_PLOAD has only about 0.34–0.36 V VEC. Its high-side compliance is now the leading suspect for the remaining low port impedance. This is a diagnosis to test, not yet a proven root cause.

## Decision
- C4 = FAIL.
- C5 = FAIL against the 58.194 kΩ impedance target. CI success means the simulations ran, not that the circuit passed.
- Do not select any of the five R_PLOAD_E values as a solution.
- Do not relax the acceptance criteria.
- C3 and C4 evidence remain immutable; C5 remains an experimental candidate, not the canonical solution.

## Next steps
1. Keep the existing NPN cascode and its 100 kΩ / 49.9 kΩ bias unchanged for the first isolation experiment.
2. Run a small, targeted PNP-side compliance diagnostic: vary the PNP bias network (not another broad R_PLOAD_E sweep), record PNP VEC, PNP current, PN1, both NPN VCE values, current balance and complex ZKA at 100 Hz / 1 kHz / 10 kHz.
3. Include a same-fixture baseline point and reject any point that only raises ZKA by moving the KA operating point or materially unbalancing source/sink current.
4. If increased PNP compliance does not restore ZKA, isolate the 61.7 kΩ AC shunt/reference definition and measure the PNP source output impedance separately before changing topology.
5. Run 0 °C / 50 °C corners only after a physically acceptable nominal point exists.


## Follow-up diagnosis — current continuation (2026-12-03)

The PNP compliance experiment was extended with isolated measurements and controlled one-variable sweeps. C3 and C4 remain unchanged and immutable.

### PNP compliance result
- Workflow run: `47179648250`; evidence artifact: `15761133279`; ngspice 45.2.
- The isolated PNP-side case `HEADROOM_1` uses R_PLOAD_E = 2.5 kΩ and R_PLOAD_BBOT = 124 kΩ while retaining the 100 kΩ / 49.9 kΩ NPN cascode divider.
- At that point: Q_PLOAD VEC = 8.1897 V, Q_NCAS VCE = 0.05094 V, Q_NLOAD VCE = 0.5323 V, ZKA @ 1 kHz = 21.6885 kΩ.
- The PNP compliance problem is relieved, but the NPN cascode remains saturated. C5 is still FAIL against the 58.194 kΩ port-impedance reference.
- The exploratory 46 kΩ / 47 kΩ / 48 kΩ variants also changed the NPN cascode divider; they are not clean PNP-only comparisons and must not be used to select a final value.

### Isolated PNP source output impedance
- Corrected workflow run: `47180862447`; evidence artifact: `15761649504`.
- The DC load was corrected to use the measured Q_NCAS collector current, not the Q_PLOAD current. The earlier isolated artifact `15761333596` used the wrong DC load current and is invalid for operating-point comparison.
- With the corrected load, the isolated PNP source gives:
  - BASELINE: 4.846 kΩ @ 1 kHz, with PNP VEC = 0.3461 V.
  - HEADROOM_1: 969.6 kΩ @ 1 kHz, with PNP VEC = 8.1897 V.
  - HEADROOM_2: 932.8 kΩ @ 1 kHz, with PNP VEC = 8.8249 V.
- This establishes that the PNP source itself has high output impedance once its compliance is corrected. The low full-port ZKA is therefore not explained by PNP source Rout alone.

### PN1 pull-up allocation sweep
- Workflow run: `47181123413`; evidence artifact: `15762738701`.
- R_PN1_PULLUP was swept from 680 kΩ to 1.3 MΩ with the PNP HEADROOM_1 network and NPN bias held fixed.
- ZKA @ 1 kHz remained 21.557–21.689 kΩ.
- Q_NCAS VCE remained only 0.047–0.059 V; Q_PLOAD VEC remained approximately 7.95–8.19 V.
- Decision: the pull-up resistor alone does not recover the cascode's active-region headroom. No value selected.

### Fine PNP current trim
- Workflow run: `47181278821`; evidence artifact: `15763316327`.
- R_PLOAD_E was swept from 2.475 kΩ to 2.510 kΩ in 5 Ω steps, with the NPN sink and cascode bias held fixed.
- ZKA @ 1 kHz remained 21.557–22.117 kΩ.
- Q_NCAS VCE remained only 0.047–0.066 V. PNP VEC remained approximately 7.81–8.34 V.
- Decision: fine PNP current trim does not resolve the NPN cascode saturation. No value selected.

### Current test in progress
- A fine NPN sink-bias trim has been added in `scripts/generate_v1r_c5_npn_current_trim.py` and workflow `.github/workflows/ab763-v1r-c5-npn-current-trim.yml`.
- It sweeps R_NLOAD_BTOP from 339.5 kΩ to 340.5 kΩ while holding the PNP HEADROOM_1 network, R_PN1_PULLUP = 1.3 MΩ and the 100 kΩ / 49.9 kΩ cascode divider fixed.
- Workflow run `47181497034` was in progress when this checkpoint was written. Do not infer a PASS or use any uninspected result.

## Updated decision and resume point
- C3 canonical deck: unchanged.
- C4: FAIL; prior evidence remains unchanged.
- C5: FAIL; no final component values selected and no acceptance gates relaxed.
- PNP high-side compliance is no longer the leading unresolved issue after the corrected isolated Rout measurement.
- The dominant observed fault remains Q_NCAS saturation (VCE approximately 0.05 V) and low full-port ZKA.
- Resume by inspecting the actual logs/artifact for workflow run `47181497034`. If the fine NPN bias trim does not move Q_NCAS into forward-active operation while preserving Q_NLOAD and Q_PLOAD headroom and the 58.194 kΩ impedance target, stop resistor-only trimming and diagnose the NPN cascode topology / bias reference as a whole. Do not modify C3 or C4 and do not call C5 PASS without the complete measured gates.


## Continuation checkpoint — cascode base-bias and source-current diagnosis (2026-12-03)

### Fine NPN sink-current trim
- Workflow run: `47181497034`; artifact: `15760794590`; ngspice 45.2.
- R_NLOAD_BTOP = 339.5–340.5 kΩ, 200 Ω steps around the nominal 340 kΩ fixture.
- Q_NCAS VCE remains 47.2–55.6 mV; Q_NLOAD VCE rises only 0.387–0.678 V.
- ZKA @ 1 kHz remains 21.551–21.800 kΩ.
- Disposition: fine trim does not recover the upper NPN cascode from saturation. No value selected.

### Cascode-base divider sweep
- Workflow run: `47181934755`; artifact: `15761619265`.
- R_NCAS_BTOP swept 100–330 kΩ with R_NCAS_BBOT=49.9 kΩ.
- At 100–120 kΩ, Q_NCAS remains saturated (VCE 50.9–61.9 mV; VCB about -0.57 to -0.58 V).
- At 150 kΩ and above, the upper NPN is driven toward cutoff and PN1 rises toward the positive rail; Q_NCAS collector current falls from 1.205 mA at 150 kΩ to effectively zero at 270–330 kΩ.
- ZKA @ 1 kHz falls to about 2.4–2.6 kΩ in these cutoff cases.
- Disposition: changing the upper cascode divider alone does not produce a valid operating point. No value selected.

### Higher cascode-base bias sweep
- Workflow run: `47182228106`; artifact: `15763352178`.
- R_NCAS_BTOP swept 50–100 kΩ, fixed R_NCAS_BBOT=49.9 kΩ.
- Q_NCAS remains saturated across all cases: VCE approximately 43.5–50.9 mV and VCB approximately -0.59 V.
- The lower NPN's collector-base margin improves as PN1 rises, but the upper NPN still clamps in saturation. ZKA @ 1 kHz ranges 17.9–21.7 kΩ.
- Disposition: the present bias-divider-only cascode implementation cannot establish the required collector headroom. No value selected.

### Important circuit interpretation
The two NPN devices in the diagnostic cascode are not both in forward-active operation. In the 100 kΩ upper-base-divider case:
- Q_NLOAD: VCE ≈ 0.532 V, VCB ≈ -0.096 V (near saturation / inadequate collector-base margin).
- Q_NCAS: VCE ≈ 0.051 V, VCB ≈ -0.581 V (deep saturation).
The upper device's collector is PN1 and its emitter is NLOAD_C; the measured PN1−NLOAD_C difference remains only about 50 mV while its base is roughly 0.58 V above its collector. This is a topology/bias-headroom problem, not a component-tolerance refinement.

The prior PNP emitter-resistor fine sweep (2.475–2.510 kΩ) was not an effective way to trim collector current: the PNP collector current barely moved. The next controlled variable is the PNP base-divider return resistor R_PLOAD_BBOT, which directly changes the PNP base bias and should expose whether additional source current can move PN1 above the cascode base while preserving both NPN devices' active-region margins. The dedicated workflow is:
- `scripts/generate_v1r_c5_pnp_base_bias_sweep.py`
- `.github/workflows/ab763-v1r-c5-pnp-base-bias-sweep.yml`
- Workflow run `47182466171` was still running when this checkpoint was prepared. Do not infer its outcome.

### Private Fender Twin repository cross-reference
The private `Fender-Twin-Reverb-simulator-` repository was consulted as the source-of-truth reference, not as a source of arbitrary substitute resistor values:
- `AB763_EXECUTION_RESTORE_POINT_R1_15_2026-12-03.md` confirms that the full original factory AB763 reference is still incomplete and must not be described as a completed simulation.
- `RACK15_PI_AB763_GRID_LOAD_INTEGRATION_RESULTS_2026-12-01.md` provides a source-derived downstream PI boundary: two 100 nF coupling capacitors and 220 kΩ grid-leak loads per phase. It explicitly does not claim that the 6L6GC/OT/speaker power stage is represented.
- `RACK15_T1A_LOADED_AB763_TMB_VOLUME_AUDIT_2026-12-01.md` confirms the actual passive TMB/Volume topology and the material effect of real pot taper and loading.
These are useful reference constraints for later integrated blocks. They do not validate the current C5 cascode, and their component values must not be transplanted into C5 without a matching circuit boundary.

## Updated status
- C3 canonical source deck remains unchanged.
- C4 remains FAIL.
- C5 remains FAIL; no final component values selected.
- The latest evidence makes it inappropriate to continue blind resistor tweaking around the existing two-NPN cascode. First establish a valid current-source/current-sink balance and active-region DC headroom; only then measure port impedance.
- Keep the 58.194 kΩ target as a reference measurement, not a knob to fit by altering topology or acceptance gates.


### PNP base-divider current sweep
- Workflow run: `47182466171`; artifact: `15761489738`.
- Unlike the ineffective emitter-resistor trim, changing R_PLOAD_BBOT from 124 kΩ to 115 kΩ changes the PNP collector current from about 1.291 mA to 1.322 mA and moves PN1 from 3.58 V to about 11.36 V.
- At R_PLOAD_BBOT=115 kΩ:
  - Q_PLOAD VEC ≈ 0.317 V (PNP is near saturation / insufficient high-side compliance).
  - Q_NLOAD VCE ≈ 1.300 V and VCB ≈ +0.672 V.
  - Q_NCAS VCE ≈ 7.068 V and VCB ≈ +6.441 V.
  - ZKA @ 1 kHz ≈ 2.886 kΩ.
- At R_PLOAD_BBOT=124 kΩ:
  - Q_PLOAD VEC ≈ 8.190 V.
  - Q_NLOAD VCB ≈ -0.096 V.
  - Q_NCAS VCE ≈ 0.051 V and VCB ≈ -0.581 V.
  - ZKA @ 1 kHz ≈ 21.689 kΩ.
- The PNP base divider is therefore a real control of the load-line balance. The coarse sweep shows a sharp transition between PNP compliance loss and NPN cascode saturation; neither endpoint is acceptable. No value selected.

### Current fine crossover experiment
- A 1 kΩ-step sweep of R_PLOAD_BBOT from 115 kΩ through 124 kΩ has been added to locate the transition more precisely.
- Workflow run: `47182713672`; at checkpoint time it was still running. Inspect the artifact before making any operating-point decision.
- Required simultaneous checks remain: PNP VEC with meaningful margin above saturation, both NPN devices forward-active with positive VCB/VCE margin, and ZKA approaching the measured 58.194 kΩ reference. Matching impedance alone is insufficient.


### Fine PNP/NPN load-line crossover — completed
- Workflow run: `47182713672`; artifact: `15763675791`; ngspice 45.2.
- R_PLOAD_BBOT was swept in 1 kΩ steps from 115 kΩ to 124 kΩ.
- The 115–120 kΩ side places both NPN devices in forward-active operation, but the PNP source is near saturation: PNP VEC ≈ 0.317–0.417 V. ZKA @ 1 kHz rises from 2.89 kΩ to 20.34 kΩ.
- The 121–124 kΩ side restores PNP compliance (VEC ≈ 7.30–8.19 V), but Q_NCAS becomes saturated: VCE ≈ 0.142 V at 121 kΩ and ≈0.051 V at 124 kΩ; VCB is negative.
- At 120 kΩ, Q_NLOAD and Q_NCAS are active, but PNP VEC is only 0.417 V and ZKA is 20.34 kΩ.
- At 121 kΩ, PNP VEC improves to 7.30 V, but Q_NCAS VCE falls to 0.142 V and VCB becomes -0.487 V.
- There is no acceptable overlap in this 1 kΩ sweep: the PNP source loses compliance before the upper NPN cascode gains adequate headroom. The measured 58.194 kΩ reference is not approached with simultaneous valid operating points.

### Engineering disposition after crossover
Stop resistor-only trimming of the current C5 PNP/NPN cascode arrangement. The limiting condition is the source/sink load-line intersection and insufficient simultaneous compliance, not a fine tolerance choice. Preserve all generated sweeps as diagnostic evidence; do not promote any swept value into the canonical deck.

Next design action: create a fresh, isolated current-source/current-sink architecture comparison with explicit DC compliance budgets for both polarities and separate AC Rout measurement only after the DC gates pass. Candidate architectures may include a rebiased high-side PNP source with adequate base drive, a simpler single-NPN sink, and a redesigned cascode with an independent reference/bias source. These are candidates for comparison, not selected solutions. Keep C3/C4 immutable and keep C5 FAIL until a valid DC operating point, AC impedance, transient behavior, and corner sweep all pass.
