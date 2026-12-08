# RESTORE POINT R3.3 — first passive-tolerance Monte Carlo completed; Bassman robustness OPEN

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.2_2026-12-06.md
Validated workflow run: 47711190596 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47711190596
Detailed report: PASSIVE_TOLERANCE_MONTE_CARLO_R0.1.md

## New files
- `run_passive_tolerance_mc_r01.py`: deterministic Monte Carlo runner.
- `PASSIVE_TOLERANCE_MONTE_CARLO_R0.1.md`: method, results, limitations and next work.
- CI workflow now runs this sweep after generic finite-GBW validation.

## Confirmed test result
- 32 deterministic samples; seed 20261206.
- 92 passive R/C elements perturbed independently: R ±1%, C ±5%.
- 14 response points per cabinet; 896 sample/checkpoint comparisons.
- Twin: worst deviation −0.935 dB at 40 Hz; envelope −0.935 to +0.831 dB; 1 kHz gain spread −0.223 to +0.226 dB.
- Bassman: worst deviation −1.848 dB at 6 kHz; envelope −1.848 to +1.541 dB; 1 kHz gain spread −1.149 to +1.075 dB.
- ngspice Monte Carlo stage and complete workflow passed.

## Engineering decision
- The tolerance sweep is a screening result, not an exhaustive worst-case/corner proof.
- Bassman is NOT tolerance-robust enough to freeze: investigate component sensitivities and gain spread before retuning or approving the BOM.
- Twin's sampled passband gain spread is smaller, but its low-frequency sensitivity remains open.
- Preserve nominal PEQ decks and values unchanged while investigating.
- The uniform capacitor ±5% assumption is provisional; next run must distinguish frequency-critical film capacitors and any electrolytics rather than applying one class to all.
- No production TLE2074 validation: finite-GBW model remains generic.
- No device-specific noise/THD/slew/swing/overload/stability, quad package crosstalk, physical speaker, PCB or enclosure signoff.

## Preserved project scope
- One physical card, two independent cabinet modules only: Twin Reverb 2x12 C12N open/semi-open; Tweed Bassman 5F6-A 4x10 P10R enclosure response.
- Shared ±12 V / 0 V supply architecture.
- THT passives preferred; no premature selector/buffer design; no microphone modelling or additional cabinet families.
- 20 active channels remain the current topology.
- Ideal PEQ and R3.2 finite-GBW baseline remain unchanged.

## Next step
Run per-component sensitivity ranking for both networks, identify dominant contributors to Bassman's 1 kHz gain and 6 kHz response spread, then perform targeted corners and tolerance-class refinement. Do not adjust nominal PEQ values until sensitivity evidence supports a change.

Status: initial passive-tolerance Monte Carlo PASS as a test execution; production tolerance robustness OPEN; both cabinet modules unfinished.
