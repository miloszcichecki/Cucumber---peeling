# CAB FENDER — restore point R0.6 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Parent HEAD:** `6ce78780c00e0f8dc7396fb43e2acdf4ac7e7f99`  
**Previous checkpoint:** `RESTORE_POINT_R0.5_2026-12-06.md`

## Scope — binding

Exactly two independent cabinet-simulator signal paths:
1. Fender Twin Reverb 2×12, C12N drivers, open-back low-frequency dipole envelope.
2. Tweed Bassman 5F6-A 4×10, P10R drivers, provisional ported enclosure.

Both share one central system PSU/backplane, provisionally +12 V / 0 V / −12 V. No separate per-card supply. Microphone/room/axis/position modelling and all other cabinet families remain excluded.

## Work preserved and confirmed

- Both LF target curves are reproducible from mathematical equations and normalized to each channel's own 1 kHz magnitude.
- Twin target: 109.18 Hz first-order dipole HP multiplied by 113 Hz, Q=1.02 C12N second-order HP.
- Bassman target: Small fourth-order vented-box HP, Fs=97 Hz, Qts=1.62, QL=7, Fb=80 Hz, provisional Vb=75.4 L, four drivers with Vas=27.4 L each.
- The previous acoustic LF table is superseded; do not retune the R0.4 filters to match it.
- Existing R0.4 component networks remain unchanged and have limited ideal-op-amp LF validation only.
- Upper-band PEQ values in `FULL_BAND_TARGET_RECONCILIATION_R0.1.md` remain analytical fits, not a component circuit.
- Verified Actions run for commit `6a7897a197a80497bd5891f872435869bf3024f8`: run 47703390764 SUCCESS. It validates driver-array impedance checkpoints and selected-point LF filter checks against generated targets. It does not validate real op-amps or full-band paths.

## Coefficient notation correction

A naming ambiguity in the Bassman target generator and R0.5 restore text has now been corrected in `generate_lf_reference_targets.py`. The published denominator convention is:

`G(x) = x^4 / (x^4 + a3·x^3 + a2·x^2 + a1·x + 1)`

For h=Fb/Fs and alpha=4·Vas/Vb:

- a1 = 1/(QL·sqrt(h)) + sqrt(h)/QTS = **0.717893517**
- a2 = (alpha+1)/h + h + 1/(QL·QTS) = **3.887892533**
- a3 = 1/(QTS·sqrt(h)) + sqrt(h)/QL = **0.809449617**
- f0 = Fs·sqrt(h) = **88.090862 Hz**

The generator now uses these names in the same order as the published denominator. The response is unchanged: the earlier generator had the a1/a3 variable names swapped but also placed them in swapped denominator positions, so its calculated transfer was mathematically equivalent. This commit is a clarity/correctness-of-documentation fix, not a change to the Bassman response target or filter values.

## Current circuit evidence

The R0.4 LF deck remains the preserved circuit baseline:
`cabinet-simulators/CAB_FENDER_LOW_FREQUENCY_FILTERS_R0.4.cir`

The dense numerical checker:
`cabinet-simulators/validate_lf_dense.py`

It evaluates 2,001 logarithmically spaced points from 20 Hz to 1 kHz using ideal op-amp transfer equations. Its stated acceptance limits are 0.20 dB Twin and 0.10 dB Bassman. This is a mathematical/component-network check, not an ngspice macro-model, hardware or full-band test. The Actions run 47703390764 predates the coefficient-name cleanup; the workflow file currently includes the dense checker, but a post-cleanup Actions result still needs to be observed and logged.

## Next actual engineering task

Implement the upper-mid/presence/high-frequency networks as real analogue circuits:
- derive an implementable topology and op-amp channel count for both channels;
- use parallel band-pass branches plus a dry/reference path or a validated biquad, accounting for branch loading and summing;
- calculate THT E-series component values;
- integrate with the R0.4 LF networks and run dense 20 Hz–20 kHz circuit comparison against the same normalized target generators;
- only then introduce real op-amp macromodels on shared ±12 V rails and run headroom, common-mode, GBW/stability, capacitive-load, transient, noise, distortion and tolerance checks.

After both complete paths pass, produce the full schematic, THT BOM, connectors/backplane, 60 × 90 mm PCB and manufacturing files. Bassman enclosure volume, slot/end correction, port velocity and excursion must also be resolved before freezing its LF reference.

**Truthful status:** neither cabinet simulator is complete or fabrication-ready. No final schematic, BOM, PCB or manufacturing release exists at this checkpoint.
