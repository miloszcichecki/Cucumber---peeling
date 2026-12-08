# RESTORE POINT R3.25 — full cabinet output-load sweep completed

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.24_2026-12-06.md
Workflow run: 47715696084 — SUCCESS
Workflow commit: 8c18357d127c54237e5186254e730cacb594db81

## Completed
- Simulated both complete cabinet networks with final output loads 100 kΩ, 10 kΩ, 2 kΩ and 1 kΩ using the archival TLE2074 PARTS 4.03 model.
- 14 AC frequency points per cabinet at each load.
- Workflow run completed SUCCESS.

## Results
- 10 kΩ vs 100 kΩ: 0.0000 dB max response change for both cabinets.
- 2 kΩ vs 100 kΩ: 0.0002 dB max response change for both cabinets.
- 1 kΩ vs 100 kΩ: Twin 0.0004 dB; Bassman 0.0005 dB max change.
- All simulations returned finite positive outputs.

## Interpretation
- The archival model predicts negligible closed-loop load sensitivity even down to 1 kΩ.
- Do not use this as a physical TLE2074 output-current guarantee; the archival model is only a small-signal AC cross-check.
- Intended high-impedance line-level connections (10 kΩ+) are effectively unloaded in this model.

## Detailed report
TLE2074_OUTPUT_LOAD_SWEEP_R0.1.md

## Scope lock
Only Twin Reverb 2x12 Jensen C12N open/semi-open cabinet response and Tweed Bassman 5F6-A 4x10 Jensen P10R enclosure response. No microphone modelling; microphones remain a separate future card. No room/ambience/reverb or other cabinet families. Shared ±12 V / 0 V; THT passives preferred; no selector/buffer design until both cabinet modules are complete.

## Status
Tolerance candidate, small-signal AC network and archival model output-load checks are progressing. Neither cabinet is complete or production-signed-off. Official TLE2074 SLOJ114 verification, real device nonlinear/noise/slew/stability/crosstalk validation, physical speaker/cabinet response validation, final schematic, full priced BOM, PCB and hardware testing remain open.
