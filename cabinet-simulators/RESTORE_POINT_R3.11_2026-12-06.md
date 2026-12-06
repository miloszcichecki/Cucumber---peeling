# RESTORE POINT R3.11 — Twin final LP2 tolerance improves matched 128-sample envelope

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.10_2026-12-06.md
Validated workflow run: 47712547236 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712547236
Detailed report: TWIN_TARGETED_TOLERANCE_R0.9.md

## New file
- `run_passive_tolerance_mc_r09.py`: 128-sample Twin final LP2 tolerance experiment.
- `TWIN_TARGETED_TOLERANCE_R0.9.md`: comparison and result.
- CI workflow includes the test.

## Experiment
- 128 deterministic samples, seed 20261206.
- All resistors ±1%; general capacitors ±5%.
- Bassman eight selected capacitors at ±1%.
- Twin C_TW_HP2_1, C_TW_HP2_2, C_TW_DIPOLE and C_TW_LP2 at ±1%.
- 92 passives, 14 frequencies per cabinet; nominal values unchanged.

## Results
Twin:
- Initial baseline envelope: −1.230 to +1.189 dB.
- After three LF capacitors at ±1%: −0.758 to +0.857 dB.
- After adding C_TW_LP2 at ±1%: −0.628 to +0.706 dB.
- 1 kHz gain deviation: −0.230 to +0.251 dB.
- Worst sampled point now 100 Hz.

Bassman unchanged:
- Envelope −0.701 to +0.683 dB.
- 1 kHz gain deviation −0.428 to +0.454 dB.

## Engineering decision
- Four targeted Twin capacitors at ±1% materially reduce sampled spread.
- The remaining 100 Hz Twin tail must be checked using larger sampling and simultaneous corner tests.
- Next step: 512-sample Monte Carlo for both networks using current candidate tolerance sets; do not freeze BOM before it.
- Random Monte Carlo is not exhaustive worst-case proof; generic finite-GBW amplifier model only.

## Scope preserved
- Only Twin Reverb 2x12 C12N and Tweed Bassman 5F6-A 4x10 P10R, two independent modules on one card.
- Shared ±12 V / 0 V; THT passives preferred.
- No selector/buffer design, mic modelling or extra cabinet families.
- No final BOM/PCB/hardware freeze.

Status: Twin targeted tolerance candidate PASS; larger-sample and simultaneous corner validation OPEN.
