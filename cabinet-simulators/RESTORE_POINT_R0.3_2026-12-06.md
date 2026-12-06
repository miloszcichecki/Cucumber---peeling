# CAB FENDER — restore point R0.3

**Date:** 2026-12-06  
**Branch:** `cab-fender-twin-bassman`  
**Latest confirmed commit:** `272891a3e8364020e88cb8d19569ff27a5a6f0c1` (full-band target reconciliation and upper-band analytical fit).  
**Prior restore point:** `RESTORE_POINT_R0.2_2026-12-06.md`.

## Locked scope and decisions
- Current deliverables remain exactly two complete independent cabinet simulators: Fender Twin Reverb 2×12 and Tweed Bassman 5F6-A 4×10.
- One shared central PSU and common +12 V / 0 V / −12 V card-distribution rails for the whole modular device, including future speaker-emulator, microphone-simulation and Master cards. No separate PSU per card.
- No microphone/room/axis/placement model in these two cabinet cards.
- Preserve the existing R0.4 low-frequency deck and earlier commits; do not overwrite or restart validated driver-array and LF work.
- Do not call either cabinet complete until full-band circuit, real-device tests, tolerances, output interface and build package are closed.

## Work completed since R0.2
- Created `FULL_BAND_TARGET_RECONCILIATION_R0.1.md`.
- Identified a material inconsistency between acoustic-model LF targets and R0.4 CI LF target vectors. Offsets are approximately +0.5 dB for Twin and +1.3 dB for Bassman over much of the LF region. The previous R0.4 PASS applies only to its CI vectors; agreement with the acoustic-model target table is not established.
- Fitted upper-band analytical transfer functions to the seven source-basis checkpoints from 1.5–10 kHz using four second-order peaking sections plus a second-order low-pass:
  - Twin RMS checkpoint error 0.117 dB.
  - Bassman RMS checkpoint error 0.181 dB.
- These are analytical target fits only. No active topology, passive component values, op-amp circuit, or hardware validation has yet been released.

## Exact continuation point
1. Read `FULL_BAND_TARGET_RECONCILIATION_R0.1.md`, `ACOUSTIC_MODEL_BASIS_R0.1.md`, `LOW_FREQUENCY_FILTER_DESIGN_R0.1.md` and `CAB_FENDER_LOW_FREQUENCY_FILTERS_R0.4.cir`.
2. Reconcile LF normalization by regenerating the acoustic target and circuit target vectors from one shared mathematical definition.
3. Select a realizable active peaking-filter topology. Evaluate whether parallel band-pass branches plus summing are practical in the available board area and op-amp/channel budget; compare against an active biquad implementation.
4. Implement THT component values in ngspice. Run dense 20 Hz–20 kHz sweeps for each complete channel and compare against a single normalized target curve.
5. Validate real op-amp macromodels on shared ±12 V rails, then level, load, transient, noise, distortion, stability and component-tolerance corners.
6. Only then complete schematic, BOM, connector/power pinout, PCB and manufacturing package.

## Restoration guardrails
- Never state that the cabinets are complete at the current stage.
- Never describe the existing LF ideal-op-amp PASS as full hardware or full-band validation.
- Never silently alter the acoustic targets or remove the Bassman upper-bass ported-box resonance.
- Never use separate per-card supplies.
- Confirm actual branch HEAD before the next write; preserve all existing files and restore points.
