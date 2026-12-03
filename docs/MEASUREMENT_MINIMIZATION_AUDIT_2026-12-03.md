# Measurement-minimization audit — discrete replacement readiness

Date: 2026-12-03  
Branch: `main`  
Audit baseline: M-026 archive commit `4df0dcc400182b029ce0d4b17b07bcd746810960`  
Purpose: retain only evidence that changes a real design decision for replacing factory stages with discrete circuitry. This is an evidence-planning audit, not a claim that the complete factory reference has passed validation.

## 1. Governing decision

The complete connected factory AB763 remains the comparison reference. Do not continue diagnostic measurements merely to explain every residual or populate every possible plot. A measurement is retained only when it determines topology/interface loading, DC bias/shared-rail loading, a block-boundary transfer or impedance, nonlinear/dynamic behaviour to be reproduced, or NFB/OT/speaker stability.

At the point of each discrete substitution, return to the frozen original reference and measure only the missing quantity for that specific boundary. Do not front-load all per-block measurements.

## 2. Existing evidence to reuse — do not repeat

| Evidence | Existing result | Disposition |
|---|---|---|
| Complete R0.7 NORMAL/VIBRATO transient and static AC | Full transient, full-speaker AC and 4-ohm diagnostic-control AC completed | REUSE |
| Full-connected AC/transient comparison | 100 Hz, 1 kHz and 10 kHz gain delta <=0.192%; phase delta <=0.620° | REUSE as spot-frequency diagnostic; do not promote to full AC-linearization PASS |
| Full-connected block-boundary transfer | 12 boundaries; 72 spot-frequency checks and 361-point 1 Hz–1 MHz matrix completed at the recorded operating point | REUSE as the small-signal transfer reference |
| Terminal input/output impedance | Full-connected sweeps completed; model-specific values recorded in STATUS.md | REUSE; do not repeat globally |
| Tone and speaker-proxy electrical corners | 20/20 AC decks completed | REUSE for the existing proxy and electrical control positions only |
| R0.8 electrode ledger | 52 electrode-to-ground averages and current statistics per channel; instrumentation perturbation negligible in tested window | REUSE; extract only the operating-point values needed for the block currently being replaced |
| Tremolo/LDR transient | 8 s diagnostic; oscillator 4.36925 Hz, LDR 61.6 kΩ–3.1805 MΩ; envelope modulation recorded | REUSE |
| Existing Middlebrook/NFB analysis | Historical analysis completed; unchanged loop path | REUSE unless OT, speaker load, or NFB elements are changed |
| M-022 two-port method validation | Independent AC-coupled 1 MΩ load: cascade/direct H error 4.2515e-5% max; phase 2.4261e-5° | REUSE; the general ABCD calculation is validated for that independent load |

These results are simulation/model evidence, not measurements of a physical production amplifier. Preserve that qualification.

## 3. Open investigations — decision-based disposition

### M-027 INT_TOP AC clamp

**Disposition: DEFER; NOT REQUIRED before beginning discrete replacement work.**

- Decision it could affect: whether the reverb subsystem can be represented as a simple independent one-port at the B03 boundary, or requires a coupled/multiport interface.
- Already known: M-025/M-026 show the direct-H and extracted-load fixtures have identical monitored DC operating points (maximum difference 0 V), while the loaded-transfer residual remains about 0.941193% max / 0.646492% RMS / 0.538672° max phase. The discrepancy is therefore not caused by the measured DC operating-point mismatch. M-022 independently validates the two-port calculation for a separate AC-coupled 1 MΩ load.
- What remains unknown: the contribution of the second signal connection at INT_TOP.
- Why it can wait: the reverb block is not the first discrete block to be replaced. The existing complete-connected transfer data remain the reference. At the point the reverb is removed, define the required interface from the actual retained neighbours; run the smallest multiport/boundary test only if the chosen equivalent cannot be derived from already retained evidence.
- Do not interpret the residual as permission to delete the reverb network or to claim a one-port equivalent has passed.

### 6L6GC screen-current model (G2)

**Disposition: REQUIRED before accepting a discrete output-stage replacement; not a prerequisite for preamp-stage replacement.**

- Decision it affects: output-stage screen-current draw, screen dissipation, compression and supply interaction under signal.
- Existing evidence: the provisional GE page-6 48-point residual screen shows a material mismatch (mean −2.308 mA; RMS 3.731 mA; largest normalized residual 16.04). The canonical G2 equation is independent of plate voltage while the source curves vary with plate voltage. The numeric digitization is provisional and has not been independently re-digitized from retained high-resolution rasters.
- Minimum required work when approaching the output stage: source-backed high-resolution digitization of the relevant GE screen-current curves over only the operating region used by the Twin output stage, retaining raw pixel coordinates and calibration. Use the page-4/page-6/page-7 cross-check only to establish source consistency where those curves overlap. Do not fit or promote an experimental model until the source points are verified.
- Keep the canonical `models/6l6gc.inc` unchanged until a separately validated model branch is accepted.

### Control-grid conduction, clipping and blocking

**Disposition: REQUIRED before claiming nonlinear equivalence for any tube stage that enters grid-current operation; defer until the relevant stage is being replaced.**

- Decision it affects: clipping onset/shape, asymmetric drive, blocking distortion and recovery.
- Existing limitation: positive G1 conduction is not implemented for the current tube proxies; those behaviours are not validated.
- Minimum test: for the specific stage being replaced, one full-connected transient input-level sweep around the onset of clipping and through the intended operating range, recording the stage boundary transfer and recovery. Add/validate the minimum grid-current behaviour needed to make that reference test meaningful. Do not collect per-pin waveforms that do not alter the replacement.

### Exact 7025 model

**Disposition: NOT REQUIRED as a separate model-selection campaign unless a source-backed electrical difference changes the replacement target.**

The current 12AX7 behavioural proxy is sufficient for the present AC reference only within its declared limitations. A special low-noise 7025 designation alone does not justify another measurement campaign. Revisit only if noise, microphonics, heater/cathode limits, or measured transfer/operating-point differences become a design requirement.

### Full-band AC linearization

**Disposition: no additional broad transient sweep required at this stage.**

The completed 361-point block-boundary AC matrix and 100 Hz/1 kHz/10 kHz full-connected AC/transient comparisons provide a usable small-signal replacement baseline at the recorded operating point. Keep the formal full-connected tube-model AC-linearization acceptance label OPEN; do not claim PASS. Reopen only if a discrepancy appears in the specific stage being replaced or if the operating point changes.

### Per-block input/output impedance

**Disposition: REQUIRED only immediately before each block replacement, not as a full upfront campaign.**

At the boundary of the block being replaced, obtain the minimum source/load impedance information not already determined by the connected reference and existing transfer matrix. Preserve the neighbouring original stages and their real loading. Do not measure every block's full impedance matrix now.

### Output power, THD, OT and speaker-load corners

**Disposition: REQUIRED before final power-stage/OT/cabinet acceptance; defer until the output chain is reached.**

A discrete power-stage decision depends on output power, clipping/THD, OT reflected load and the frequency-dependent speaker impedance. Existing 4-ohm results are diagnostic only; the current speaker proxy sensitivity is not a physical cabinet validation. First source-verify the selected 2×12 Jensen configuration and the proposed historical ported 4×10 Bassman-family cabinet. Then perform one decisive full-connected output/load sweep per selected configuration, including only the operating and frequency ranges needed for the replacement. Re-run NFB margin only if the accepted OT, speaker model, or feedback path changes.

### Tolerance and Monte Carlo work

**Disposition: defer broad Monte Carlo; use targeted sensitivity only.**

Use credible passive tolerances and active-device spread. Run a corner only where uncertainty can change bias, gain, headroom, clipping, loading, stability or the selected component. Do not build a large statistical campaign for parameters that do not affect a replacement decision.

## 4. Minimal replacement sequence and measurement gates

1. **Normal-channel removal/equivalent load:** retain complete-reference operating points and common-node loading. At this step only, measure the Normal branch's effective loading at its shared connection(s) if the existing connected data do not determine it. No full Normal-channel re-characterization.
2. **Reverb removal/equivalent interface:** reuse M-026 and the full-connected transfer matrix. Defer M-027; obtain a multiport measurement only if needed to specify the actual replacement interface at this step.
3. **Vibrato preamp blocks:** reuse existing transfer matrix and R0.8 operating points. For each block, measure only its missing boundary impedance and its clipping/recovery behaviour when the replacement must reproduce it.
4. **Tremolo/modulation:** reuse the completed LDR transient data. Add a new measurement only if a discrete modulator's control-to-envelope mapping cannot be designed from those data.
5. **Phase inverter and 6L6GC output stage:** use the existing small-signal reference; before nonlinear acceptance, resolve G1 conduction and the relevant G2 screen-current model, then capture one full-connected drive-to-output clipping/power/THD sweep.
6. **Output transformer, NFB and speaker systems:** source-verify winding and cabinet data; measure only missing reflected-load/transfer information and verify loop margins for the final accepted load configurations.

## 5. Explicit NOT REQUIRED list

- Repeating the FFT/RMS assessment, isolated tube derivative tests, completed 100 Hz/1 kHz/10 kHz checks, completed terminal impedance sweeps, completed 361-point block transfer matrix, completed tone/speaker-proxy corners, or completed Middlebrook analysis while their relevant circuits remain unchanged.
- Running M-027 now solely to reduce the unexplained B03 residual.
- Measuring every tube electrode again or measuring every internal node for documentation completeness.
- Requiring a unique manufacturer SPICE model for every passive component.
- Broad Monte Carlo before sensitivity identifies influential parameters.
- Repeating measurements simply because a report still says OPEN when a later status entry already records the execution result; preserve the historical status text and cite the later result.

## 6. Current blockers and truthful acceptance boundary

- Complete factory-reference topology and source/model limitations must remain explicit.
- Full-connected tube-model AC-linearization acceptance remains OPEN.
- Positive G1 conduction, grid clipping/blocking/recovery are not validated.
- 6L6GC G2 physical equation validation remains OPEN and is a blocker for nonlinear output-stage equivalence.
- Real OT/speaker configuration validation and output-stage large-signal power/THD remain OPEN.
- No discrete block replacement is accepted yet.

**Next work:** begin the first replacement gate only after checking the exact connected shared-node/Normal-channel interface in the canonical netlist. Do not start a new global measurement campaign.

---

## Addendum — 2026-12-03, after M-034 combined loading validation

The first two removal gates are now closed by measurements, not by assumption:

- **Normal channel:** M-028–M-030 establish and accept a DC + small-signal load equivalent. No further Normal-channel characterization is required at the current operating point.
- **Physical spring reverb:** M-031–M-033 establish and accept the no-wet V3/V4A load equivalent. M-034 validates both Normal and reverb equivalents together in the full-connected circuit. M-027 and repeat standalone reverb-port sweeps are **NOT REQUIRED** for the current no-wet target.
- **Combined integration:** M-034 passes at 1 µV maximum DC-node difference, 0.0002204 dB maximum magnitude difference and 0.0000132° maximum phase difference over the monitored connected boundaries.

### Remaining minimum measurements

1. **Tremolo controls:** the existing 8 s dynamic result is only one nominal Speed/Intensity point and uses a behavioural lamp/LDR model. A five-point set (Speed minimum/mid/maximum; Intensity minimum/maximum, with Normal input zero and wet reverb disabled) is the smallest useful range check before designing the discrete V5 oscillator/driver. The lamp/LDR transfer remains model-qualified, not factory-validated.
2. **First retained signal block — V2A:** reuse the completed 12-boundary AC matrix, terminal impedance evidence and R0.8 electrode ledger. At the actual V2A replacement gate, perform one input-amplitude sweep sufficient to identify gain compression, headroom and the onset of positive grid voltage. Do not repeat small-signal AC or DC electrode measurements. Stop treating the present Koren proxy as valid once positive G1 conduction begins; grid-current/clipping/recovery remain OPEN until a qualified model or physical reference measurement is available.
3. **Later stages:** defer their nonlinear sweeps until each stage is selected for replacement. G2 validation, power-stage clipping/power/THD, OT/speaker and NFB stability remain required only when the output chain is reached.

This addendum supersedes the earlier "next work" line in the original audit. It does not change the frozen canonical factory-reference circuits or promote the full-connected AC-linearization label to PASS.


### Addendum — M-035 tremolo control range

M-035 completed the minimum five-point control set. The nominal behavioural model gives 3.656–10.475 Hz across the 3 MΩ Speed control and confirms the Intensity electrical endpoints. No further nominal control-point measurements are needed to begin a semiconductor tremolo prototype. Lamp/neon current and CdS response remain model-only; they are not physical driver specifications. If the design keeps the original roach/LDR, physical hardware measurements are required; if it uses the intended semiconductor shunt, the model envelope is a starting target and can be calibrated on the prototype.

### Current replacement gate — V2A

M-036 is the first large-signal test for a retained signal stage. It reuses the already completed V2A DC/AC/paired-port evidence and measures only the missing loaded amplitude response at 1 kHz (10 mV to 1 V peak), with tremolo off, Normal input zero and wet reverb disabled. The test records V2A grid-to-cathode voltage, plate swing, gain compression and harmonics. The present 12AX7 Koren model has no qualified positive-G1 current law; results are valid only up to the onset of positive grid voltage. Do not repeat the completed small-signal or DC tests.
