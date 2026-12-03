# AB763 tone-stack treble-split sensitivity — R0.1

**Date:** 2026-12-03  
**Workflow run:** [47030189345 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47030189345)  
**Raw artifact:** [15683311615](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47030189345/artifacts/15683311615)  
**Diagnostic decks:** `tests/AB763_FULL_R0.6_NORMAL_TONE50_AC_DIAG_R0.1.cir`, `tests/AB763_FULL_R0.6_VIBRATO_TONE50_AC_DIAG_R0.1.cir`

## Purpose

This is a control-position sensitivity check only. It does not change the canonical R0.6 decks. It compares the current R0.6 treble-pot resistor split with an equal-resistance split while retaining the complete connected circuit, static HT/bias operating point, speaker proxy, NFB and output load.

The diagnostic split is 125 kΩ upper / 125 kΩ lower. This is an equal-resistance divider, **not a claim that the A-taper treble knob is mechanically at 50%**.

## Important correction to the prior interpretation

The canonical R0.6 deck uses:
- treble upper leg: 200 kΩ;
- treble lower leg: 50 kΩ;
- total: 250 kΩ.

For a linear divider, the wiper voltage fraction from the signal-side top is:

[
\frac{50}{200+50}=0.20
]

So the present split is a **20% wiper-voltage fraction**, not 80%. Because the factory control is an audio-taper 250 kΩ-A potentiometer, this resistor ratio must not be equated directly with a physical knob angle. The exact A-taper curve/rotation mapping is not yet validated.

The factory C-FD layout identifies the control as 250 kΩ-A Treble; it does not prescribe a knob setting.

## AC comparison

Output values are dBV for a normalized 1 V AC input, with the original two-speaker proxy.

| Channel | Current 200k/50k split: 1 kHz | Equal split 125k/125k: 1 kHz | Current split: 10 kHz | Equal split: 10 kHz |
|---|---:|---:|---:|---:|
| NORMAL | 32.0534 | 39.4608 | 43.7499 | 51.4485 |
| VIBRATO | 50.6413 | 58.0490 | 65.7113 | 73.4090 |

The equal-resistance split increases gain by approximately:
- NORMAL: +7.407 dB at 1 kHz and +7.699 dB at 10 kHz;
- VIBRATO: +7.408 dB at 1 kHz and +7.698 dB at 10 kHz.

Broad peaks remain near 7.356 kHz NORMAL and 7.943 kHz VIBRATO. The full sweep is included in the workflow artifact.

## Interpretation

- The current 200k/50k split attenuates the treble-wiper signal substantially more than the equal 125k/125k split.
- The roughly 7.5 dB gain difference is consistent with the change in wiper divider ratio.
- Therefore the measured high-frequency response is materially dependent on the chosen treble-pot split. It is not a fixed intrinsic response of the AB763 circuit.
- No canonical circuit change is justified. The exact A-taper mapping and intended control positions must be established before choosing a permanent setting.

## Status

**PASS — the equal-split treble sensitivity control completed in ngspice 45.2 for both channels.**

**OPEN:** determine/record the intended audio-taper control positions and validate the tone-stack response against the factory C-FD network. Do not convert the diagnostic equal split into a canonical setting without that check.
