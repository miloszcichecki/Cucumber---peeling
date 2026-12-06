# RESTORE POINT R3.20 — 512-sample precision tolerance candidate passed

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.19_2026-12-06.md
Workflow run: 47714103410 — SUCCESS
Workflow commit: c917dff79c189c2ff1ce9ed2eef978e50a6bf247

## Completed
- 512-sample Monte Carlo rerun using the actual candidate tolerance map with critical 0.1% resistors and C_B1_INV tightened to 1%.
- 92 passives, 14 frequencies per cabinet, 14,336 sample checkpoints.
- Run 47714103410 completed SUCCESS.

## Results versus R1.0 candidate
Twin:
- Full response envelope improves from −0.644/+0.716 dB to −0.640/+0.633 dB.
- 1 kHz gain range improves from −0.309/+0.411 dB to −0.155/+0.189 dB.

Bassman:
- Full response envelope is −0.885/+0.972 dB (prior R1.0: −0.910/+0.960 dB; no material global improvement).
- 1 kHz gain range improves from −0.434/+0.521 dB to −0.308/+0.337 dB.
- Worst sampled Bassman response remains around 4 kHz; this points to remaining upper-band capacitor sensitivity rather than summer/inverter gain ratios.

## Engineering decision
- Retain 0.1% THT resistor candidate for the critical summer/inverter networks, subject to part availability/cost and exact nominal-value matching.
- Retain C_B1_INV ±1% candidate, subject to THT film-cap availability and cost.
- Do not blanket-tighten other components. Investigate Bassman upper-band frequency-shaping cap tolerances and source fit uncertainty next.
- Keep nominal PEQ values unchanged.

## Detailed report
PASSIVE_TOLERANCE_512SAMPLE_R1.1.md

## Scope lock
Only Twin Reverb 2x12 Jensen C12N open/semi-open cabinet response and Tweed Bassman 5F6-A 4x10 Jensen P10R enclosure response. No microphone modelling; microphones remain a separate future card. No room/ambience/reverb or other cabinet families. Shared ±12 V / 0 V; THT passives preferred; no selector/buffer design until both cabinet modules are complete.

## Status
Tolerance candidate has passed its 512-sample workflow. Neither cabinet is complete or production-signed-off. TLE2074 model authentication, device-level validation, physical speaker/cabinet response validation, final schematic, full priced BOM, PCB and hardware testing remain open.
