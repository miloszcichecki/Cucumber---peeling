# RESTORE POINT R3.23 — archival TLE2074 model passed full-network AC cross-check

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.22_2026-12-06.md
Workflow run: 47715157716 — SUCCESS
Workflow commit: 4499f7c7372f0746b95c9068dee343e71775c095

## Completed
- Added archival TLE2074 PARTS Release 4.03 single-channel macro-model from a public KiCad/EWB library copy.
- Independent ±12 V follower smoke test passed.
- Replaced all 20 generic op-amp blocks in the complete Twin/Bassman networks with the archival model through a pin-compatible wrapper.
- Compared 28 AC response points against the ideal VCVS reference.
- All points finite and positive; maximum absolute deviation 0.0220 dB.
- Run 47715157716 completed SUCCESS.

## Key measurements
Single-channel follower:
- Gain 1 kHz: 0.9999855
- Gain 10 kHz: 0.9999855
- Gain 100 kHz: 0.9999837
- Transient output for 1 Vpk input: +0.999982 / −0.9999829 V

Full network:
- Twin worst: −0.0089 dB at 8 kHz.
- Bassman worst: −0.0220 dB at 4 kHz.
- Combined max absolute deviation: 0.0220 dB across 28 points.

## Critical qualification
The archival model's header identifies PARTS Release 4.03 (1994), revision N/A, ±15 V. Its FB coefficient is 5.607E6, independently corroborating the E6 coefficient in the empirical compatibility transcription. However, the file has not been checksum-verified against TI's official SLOJ114.ZIP, and it is not a die-level quad model. It does not represent package crosstalk, shared thermal/rail coupling or modern production spread. The official SLOJ114 item remains OPEN.

## Detailed report
TLE2074_ARCHIVAL_PARTS403_CROSSCHECK_R0.1.md

## Next test
Run transient amplitude and output-load sweeps on the archival model. Do not treat this AC cross-check as final op-amp or hardware sign-off.

## Scope lock
Only Twin Reverb 2x12 Jensen C12N open/semi-open cabinet response and Tweed Bassman 5F6-A 4x10 Jensen P10R enclosure response. No microphone modelling; microphones remain a separate future card. No room/ambience/reverb or other cabinet families. Shared ±12 V / 0 V; THT passives preferred; no selector/buffer design until both cabinet modules are complete.

## Status
Tolerance and archival-model AC validation have progressed. Neither cabinet is complete or production-signed-off. Official TLE2074 model verification, device-level transient/stability/noise validation, physical speaker/cabinet response validation, final schematic, full priced BOM, PCB and hardware testing remain open.
