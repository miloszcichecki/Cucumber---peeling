# CAB-FENDER — current authoritative baseline R0.1

Date: 2026-12-07  
Project branch: `cab-fender-twin-bassman`  
R0.5 filter baseline source commit before the R0.6 output-interface revision: `e0e7038f03070b9fb4fc72e74406afe2ef5c2948`
The branch HEAD contains subsequent R0.6 implementation and CI commits; use the branch HEAD and this file as the current index.  
Checkpoint recovered: `RESTORE_POINT_R3.35_2026-12-07.md`  
Implementation baseline: **R0.6 output-isolated full cascade**  
This file is the current index. If an older report disagrees with this file or the R0.6 device-validation files, use the newer R0.6 evidence identified below.

## 1. Scope — do not mix projects

This branch covers two cabinet-response simulators only:

- Fender Twin Reverb 2x12 — Jensen C12N reference.
- Fender Tweed Bassman 5F6-A 4x10 — Jensen P10R reference.

Shared hardware concept: one +12 V / 0 V / -12 V supply bus, with local filtering on each card. Planned common board envelope: 60 x 90 mm. This is separate from the Fender Twin AB763 amplifier reconstruction and its own circuit revisions.

## 2. Authoritative current circuit files

**Use these as the active R0.6 implementation:**

- `cabinet-simulators/device-validation/CAB_FENDER_FULL_CASCADE_AC_R0.6.cir` — complete ideal-op-amp reference cascade with 680 ohm output isolators.
- `cabinet-simulators/device-validation/CAB_FENDER_FULL_CASCADE_TLE2074_TI_R0.3.cir` — complete finite-device cascade using the TI model and 680 ohm output isolators.
- `cabinet-simulators/TLE2074_TI_SLOJ114_LEVEL2_R0.1.lib` — TI SLOJ114 Level-2 model used by the device run.
- `cabinet-simulators/device-validation/validate_full_cascade_r06.py` — independent 2,001-point equation reference including the output divider.
- `cabinet-simulators/device-validation/validate_full_cascade_ngspice_r06.py` — ngspice-vs-equation comparison.
- `cabinet-simulators/device-validation/validate_tle2074_full_cascade_r03.py` — finite-device AC comparison.
- `cabinet-simulators/device-validation/run_revised_full_cascade_tolerance_r01.py` — precision-map 512-sample passive Monte Carlo used by CI.
- `cabinet-simulators/device-validation/validate_practical_tolerance_r06.py` — procurement-grade 1% resistor / 5% film-capacitor Monte Carlo.
- `cabinet-simulators/device-validation/validate_tle2074_transient_r02.py` — transient swing and amplitude-linearity checks at the isolated output jacks.

R0.6 carries forward the R0.5 filter network unchanged (revised R3.34 low-frequency sections, reconciled upper-band PEQ values and Bassman K-CBM reference geometry) and adds 680 ohm series output isolators after the final-stage feedback nodes. The 100 kOhm output loads now sit at the external jack nodes. R0.5 is retained as the pre-isolator filter baseline; R0.4 is historical.

## 3. Current nominal design values

### Twin 2x12

LF section:
- HP1 dipole RC: 31.0 kOhm / 47 nF.
- Buffer between HP1 and HP2 is required.
- HP2 Sallen-Key high-pass: 64.0 kOhm / 64.0 kOhm, 22 nF / 22 nF; K = 1 + 100 kOhm / 98.0 kOhm.
- Loaded output divider: 9.09 kOhm series, 10.0 kOhm shunt, 100 kOhm load.

R0.6 upper-band MFB branches (R0.5 filter values carried forward; R_IN / R_FB / R_GND / R_SUM):
- T1: 11.8 kOhm / 24.9 kOhm / 3.09 kOhm / 24.9 kOhm.
- T2: 16.2 kOhm / 34.0 kOhm / 825 Ohm / 35.7 kOhm.
- T3: 9.53 kOhm / 18.7 kOhm / 909 Ohm / 14.3 kOhm.
- T4: 7.87 kOhm / 17.0 kOhm / 464 Ohm / 38.3 kOhm.
- Summer feedback: 6.19 kOhm.
- Final LP2: R1 = R2 = 2.21 kOhm; Rg = 10.5 kOhm; Rf = 5.11 kOhm; capacitors 10 nF / 10 nF.
- Output interface: 680 ohm THT series resistor after the feedback node; 100 kOhm is the assumed external jack load.

### Bassman 4x10

LF section:
- HP1 dipole RC: 33.2 kOhm / 47 nF.
- Buffer between HP1 and HP2 is required.
- HP2 Sallen-Key high-pass: 75.0 kOhm / 75.0 kOhm, 22 nF / 22 nF; K = 1 + 13.8 kOhm / 10.0 kOhm.
- Loaded output divider: 12.4 kOhm series, 10.0 kOhm shunt, 100 kOhm load; followed by the buffered output stage.

R0.6 upper-band MFB branches (R0.5 filter values carried forward; R_IN / R_FB / R_GND / R_SUM):
- B1: 15.0 kOhm / 30.9 kOhm / 4.42 kOhm / 26.7 kOhm.
- B2: 10.9 kOhm / 19.8 kOhm / 1.74 kOhm / 15.0 kOhm.
- B3: 11.5 kOhm / 20.9 kOhm / 768 Ohm / 20.5 kOhm.
- B4: 8.66 kOhm / 16.5 kOhm / 549 Ohm / 31.6 kOhm.
- Summer feedback: 5.56 kOhm.
- Final LP2: R1 = 2.64 kOhm; R2 = 2.61 kOhm; Rg = 10.0 kOhm; Rf = 5.11 kOhm; capacitors 10 nF / 10 nF.
- Output interface: 680 ohm THT series resistor after the feedback node; 100 kOhm is the assumed external jack load.

### Bassman geometry convention

Use the TAD K-CBM 4x10 reproduction as the documented partial-open reference. The effective dipole scale L_eff = 0.5334 m is based on the published 533.4 mm baffle width. It is a reproducible modelling convention, **not** a measured rear-aperture path. The exact rear-panel/opening dimensions remain unpublished/unmeasured. Do not reinstate the withdrawn 75.4 L vented-box alignment as the Bassman reference.

## 4. Validation evidence — current status

### R0.6 nominal full-band response

The R0.6 2,001-point analytical design gate reports:

| Metric | Twin 2x12 | Bassman 4x10 |
|---|---:|---:|
| 1 kHz gain at external jack | 0.999947 V/V | 1.002034 V/V |
| Full-band RMS error | 0.03718 dB | 0.05798 dB |
| Maximum absolute error | 0.16781 dB | 0.12587 dB |
| Frequency of maximum error | 2.851 kHz | 126.5 Hz |

Nominal channel mismatch at 1 kHz: +0.0180 dB.

### Executed ngspice and TI device validation

GitHub Actions run [47748559572](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47748559572) completed successfully. It executed:
1. the 2,001-point independent R0.6 equation gate;
2. both complete ideal R0.6 cascades in ngspice;
3. the 512-sample passive tolerance Monte Carlo;
4. both complete R0.3 cascades using 20 TI SLOJ114 Level-2 TLE2074 channels at +/-12 V;
5. a practical 1% resistor / 5% film-capacitor Monte Carlo;
6. three TI transient/headroom and amplitude-linearity tests.

The captured logs report:
- Ideal R0.6 ngspice comparison: maximum deviation from the independent equations 0.1920% (Twin) and 0.0831% (Bassman).
- TI finite-device AC comparison: maximum response deviation 0.0182 dB (Twin) and 0.0077 dB (Bassman).
- The TI transient validator passed at 2 V peak / 1 kHz, 2 V peak / 4 kHz, and 4 V peak / 4 kHz. The largest measured internal peak was 9.5489 V at the Bassman HP2 output in the 4 V peak / 4 kHz test, below the validator's 10.5 V limit (0.9511 V margin). The 2 V tests used an 8.0 V limit.

The R0.4 full-cascade workflow run **47724365278** remains a historical regression check only; it does not replace the R0.6 validation above.

### R0.6 precision-map Monte Carlo

The executed R0.6 CI map is not an all-standard-parts map. It uses 28 resistors at 0.1%, 24 MFB resistors at 0.25%, 15 resistors at 1%, 23 capacitors at 1%, and 3 capacitors at 2.5%. The R0.6 artifact for run 47747977906 reports 512/512 samples inside the deliberately tighter response gates:
- Twin: RMS max 0.1451 dB; maximum absolute response error max 0.3485 dB.
- Bassman: RMS max 0.1756 dB; maximum absolute response error max 0.3824 dB.

This proves the R0.6 filter network with that precision map. It does **not** mean those precision grades are mandatory for procurement.

### R0.6 practical-grade tolerance Monte Carlo — procurement gate

The practical-grade tolerance test is now a reproducible CI step, not an exploratory calculation. It uses 512 independent samples with seed 20261207 over 2,001 logarithmic frequency points from 20 Hz to 20 kHz. All 67 fitted resistors (including both 680 ohm output isolators) are varied by +/-1%; all 26 capacitors are varied by +/-5%. The two 100 kOhm external input loads are held fixed.

| Metric | Twin | Bassman |
|---|---:|---:|
| RMS error p50 | 0.273 dB | 0.306 dB |
| RMS error p95 | 0.458 dB | 0.510 dB |
| RMS error p99 | 0.573 dB | 0.611 dB |
| Maximum RMS error in 512 samples | 0.712 dB | 0.739 dB |
| Maximum absolute error p50 | 0.618 dB | 0.737 dB |
| Maximum absolute error p95 | 0.939 dB | 1.184 dB |
| Maximum absolute error p99 | 1.103 dB | 1.394 dB |
| Worst absolute error in 512 samples | 1.438 dB | 1.529 dB |

The maximum sampled 1 kHz inter-channel mismatch was 0.524 dB (sampled range -0.524 to +0.496 dB). All 512/512 samples passed:
- Twin: RMS <= 0.75 dB and maximum absolute error <= 1.50 dB.
- Bassman: RMS <= 0.75 dB and maximum absolute error <= 1.55 dB.
- Inter-channel 1 kHz mismatch <= 0.60 dB.

This supports ordinary 1% THT resistors and 5% film capacitors without hand selection. The 95th-percentile worst-point error is below 1.2 dB in both channels; the worst sample is about 1.53 dB. The precision-map Monte Carlo above remains an additional engineering margin test, not a procurement requirement.

Limits: independent uniform tolerances do not prove all-components-at-one-extreme corners, correlated manufacturing lots, temperature coefficients, aging or hardware yield. This test also varies around the current nominal values; it does not yet validate substitutions caused by E24/E96 nominal-value rounding or actual Polish stock availability. Those are part of BOM closure.

### Nearest-E96 nominal substitution screen — NOT ADOPTED

A separate candidate screen ([CI run 47748977272](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47748977272)) rounded the non-standard nominal values to nearby E96 1% values (Twin HP2 63.4 kOhm / 63.4 kOhm and 97.6 kOhm; selected Bassman PEQ/summer/LP values 13.7 kOhm, 16.9 kOhm, 11.0 kOhm, 19.6 kOhm, 21.0 kOhm, 5.62 kOhm and 2.61 kOhm). This candidate was not accepted:
- Twin worst sampled error: 1.605 dB; 99.80% of samples met the current practical gate.
- Bassman worst sampled error: 1.615 dB; 99.41% of samples met the current practical gate.
- The 100% yield gate was not met.

Therefore these rounded candidate values must not be copied into the active R0.6 netlists or BOM. Keep the validated R0.6 nominal values until exact stocked values or series-combination substitutions are checked and revalidated. This is a procurement-candidate failure, not a failure of the active R0.6 design, which passed its own 1% / 5% tolerance gate.

## 5. Procurement rule — do not over-specify parts

The binding practical preference from R3.35 is:
- ordinary Poland-available THT resistors, normally 1%;
- ordinary film capacitors, normally 5%;
- no mandatory 0.1% resistors, 1% film capacitors or matched capacitor pairs;
- accept approximately 1 dB as a practical acoustic-response deviation where it does not compromise electrical safety, stability, driver protection or thermal limits.

The R0.6 precision Monte Carlo is retained as engineering evidence, not as the purchase specification. Before BOM release, map the active nominal values to practical purchasable E-series parts and validate any rounded/substituted values; the standard-grade +/-1% / +/-5% tolerance screen is now in repository CI. Do not silently substitute precision parts as a condition of passing.

## 6. Superseded / historical material — do not mix into the active design

- R3.35 is the recovered restore point and procurement/tolerance decision snapshot. It is not the latest branch HEAD.
- R3.34 is the previous LF design checkpoint. Its LF values remain the basis of R0.5 and R0.6; the R0.5 PEQ revision superseded earlier upper-band candidates, and R0.6 carries those filter values forward with the new output interface.
- R0.4 full-cascade deck and reports are historical regression references. R0.5 is the pre-isolator baseline; use R0.6 for the active complete circuit.
- Earlier conflicting acoustic response tables are superseded by the reconciled target equations and generated target vectors.
- The withdrawn Bassman 75.4 L vented alignment is not the active Bassman geometry reference.
- Earlier TI full-cascade diagnostic R0.1 and the pre-isolator TI R0.2 deck are historical; use TI R0.3 and the successful R0.6 validation run.
- Do not use any older candidate PEQ or tolerance map unless a new checkpoint explicitly restores it.

## 7. Electrical loading and supply-budget follow-up

### TLE2074 rail-current budget

The R0.6 combined Twin + Bassman cascade uses 20 TLE2074 amplifier channels total (10 per cabinet), corresponding to five quad packages if implemented with TLE2074s. TI Rev. D specifies 2.4 mA typical and 2.8 mA maximum supply current per amplifier at +/-15 V, no load. A conservative card-pair budget is therefore 56 mA per rail for the 20 channels, with a 50% design reserve giving approximately 84 mA per rail. This excludes the planned microphone and Master cards. The datasheet current specification is at +/-15 V; the actual +/-12 V macro-model OP current was measured in run 47748540424. See [TI TLE207x datasheet, Rev. D](https://www.ti.com/lit/ds/symlink/tle2074.pdf).

### Output capacitive-load finding

The first no-isolator full-cascade test with 100 pF directly across each output showed high-frequency peaking above the 100 kHz reference: Twin +3.86 dB at approximately 4.17 MHz; Bassman +4.82 dB at approximately 3.94 MHz. This is an observed output-response peak, not a measured phase margin and not proof of sustained oscillation. It motivated the 680 ohm output-isolator revision.

The 680 ohm series output isolator is now part of the active R0.6 SPICE netlists after each final Sallen-Key feedback node, with the 100 kOhm output load at the jack. GitHub Actions run [47748540424](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47748540424) passed all five external-capacitance cases for both R0.6 cascades. The worst high-frequency peak was +0.136 dB (Bassman at 100 pF); Twin had no peak above its 100 kHz reference, and all 470 pF–4.7 nF cases peaked at the 100 kHz boundary.

The same run measured the TI macro-model operating-point currents at +/-12 V: 34.000 mA from the positive rail and 33.999 mA from the negative rail for the 20-channel combined cascade. This is a model result, not a measured physical-board current. The conservative TI datasheet design budget remains 56 mA per rail (2.8 mA maximum x 20 channels at +/-15 V), with about 84 mA per rail recommended including 50% reserve.

A simple loaded-divider calculation for the 680 ohm isolator and 100 kOhm input gives less than 0.07 dB attenuation at 20 kHz for 100–470 pF cable capacitance; at a 10 kOhm input and 470 pF it is about 0.58 dB. At the extreme 4.7 nF / 100 kOhm case the calculated 20 kHz attenuation is about 0.70 dB. The 680 ohm series resistor is therefore the active R0.6 line-output component; the 100 kOhm jack load in the SPICE deck is an assumed external input load, not a mandatory shunt resistor to fit on the PCB.

The 680 ohm isolator is part of the active R0.6 SPICE circuit and must be carried into the final schematic and BOM. The cap-load screen itself is not a direct loop-gain/phase-margin measurement; separate per-channel and loaded-final-stage loop-gain tests are recorded below.

### Per-channel loop-gain screen

A 20-channel Middlebrook-style series-injection test was executed using the TI SLOJ114 Level-2 model at +/-12 V. GitHub Actions run [47748540312](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47748540312) completed successfully. The test broke each amplifier's output-to-feedback connection in turn, injected 1 V AC, and reconstructed the local loop gain from the measured op-amp output.

- All 20 amplifier loops had a 0 dB crossover between 3.94 MHz and 9.69 MHz.
- Minimum measured phase margin: 66.40 degrees (Twin and Bassman LF unity buffers).
- Maximum measured phase margin: 82.47 degrees (Twin summer).
- All 20 channels exceeded the screening threshold of 45 degrees.
- No -180 degree phase crossing occurred in the 1 Hz–100 MHz sweep, so no finite gain-margin value was extracted. Do not describe this as an infinite gain margin.

This is a strong small-signal local-loop result for the TI Level-2 model, but the model header specifies +/-15 V and the simulation was run at +/-12 V. It does not replace hardware measurements or component-corner verification. The separate loaded final-stage loop-gain rerun with the 680 ohm isolator and external capacitive loads is recorded below.

### Loaded final-stage loop-gain screen

A second Middlebrook-style test measured the two final Sallen-Key output-stage loops using the production R0.6 output interface, 100 kOhm output load and external capacitance connected on the jack side. GitHub Actions run [47748540287](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47748540287) passed all six cases:

| Output stage | 100 pF | 470 pF | 1 nF |
|---|---:|---:|---:|
| Twin final LP2 phase margin | 83.34° | 84.16° | 84.21° |
| Bassman final LP2 phase margin | 82.92° | 83.76° | 83.80° |

All six cases exceeded the 45° screening threshold. No -180° phase crossing occurred in the 1 Hz–100 MHz sweep, so gain margin remains unquantified within that sweep. Together with the 20-channel un-loaded loop matrix and the full-cascade output-capacitance screen, this closes the model-based small-signal stability screening for the currently tested 680 ohm output interface. It does not replace physical measurements or component-corner verification.

## 8. Remaining release gates

R0.6 has passed nominal analytical, ideal ngspice, TI finite-device AC, sampled precision-map tolerance, transient, 20-channel nominal loop-gain and loaded final-stage stability screens. The following are still open and must not be reported as passed:

1. Stability under component corners, temperature and physical hardware variation. Nominal TI-model phase-margin screens passed; gain margin was not bounded because no -180 degree crossing occurred within the 100 MHz sweep.
2. Noise and distortion assessment, including realistic source/load conditions.
3. Physical quad-package/channel crosstalk and thermal verification. The model operating point and conservative supply budget are documented, but package-level and board-level measurements remain open.
4. Polish-stock procurement mapping and E-series nominal-value substitution/rounding checks, including a tolerance rerun for any changed nominal values.
5. Physical acoustic validation against actual cabinets/drivers; Bassman rear-opening geometry remains an explicit modelling convention.
6. Final production schematic, Poland-available priced BOM, 60 x 90 mm PCB layout and DRC.
7. Hardware prototype measurements.

**Release status: NOT YET FABRICATION-RELEASED.** R0.6 is the active SPICE baseline. Do not reopen its passed AC, tolerance, transient and nominal stability checks unless a later circuit change invalidates them. Continue with the remaining gates above.
