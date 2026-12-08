# RESTORE POINT R3.9 — matched 128-sample test confirms C_B3_INV tolerance benefit; Twin LF refinement next

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.8_2026-12-06.md
Validated workflow run: 47712181905 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47712181905
Detailed report: BASSMAN_MATCHED_128SAMPLE_COMPARISON_R0.6.md

## New files
- `run_passive_tolerance_mc_r06.py`: matched 128-sample seven-cap Bassman control.
- `BASSMAN_MATCHED_128SAMPLE_COMPARISON_R0.6.md`: comparison of seven-cap and eight-cap cases.
- CI executes both matched 128-sample tests.

## Matched test
- 128 samples, seed 20261206; 92 passive elements; 14 points per cabinet.
- Control: seven Bassman capacitors at ±1%, C_B3_INV at ±5%.
- Candidate: same seven plus C_B3_INV at ±1%.
- All resistors ±1%, other capacitors ±5%.
- Generic finite-GBW amplifier model only.

## Results
Bassman:
- Seven-cap control: −0.947 to +0.856 dB; worst at 4 kHz.
- Eight-cap candidate: −0.701 to +0.683 dB; worst at 6 kHz.
- 1 kHz gain spread is effectively unchanged: approximately −0.43 to +0.45 dB.

Twin unchanged:
- Envelope −1.230 to +1.189 dB.
- 1 kHz gain spread −0.230 to +0.248 dB.

## Engineering decision
- Matched sampling supports C_B3_INV at ±1% as a candidate production tolerance for Bassman upper-band correction.
- Bassman passband gain spread is a separate issue from C_B3_INV.
- Twin's 128-sample envelope is wider than the original 32-sample screen; refine its LF chain, beginning with C_TW_HP2_2, C_TW_HP2_1 and C_TW_DIPOLE, without changing nominal capacitances.
- Random Monte Carlo is not exhaustive worst-case/corner validation.
- No TLE2074-specific or physical validation.

## Scope preserved
- Only Twin Reverb 2x12 C12N and Tweed Bassman 5F6-A 4x10 P10R, two independent modules on one card.
- Shared ±12 V / 0 V; THT passives preferred.
- No selector/buffer design, mic modelling or additional cabinet families.
- No final BOM/PCB/hardware freeze.

Status: Bassman matched tolerance comparison PASS; Twin LF tolerance robustness OPEN; both cabinet modules unfinished.
