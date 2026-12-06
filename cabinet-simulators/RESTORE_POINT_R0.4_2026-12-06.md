# CAB FENDER — restore point R0.4 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**HEAD at checkpoint creation:** `f525c2de6af6abdf6e2b2bf1f5c7ea3e01909ba1`  
**Previous restore point:** `b6ad940c3937bb07be5edce84ee0051ebb4c08fc`

## Scope — unchanged and binding

Only two independent analogue cabinet-simulator paths are in scope:
1. Fender Twin Reverb 2×12, C12N drivers, open-back LF dipole envelope.
2. Tweed Bassman 5F6-A 4×10, P10R drivers, provisional ported enclosure.

Both paths share one central system PSU/backplane, provisionally ±12 V / 0 V. No separate PSU per card/channel. No microphone, microphone position/axis, room, spatial simulation, Marshall, SWR, or other cabinet work.

## Work completed since R0.3

1. Re-evaluated the Twin low-frequency target from the exact mathematical model stated in `ACOUSTIC_MODEL_BASIS_R0.1.md`.
2. Identified that the old acoustic table is not the output of the two stated transfer functions. Its discrepancy is frequency-dependent and reaches about 0.52 dB in the low band.
3. Established the corrected Twin LF target: first-order HP at 109.18 Hz multiplied by second-order HP at 113 Hz, Q=1.02, normalized to 1 kHz.
4. Confirmed the existing R0.4 Twin circuit's reported selected-point errors (max 0.184 dB) correspond to the corrected equation target, due to the small E-series component shifts (109.23 Hz and approximately 114.11 Hz). This remains a limited ideal-op-amp AC pass only.
5. Added a reproducible standard-library Python target generator:
   `cabinet-simulators/generate_twin_lf_target.py`
6. Added the analysis:
   `cabinet-simulators/LF_TARGET_RECONCILIATION_R0.2.md`

## Exact current engineering state

| Block | Twin | Bassman |
|---|---|---|
| Driver array electrical model | Prior SPICE PASS | Prior SPICE PASS |
| LF reference target | Corrected and reproducible | Still OPEN; Small-model numerator/scaling/normalization require independent reproduction |
| LF filter component network | R0.4, ideal-op-amp selected-point PASS against corrected Twin equation | R0.4 prototype exists, but target discrepancy means no accepted PASS |
| Mid/presence/high shaping | Analytical target fit only; circuit not implemented | Analytical target fit only; circuit not implemented |
| Real op-amp ±12 V model | Not run | Not run |
| Noise/transient/stability/tolerance corners | Not run | Not run |
| Full 20 Hz–20 kHz circuit sweep | Not run | Not run |
| Final schematic/BOM/PCB | Not released | Not released |

## Files to preserve

- `CAB_FENDER_LOW_FREQUENCY_FILTERS_R0.4.cir` — baseline; do not overwrite.
- `LOW_FREQUENCY_FILTER_DESIGN_R0.1.md` — historical R0.4 report; read together with the reconciliation.
- `FULL_BAND_TARGET_RECONCILIATION_R0.1.md` — upper-band analytical fits only, not a circuit.
- `LF_TARGET_RECONCILIATION_R0.2.md` — authoritative correction for Twin LF and open Bassman issue.
- `generate_twin_lf_target.py` — reproducible Twin equation target.

## Next actual engineering actions

1. Reconstruct the Small vented-box transfer from the cited Small equations with explicit numerator, dimensional frequency variable, coefficient set and 1 kHz normalization. Cross-check against a second independent implementation before changing Bassman filters.
2. Generate machine-readable dense reference curves for both channels.
3. Implement the upper-band shaping as realizable analogue stages; calculate actual THT E-series values and op-amp channel count.
4. Combine LF and upper-band stages, then run complete 20 Hz–20 kHz AC validation and load/level checks.
5. Use a real op-amp macromodel on shared ±12 V rails; validate headroom, common mode, GBW, stability, transient response, noise and component corners.
6. Only after both full paths pass, create the complete schematic, THT BOM, connectors/backplane, and 60 × 90 mm PCB/manufacturing outputs.

**Do not call either cabinet simulator finished.** The current repository contains validated sub-blocks and analytical targets, not two complete build-ready cabinet simulators.
