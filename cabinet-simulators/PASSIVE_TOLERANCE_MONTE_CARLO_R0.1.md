# Passive tolerance Monte Carlo R0.1 — Twin 2x12 and Bassman 4x10

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Validated GitHub Actions run: 47711190596 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47711190596

## Method
- Both complete cabinet PEQ networks, using the exploratory generic finite-GBW 10 MHz amplifier model (not a TLE2074 model).
- 32 deterministic pseudo-random samples, seed 20261206.
- 92 passive R/C elements perturbed independently: resistors uniform ±1%, capacitors uniform ±5%.
- 14 response checkpoints per cabinet: 40, 70, 100, 150, 200, 500, 1000, 1500, 2000, 3000, 4000, 6000, 8000 and 10000 Hz.
- 896 sample/checkpoint comparisons against the nominal finite-GBW network.
- Original nominal decks and PEQ component values were not altered.

## Results
| Metric | Twin Reverb 2x12 | Bassman 4x10 |
|---|---:|---:|
| Worst signed deviation | -0.935 dB | -1.848 dB |
| Worst frequency | 40 Hz | 6 kHz |
| Overall sampled envelope | -0.935 to +0.831 dB | -1.848 to +1.541 dB |
| 1 kHz gain deviation | -0.223 to +0.226 dB | -1.149 to +1.075 dB |

Run output:
- 32 samples completed without ngspice errors.
- 92 passive elements were detected and perturbed.
- 14 checkpoints per cabinet; 896 comparisons total.

## Engineering interpretation
- This is a useful first sensitivity screen, not an exhaustive worst-case/corner proof.
- Twin's sampled 1 kHz gain spread is relatively small; its low-frequency endpoint shows a larger response sensitivity.
- Bassman's sampled gain spread at 1 kHz is already about ±1.1 dB, and the 6 kHz response shows the largest sampled deviation. This is not acceptable to freeze as a production response without further investigation.
- Do not simply change global gain or retune nominal PEQ values. First isolate which resistor/capacitor groups dominate the Bassman gain and upper-band spread, then choose realistic tighter tolerance grades or revise stage gain distribution and rerun the full loaded network.
- Do not apply a blanket ±5% to all capacitors in the eventual BOM without classifying film/electrolytic and frequency-critical components. The current network deck's capacitors are treated uniformly for this screening run.
- Generic finite-GBW op-amp model only. No TLE2074-specific, nonlinear, noise, thermal, package-crosstalk, or physical-speaker validation.

## Next required work
1. Add per-component sensitivity ranking for Bassman and Twin.
2. Run targeted corner tests on the most sensitive component groups, retaining the current nominal design as the immutable baseline.
3. Test gain-matching strategy using actual circuit topology; do not assume a trim pot until stability/noise and user-serviceability are assessed.
4. Repeat tolerance analysis with differentiated capacitor classes and realistic production grades.
5. Resolve TLE2074 manufacturer-model discrepancy before device-specific signoff.

Status: tolerance Monte Carlo screening completed; Bassman tolerance robustness remains OPEN. Neither cabinet is complete or hardware-frozen.
