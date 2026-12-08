# RESTORE POINT R3.13 — full 1 kHz passive gain-sensitivity ranking added; CI validation pending

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous validated checkpoint: RESTORE_POINT_R3.12_2026-12-06.md
Previous validated run: 47712675170 — SUCCESS
Current workflow commit under validation: 575d8fb66d5a249cb4c6b343e373a9ae9e2d9de4
Current workflow run: 47712809103
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712809103

## New work added
- `run_passive_gain_sensitivity_r11.py`: extends the existing one-at-a-time 92-component perturbation analysis to print all top contributors by absolute 1 kHz gain deviation, not only the components with the largest deviation anywhere in the band.
- CI workflow includes a dedicated step and uploads its log as an artifact.
- New script was generated from the existing validated OAT runner; the existing R0.1 runner remains unchanged.

## Why this step exists
The 512-sample screen with current candidate tolerances showed:
- Twin 1 kHz gain deviation: −0.309 to +0.411 dB.
- Bassman 1 kHz gain deviation: −0.434 to +0.521 dB.

The existing sensitivity report sorted components by maximum response deviation over all frequencies, which does not isolate the 1 kHz gain-matching contributors. The new report ranks every component specifically by |delta at 1 kHz|.

## Preserved latest validated results
- 512 samples, seed 20261206, 92 passive elements, 14 points per cabinet, 14,336 comparisons.
- Twin envelope −0.644 to +0.716 dB.
- Bassman envelope −0.910 to +0.960 dB.
- All resistors ±1%; general capacitors ±5%; selected cabinet-specific capacitor groups ±1%.
- Generic finite-GBW amplifier approximation only.

## Current status / caveat
- The new 1 kHz sensitivity ranking has been committed but its dedicated CI run is still in progress at the time this checkpoint was written.
- Do not use the new ranking or claim it passed until run 47712809103 completes successfully and its log is inspected.
- Next: inspect 1 kHz ranking, run simultaneous gain-setting corners, then validate actual TLE2074 behavior and physical implementation.
- No final BOM/PCB/hardware freeze; both cabinet modules remain unfinished.

## Scope preserved
- Only Twin Reverb 2x12 C12N open/semi-open and Tweed Bassman 5F6-A 4x10 P10R enclosure response.
- Two independent modules on one physical card, shared ±12 V / 0 V.
- THT passives preferred.
- No selector/buffer design, mic modelling or additional cabinet families.
