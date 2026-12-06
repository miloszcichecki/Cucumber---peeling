# RESTORE POINT R3.18 — 0.1% critical resistor corners passed

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.17_2026-12-06.md
Workflow run: 47713674253 — SUCCESS
Workflow commit: 67a67e75ddef7c6141b397e93e0139de7015b4c4

## Completed
- Repeated exhaustive simultaneous group corners using 0.1% THT resistor tolerances in the selected summer/inverter/LF-divider networks.
- Nominal resistor/capacitor values unchanged.
- Capacitor tolerance map unchanged.
- Run 47713674253 completed SUCCESS.

## Results
- Twin 64 corners: worst response deviation falls from 0.6072 dB to 0.0604 dB at 100 Hz; 1 kHz from 0.4108 to 0.0410 dB.
- Bassman summer/inverter 16 corners: falls from 0.3474 to 0.0347 dB at 40 Hz; 1 kHz from 0.3006 to 0.0300 dB.
- Bassman combined LF capacitor + summer/inverter 512 corners: falls from 0.7633 to 0.4944 dB at 1 kHz.
- Bassman LF capacitor-only group remains 0.4647 dB because its tolerance map is unchanged.

## Decision
Provisionally adopt 0.1% THT metal-film resistors for the identified critical summer/inverter/LF-divider resistor networks, pending exact procurement validation. This is a material improvement without altering nominal PEQ values. Do not blanket-upgrade all resistors.

## Detailed report
SIMULTANEOUS_PASSIVE_GROUP_CORNERS_R0.2.md

## Next test
Test C_B1_INV at ±1% instead of ±5%, while retaining 0.1% critical resistor grades and all other current capacitor assignments. Determine whether this reduces the remaining Bassman combined corner envelope sufficiently before BOM freeze.

## Scope lock
Only Twin Reverb 2x12 Jensen C12N open/semi-open cabinet response and Tweed Bassman 5F6-A 4x10 Jensen P10R enclosure response. No microphone modelling; microphones remain a separate future card. No room/ambience/reverb or other cabinet families. Shared ±12V / 0V; THT passives preferred; no selector/buffer design until both cabinet modules complete.

## Status
Tolerance refinement continues. Neither cabinet is complete or production-signed-off. TLE2074 model authentication, device-level validation, physical speaker/cabinet response validation, final schematic, full priced BOM, PCB and hardware testing remain open.
