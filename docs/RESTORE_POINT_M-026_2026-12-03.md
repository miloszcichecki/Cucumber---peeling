# Restore point — complete Fender Twin Reverb AB763 / M-026
Date: 2026-12-03
Branch: `main`
Repository: `miloszcichecki/Cucumber---peeling`
Pre-archive HEAD: `8368fd3d39b9ebbea88c7a3e28c9bf506b6be260`
Project pause requested by user after review of M-025; repository already contains the subsequent M-026 result. This restore point deliberately preserves the actual repository HEAD rather than moving the branch backwards.

## 1. Purpose and pause state
This is a preservation checkpoint, not permission to start M-027 or any further diagnostic work. Keep all existing canonical circuits, source decks, models, generators, workflows, reports, raw artifacts and prior checkpoints unchanged. Resume from this checkpoint without repeating completed tests.

## 2. Actual technical state at pause
- Latest main HEAD before this archive: `8368fd3d39b9ebbea88c7a3e28c9bf506b6be260`, commit: `Record M-026 DC-preserved load result and rule out OP mismatch`.
- M-025 downstream ZL cross-check workflow: run [47071491717](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47071491717) succeeded; artifact [15702250610](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47071491717/artifacts/15702250610). Direct-H and ZL fixtures have identical DC operating points at all eight monitored nodes (A/B/C/D, KA, V3P, V4AP, V4BP; maximum difference 0 V). Loaded-transfer residual remains 0.941193% max / 0.646492% RMS / 0.538672° maximum phase. DC operating-point mismatch is ruled out as the cause. The downstream network still does not behave as an independent one-port at the B03 boundary.
- M-026 preserves V2B and the original DC loading while opening only C_VIB_DRY, injecting current at VIB_DRY, and referring the downstream impedance back to PV2 through the known 20 nF coupling capacitor. Its recorded CI result rules out DC operating-point mismatch: all eight monitored nodes match exactly (max difference 0 V), but loaded-transfer residual remains 0.941193% max / 0.646492% RMS / 0.538672° max phase.
- M-027 was proposed to AC-clamp INT_TOP (reverb mix output into the main signal path) in all four fixtures to test the remaining second signal-path connection. **M-027 is NOT started by this checkpoint.**
- M-026 report file still has its original execution-status text marked OPEN/pending review; the later result is recorded in `docs/STATUS.md`. Preserve this distinction and do not silently rewrite history or claim the whole reference is validated.

## 3. Binding system-level reference and intended replacement sequence
The comparison baseline remains the **complete original Fender Twin Reverb AB763**, not a reduced Vibrato-only preamp. Preserve the full factory topology and its shared electrical interactions while constructing/validating the reference.

The eventual discrete implementation is to be developed by replacing/removing blocks one at a time, always against the frozen complete reference:
1. First quantify the Normal channel's effect on shared nodes and common circuitry, then replace its absent channel contribution with an explicit artificial/equivalent load. Do not simply delete it.
2. Then quantify the spring-reverb system's electrical loading and shared-node effects, then replace the absent tank/reverb circuitry with an explicit equivalent load/interface. Do not simply delete it.
3. Proceed through the Vibrato channel signal path and its tremolo/modulation system.
4. Continue through phase inverter, complete push-pull power stage, output transformer, global negative feedback and power-supply interactions.
5. Finish with frequency-dependent cabinet/speaker loads and validate both selected cabinet configurations.

Main design focus is the Vibrato channel, its modulation, the power stage and output transformer. The Normal channel and physical spring reverb are not intended as complete discrete functional subsystems in the eventual target, but their influence on the remaining amplifier must be represented.

Speaker configurations to preserve as target comparison cases:
- Original-style 2 × 12-inch Jensen cabinet.
- Historic Fender ported 4 × 10-inch cabinet associated with the Bassman family; exact cabinet/model and speaker population must be source-verified before assigning parameters. Do not guess.

## 4. Measurement-minimization rule — mandatory from this point forward
Do not pursue measurements merely because they are available or interesting. A measurement is required only if it changes one of:
- the connected topology or an interface/load definition;
- a DC operating point or shared supply/return loading that affects another retained block;
- input/output impedance or loaded signal transfer at a block boundary;
- gain, frequency response, phase, headroom, clipping/compression, distortion or dynamic response that the discrete replacement must reproduce;
- feedback-loop stability or interaction with the output transformer and frequency-dependent speaker load;
- a source-backed component/model parameter whose uncertainty materially changes one of the above.

For each proposed measurement, first state: (a) which design decision depends on it, (b) what cannot be inferred from already validated data, and (c) the minimum test that resolves that uncertainty. If it does not change a design decision, mark it NOT REQUIRED and move on.

Examples:
- The heater voltage itself is not a parameter that must be recreated inside a discrete signal-amplifier stage. Heater-supply loading, hum coupling, transformer loading or shared supply effects remain relevant only where they materially affect the retained system or its reference behaviour.
- Do not measure every tube pin voltage simply for completeness. Retain the operating-point values needed to establish the stage's small-signal behaviour, headroom, nonlinear behaviour, and loading of shared nodes.
- Do not demand unique manufacturer SPICE models for every passive component. Use credible nominal and tolerance ranges; spend detailed modelling effort where sensitivity shows it matters.
- Prefer one decisive boundary/interface test over many redundant internal measurements. Reuse completed validated results; do not rerun them absent a specific reason.

## 5. Next resume action
Resume by reviewing the existing M-026 evidence and status only, then decide whether the already planned M-027 INT_TOP clamp is genuinely necessary to establish the reverb replacement load/interface. Do not start it automatically. First apply the measurement-minimization rule above and explain the design decision it would unlock. Preserve the complete original reference and all previous artifacts.

## 6. Status vocabulary
Use PASS / FAIL / BLOCKED / NOT RUN for individual tests. A successful CI run is not by itself proof that the complete amplifier is validated. Keep unresolved residuals and model limitations explicit.
