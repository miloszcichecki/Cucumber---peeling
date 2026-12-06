# RESTORE POINT R3.8 — 128-sample tolerance screen completed; Twin low-frequency tolerance needs refinement

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.7_2026-12-06.md
Validated workflow run: 47712037032 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712037032
Detailed report: PASSIVE_TOLERANCE_128SAMPLE_R0.5.md

## New file
- `run_passive_tolerance_mc_r05.py`: 128-sample screen with eight Bassman capacitors at ±1%.
- `PASSIVE_TOLERANCE_128SAMPLE_R0.5.md`: full result and interpretation.
- CI workflow executes this test.

## Test configuration
- 128 deterministic samples, seed 20261206.
- 92 passive R/C elements; 14 points per cabinet; 3,584 sample/checkpoint comparisons.
- Resistors ±1%, general capacitors ±5%.
- Bassman C_B1_1, C_B1_2, C_B1_3, C_B2_1, C_B2_2, C_B2_3, C_B_LP2 and C_B3_INV at ±1%.
- Generic finite-GBW op-amp approximation; nominal values unchanged.

## Results
- Twin: envelope −1.230 to +1.189 dB; worst at 40 Hz; 1 kHz gain −0.230 to +0.248 dB.
- Bassman: envelope −0.701 to +0.683 dB; worst at 6 kHz; 1 kHz gain −0.428 to +0.454 dB.

## Engineering decisions
- 128 samples expose wider Twin tails than the prior 32-sample screen. Twin cannot be declared tolerance-robust; its LF chain (C_TW_HP2_2, C_TW_HP2_1 and C_TW_DIPOLE) requires targeted tolerance investigation.
- Bassman upper band appears improved in this candidate, but compare against a matched 128-sample seven-cap control before attributing improvement to C_B3_INV.
- Do not change nominal PEQ values.
- No exhaustive worst-case/corner proof; no TLE2074-specific or physical validation.

## Scope preserved
- Only Twin Reverb 2x12 C12N and Tweed Bassman 5F6-A 4x10 P10R, two independent modules on one card.
- Shared ±12 V / 0 V; THT passives preferred.
- No selector/buffer design, mic modelling or other cabinet families.
- No final BOM/PCB/hardware freeze.

Status: R0.5 Monte Carlo execution PASS; Twin tolerance refinement OPEN; Bassman matched control required; both cabinet modules unfinished.
