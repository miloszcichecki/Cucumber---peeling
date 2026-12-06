# RESTORE POINT R3.24 — archival TLE2074 amplitude/load diagnostic completed

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.23_2026-12-06.md
Workflow run: 47715411171 — SUCCESS
Workflow commit: c7e4adbdcff951899367850f11a0ca418c99b264

## Completed
- Added and ran transient amplitude sweep at ±12 V for archival PARTS 4.03 TLE2074 model.
- Input amplitudes 0.1, 0.5, 1, 2, 4, 6, 8, 10 and 10.5 Vpk.
- Added 1 Vpk output load sweep at 100k, 10k, 2k and 1k.
- Workflow run completed SUCCESS.

## Results
- All amplitude points show gain ≈0.99998 in the model.
- 1 Vpk load sweep shows gain ≈0.99998 from 100k to 1k.
- The model remains linear up to 10.5 Vpk at ±12 V, indicating that its large-signal output swing/clipping behaviour is not sufficiently constrained for production headroom sign-off.
- Do NOT use these large-signal results as evidence of actual TLE2074 clipping/headroom/current capability.
- The archival model remains useful only as an independent small-signal AC topology cross-check (prior max deviation 0.0220 dB across 28 points).

## Detailed report
TLE2074_ARCHIVAL_PARTS403_AMPLITUDE_LOAD_R0.1.md

## Decision
Keep official TI SLOJ114 verification open. Device-level large-signal/headroom/noise/slew/stability and package crosstalk require authoritative model/datasheet or hardware validation. No sign-off based on the archival model.

## Scope lock
Only Twin Reverb 2x12 Jensen C12N open/semi-open cabinet response and Tweed Bassman 5F6-A 4x10 Jensen P10R enclosure response. No microphone modelling; microphones remain a separate future card. No room/ambience/reverb or other cabinet families. Shared ±12 V / 0 V; THT passives preferred; no selector/buffer design until both cabinet modules are complete.

## Status
Tolerance and small-signal AC cross-checks are advanced. Neither cabinet is complete or production-signed-off. Official TLE2074 model verification, device-level validation, physical speaker/cabinet response validation, final schematic, full priced BOM, PCB and hardware testing remain open.
