# RESTORE POINT R3.30 — Twin 2x12 LF recomputation

Date: 2026-12-07
Branch: cab-fender-twin-bassman
Previous restore point: RESTORE_POINT_R3.29_2026-12-07.md
Previous restore commit: 26a83639795936688704c6161916dc3ec3b7cec8
Engineering report commit: 8845693406c8c9fccb72117ca87ccc693044b455

## Completed
- Added TWIN_2X12_LOW_FREQUENCY_RECOMPUTATION_R0.1.md.
- Independently recomputed the existing Twin HP1 + buffered Sallen-Key HP2 + loaded divider from the existing component values.
- Calculated nominal response at 40 Hz–1 kHz and verified nominal corners HP1 109.23 Hz and HP2 114.11 Hz, Q≈1.0204.
- No component values changed because the repository contains conflicting acoustic/CI target vectors; arbitrary retuning would conceal rather than resolve the discrepancy.
- Preserved all previous driver-array, upper-band synthesis, tolerance, TLE2074 cross-check and output-load work.

## Scope and priority
- Prioritize completing the Twin 2×12 path as the first deliverable.
- Do not restart completed Twin calculations. Close the LF target normalization discrepancy, integrate existing upper-band topology, validate with a real op amp on ±12 V, then finish priced Poland-available BOM, schematic and PCB.
- Bassman work is separate: retain its completed upper-band candidate work, but rebuild only its LF enclosure model from the two-part-open rear geometry. The withdrawn 75.4 L vented model is not a physical 5F6-A target.
- No microphones, room/ambience/reverb, other cabinet families, selector or buffer.
- No final hardware release until all required validation gates pass.
