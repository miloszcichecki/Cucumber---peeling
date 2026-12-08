# RESTORE POINT R3.12 — 512-sample Monte Carlo completed; gain matching and simultaneous corners remain open

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.11_2026-12-06.md
Validated workflow run: 47712675170 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712675170
Detailed report: PASSIVE_TOLERANCE_512SAMPLE_R1.0.md

## New files
- `run_passive_tolerance_mc_r10.py`: 512-sample tolerance runner.
- `PASSIVE_TOLERANCE_512SAMPLE_R1.0.md`: method and results.
- CI workflow executes the larger sample.

## Experiment
- 512 deterministic samples, seed 20261206.
- 92 passive R/C elements; 14 frequency checkpoints per cabinet; 14,336 comparisons.
- All resistors ±1%; general capacitors ±5%.
- Bassman eight candidate capacitors at ±1%.
- Twin four candidate capacitors at ±1%.
- Nominal values unchanged; generic finite-GBW amplifier model only.

## Results
Twin:
- Envelope −0.644 to +0.716 dB; worst at 3 kHz.
- 1 kHz gain deviation −0.309 to +0.411 dB.

Bassman:
- Envelope −0.910 to +0.960 dB; worst at 4 kHz.
- 1 kHz gain deviation −0.434 to +0.521 dB.

## Engineering decision
- 512 samples expose wider tails than 128 samples; 128-sample values are not final guarantees.
- Candidate tolerance sets are useful but not yet production signed off.
- Remaining gain spread around 1 kHz requires ranking all component sensitivities at 1 kHz, including resistor ratios and summer weights.
- Next: complete gain-sensitivity ranking and simultaneous corner tests; assess matched resistor networks/tighter tolerance only where evidence justifies cost.
- No exhaustive corner proof, no TLE2074-specific nonlinear/noise/stability validation, no hardware signoff.

## Scope preserved
- Only Twin Reverb 2x12 C12N and Tweed Bassman 5F6-A 4x10 P10R, two independent modules on one card.
- Shared ±12 V / 0 V; THT passives preferred.
- No selector/buffer design, mic modelling or extra cabinet families.
- No final BOM/PCB/hardware freeze.

Status: 512-sample execution PASS; gain matching and simultaneous corners OPEN; both cabinet modules unfinished.
