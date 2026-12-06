# CAB FENDER — restore point R0.5 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Checkpoint basis:** LF equation reconciliation and CI target-generation update.

## Binding scope

Two independent cabinet simulator channels only:
- Fender Twin Reverb 2×12 (C12N, open-back LF envelope).
- Tweed Bassman 5F6-A 4×10 (P10R, provisional ported enclosure).

One shared central PSU/backplane, provisionally ±12 V / 0 V. No separate per-card supplies. No mic/room/axis model, no other cabinet families.

## New engineering work closed in this checkpoint

### 1. Both LF target equations now independently reconstructed

- Twin: first-order 109.18 Hz dipole HP × second-order 113 Hz, Q=1.02 C12N HP.
- Bassman: Small fourth-order vented-box HP, with Fs=97 Hz, Qts=1.62, Ql=7, Fb=80 Hz, Vb=75.4 L net provisional, alpha=1.45358, h=0.824742, f0=88.0909 Hz.
- Canonical Bassman coefficients: a1=0.809449617, a2=3.887892533, a3=0.717893517.
- Factored pole pairs: 47.0675 Hz/Q3.5313 and 164.8695 Hz/Q2.8437.
- The previous acoustic target table was inconsistent for both channels. The R0.4 target vectors match the correctly evaluated equations. No LF component retuning is required to chase the superseded table.

Authoritative analysis:
`cabinet-simulators/LF_TARGET_RECONCILIATION_R0.3.md`

Reproducible target generator:
`cabinet-simulators/generate_lf_reference_targets.py`

Twin-only generator retained:
`cabinet-simulators/generate_twin_lf_target.py`

### 2. CI now uses generated equations

Updated `.github/workflows/cab-fender-ngspice.yml`:
- triggers on Python target-generator changes;
- derives both target arrays by importing `generate_lf_reference_targets.py`, rather than duplicating hard-coded dB values;
- checks the low-frequency ngspice output against those generated equations;
- checks the 331-point low-frequency sweep count.

**Verified run:** GitHub Actions run [47703390764](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47703390764), commit `6a7897a197a80497bd5891f872435869bf3024f8`, conclusion **SUCCESS**. ngspice 45.2 ran both driver-array and LF filter decks. The six driver-array impedance checkpoints agreed with analytic values to ≤0.0002% relative error. Both LF filter blocks passed against targets generated at runtime from `generate_lf_reference_targets.py`; Twin max selected-point error was 0.184 dB, Bassman max 0.042 dB; 1 kHz channel gain difference was 0.149 dB. This is still a selected-point, ideal-op-amp sub-block validation, not full-band or hardware validation.

## Preserved baseline

- `CAB_FENDER_LOW_FREQUENCY_FILTERS_R0.4.cir` remains unchanged.
- Prior R0.4 selected-point ideal-op-amp AC comparisons remain limited block-level validation only.
- Existing upper-band PEQ fit remains analytical only, not a realizable circuit.
- Existing shared PSU architecture decision remains binding.

## Exact remaining gates

1. Confirm the new GitHub Actions run and inspect ngspice logs; resolve any parser or numeric failures.
2. Synthesize practical upper-mid/presence/high-cut analogue networks for both channels using the reconciled full-band targets.
3. Build complete 20 Hz–20 kHz circuit decks; optimize component values and output matching.
4. Replace ideal op-amp VCVS models with real manufacturer macromodels suitable for ±12 V; check common-mode, swing, GBW, stability and capacitive-load behavior.
5. Run transient, level, noise, distortion, load, 1% resistor and realistic capacitor tolerance/corner tests.
6. Confirm enclosure net volume, Bassman slot geometry, end correction, port velocity and excursion. 75.4 L / 80 Hz remains provisional.
7. Only after both complete paths pass, release schematic, THT BOM, connectors/backplane, 60 × 90 mm PCB and manufacturing outputs.

**Status:** both LF mathematical targets are reconciled and reproducible. The two complete cabinet simulators are still NOT FINISHED and no fabrication package is released.
