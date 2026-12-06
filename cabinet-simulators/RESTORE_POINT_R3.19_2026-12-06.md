# RESTORE POINT R3.19 — Bassman C_B1_INV ±1% corner test passed

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.18_2026-12-06.md
Workflow run: 47713840678 — SUCCESS
Workflow commit: 25de8c1e0b037c1a399546a3d10cc316af15e3c7

## Completed
- R0.3 simultaneous group-corner analysis passed with critical summer/inverter resistors at ±0.1%.
- Bassman C_B1_INV tolerance tightened from ±5% to ±1% for the candidate comparison.
- Nominal component values and PEQ topology unchanged.
- 32 LF capacitor corners and 512 combined corners executed.

## Results
- Bassman LF capacitor group: 0.4147 dB worst at 200 Hz; 0.3725 dB at 1 kHz.
- Bassman combined LF capacitor + precision resistor group: 0.4493 dB worst at 200 Hz; 0.4024 dB at 1 kHz.
- Compared with R0.2: 0.4647 dB LF-only and 0.4944 dB combined at 1 kHz.
- Twin precision resistor group unchanged: 0.0604 dB worst at 100 Hz; 0.0410 dB at 1 kHz.
- Bassman precision summer/inverter group unchanged: 0.0347 dB worst at 40 Hz; 0.0300 dB at 1 kHz.

## Decision
C_B1_INV at ±1% is a technically improved candidate, but it is not yet a procurement lock. Confirm THT film-capacitor availability, dielectric, voltage rating and cost before freezing. Keep nominal values unchanged.

## Detailed report
BASSMAN_LF_TOLERANCE_REFINEMENT_R0.3.md

## Scope lock
Only Twin Reverb 2x12 Jensen C12N open/semi-open cabinet response and Tweed Bassman 5F6-A 4x10 Jensen P10R enclosure response. No microphone modelling; microphones remain a separate future card. No room/ambience/reverb or other cabinet families. Shared ±12 V / 0 V; THT passives preferred; no selector/buffer design until both cabinet modules are complete.

## Status
Tolerance refinement continues. Neither cabinet is complete or production-signed-off. TLE2074 model authentication, device-level validation, physical speaker/cabinet response validation, final schematic, full priced BOM, PCB and hardware testing remain open.
