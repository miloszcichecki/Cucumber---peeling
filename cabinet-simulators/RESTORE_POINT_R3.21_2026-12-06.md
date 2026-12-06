# RESTORE POINT R3.21 — Bassman upper-band capacitor candidate passed 512-sample Monte Carlo

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.20_2026-12-06.md
Workflow run: 47714330523 — SUCCESS
Workflow commit: 548b6991fd9b3835b883e009d3284a43f251cfe1

## Completed
- Added five Bassman upper-band capacitors at ±1% in the candidate tolerance map:
  C_B1_OUT, C_B2_INV, C_B2_OUT, C_B3_OUT, C_B4_OUT.
- Retained 0.1% selected critical summer/inverter resistors.
- Retained previously selected Twin/Bassman LF capacitors and C_B1_INV at ±1%.
- 512 deterministic Monte Carlo samples; 92 passives; 14 frequency points per cabinet; 14,336 checkpoints.
- Candidate-grade OAT ranking for the expanded map passed.

## Results versus R1.1 precision candidate
Twin unchanged:
- Full response envelope −0.640 to +0.633 dB.
- 1 kHz gain −0.155 to +0.189 dB.

Bassman:
- Full response envelope improves from −0.885/+0.972 dB to −0.651/+0.636 dB.
- 1 kHz gain improves from −0.308/+0.337 dB to −0.279/+0.302 dB.
- Worst sampled point now −0.651 dB at 40 Hz; upper envelope +0.636 dB.

## Decision
Provisionally adopt the expanded Bassman ±1% capacitor subset for the next design candidate. Keep all nominal values and PEQ topology unchanged. Before BOM freeze, validate exact THT film capacitor part numbers, dielectric, voltage rating, lead pitch, cost and availability. Do not blanket-tighten remaining capacitors.

## Detailed report
BASSMAN_UPPER_BAND_TOLERANCE_REFINEMENT_R1.2.md

## Scope lock
Only Twin Reverb 2x12 Jensen C12N open/semi-open cabinet response and Tweed Bassman 5F6-A 4x10 Jensen P10R enclosure response. No microphone modelling; microphones remain a separate future card. No room/ambience/reverb or other cabinet families. Shared ±12 V / 0 V; THT passives preferred; no selector/buffer design until both cabinet modules are complete.

## Status
Tolerance candidate improved and validated statistically, but neither cabinet is complete or production-signed-off. TLE2074 model authentication, device-level validation, physical speaker/cabinet response validation, final schematic, full priced BOM, PCB and hardware testing remain open.
