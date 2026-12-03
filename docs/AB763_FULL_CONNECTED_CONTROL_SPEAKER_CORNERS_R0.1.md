> **SUPERSEDED FOR CURRENT FACTORY-REFERENCE RESPONSE (2026-12-03).** These R0.6 control/speaker corners were generated against the earlier simplified tone-stack topology and the prior AC switch fixture. Do not use their numerical values as R0.7 factory-reference corners. Re-run any required corners only against the R0.7 R0.2 fixed-switch fixtures with evidence-backed parameter bounds. Historical evidence only.

# AB763 full-connected control-position and speaker-proxy corners — R0.1

**Date:** 2026-12-03  
**Repository/branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Workflow:** [47031970238 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031970238)  
**Artifact:** [15683129145](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031970238/artifacts/15683129145)  
**ngspice:** 45.2  
**Generator:** `scripts/generate_tone_speaker_corner_decks.py`

## Method

The generator creates 16 diagnostic-only derivatives from the retained full-connected R0.6 NORMAL/VIBRATO AC decks:
- 14 control-position cases: Treble E10/E80/E90, Bass E10/E90, Middle E10/E90 for both channels. The existing E20 R0.6 baseline and E50 equal-split Treble test are reused from the preceding AC matrix.
- 2 speaker-proxy cases: reduce each driver's motional resistance from 42.5 Ω to 38.8 Ω, one per channel, leaving the other C12N-derived proxy parameters unchanged.

For Treble, E10/E20/E50/E80/E90 are **electrical wiper-voltage fractions from the signal-side** represented by linear resistor splits:
- E10 = 225 kΩ upper / 25 kΩ lower;
- E20 = 200 kΩ / 50 kΩ (R0.6);
- E50 = 125 kΩ / 125 kΩ;
- E80 = 50 kΩ / 200 kΩ;
- E90 = 25 kΩ / 225 kΩ.

For Bass, E10/E90 use 25 kΩ / 225 kΩ rheostat equivalents; for Middle they use 1 kΩ / 9 kΩ. These are electrical sensitivity points only, not mechanical knob angles. The actual factory controls are audio-taper parts; exact A-taper rotation mapping remains OPEN.

The control-position cases use the constant 4 Ω diagnostic load to isolate the tone network. The speaker-Rm cases use the full two-speaker C12N-derived impedance proxy. All 16 decks retain the connected R0.6 amplifier path and run 121 AC points from 10 Hz to 100 kHz.

## Treble-position sensitivity

Output is dBV for a normalized 1 V AC input.

| Electrical Treble position | NORMAL 1 kHz | NORMAL 10 kHz | VIBRATO 1 kHz | VIBRATO 10 kHz |
|---|---:|---:|---:|---:|
| E10 — 225k/25k | 25.848 | 32.252 | 44.434 | 54.213 |
| E20 — 200k/50k (R0.6) | 31.663 | 38.110 | 50.251 | 60.072 |
| E50 — 125k/125k | 39.070 | 45.809 | 57.659 | 67.770 |
| E80 — 50k/200k | 42.677 | 49.948 | 61.264 | 71.911 |
| E90 — 25k/225k | 43.555 | 51.060 | 62.142 | 73.024 |

Relative to E20, the E10 setting lowers output by about 5.82 dB at 1 kHz and 5.86 dB at 10 kHz. E50 raises it by about 7.41 / 7.70 dB; E80 by about 11.01 / 11.84 dB; E90 by about 11.89 / 12.95 dB. NORMAL and VIBRATO show nearly identical deltas.

**Finding:** Treble position is the dominant control-position influence on the 1–10 kHz response in this fixture. The current R0.6 200k/50k split is not a factory-mandated mechanical knob position. No resistor change is justified until the actual 250 kΩ-A taper curve is established.

## Bass and Middle corners

Compared with the R0.6 125 kΩ Bass / 5 kΩ Middle equivalents:

- Bass E10/E90 change output by less than about 0.01 dB at 1–10 kHz. At 100 Hz the change is approximately +0.04 / −0.06 dB. The largest observed differences occur below 25 Hz (up to about 1.38 dB in NORMAL and 0.75 dB in VIBRATO), outside the principal guitar band.
- Middle E10/E90 change output by about −0.083 / +0.073 dB at 1 kHz and −0.069 / +0.061 dB at 10 kHz. The maximum absolute sweep differences are about 0.084 dB.

**Finding:** Bass and Middle electrical corners have a small effect on the measured 1–10 kHz rise at the tested operating point. Treble remains the dominant control.

## Speaker motional-resistance corner

The existing full two-speaker proxy uses 42.5 Ω motional resistance per driver. The documented Qms/Qes cross-check gives a lower estimate of about 38.8 Ω. Changing both drivers to 38.8 Ω while keeping Re=6.05 Ω, Le=0.9 mH, Fs=113 Hz and the other proxy parameters fixed produced:

- Maximum magnitude change across the 121-point sweep: **0.1101 dB at 125.9 Hz**.
- At 100 Hz: approximately −0.0242 dB.
- At 1 kHz: approximately +0.00025 dB.
- At 10 kHz: effectively 0 dB.

**Finding:** the documented 38.8–42.5 Ω motional-resistance spread is not responsible for the 1–10 kHz gain rise. Voice-coil inductance remains a major high-frequency load term, but this run did not invent an Le tolerance interval: Le was held at the documented 0.9 mH because no bounded manufacturer interval is present in the current repository evidence.

## Acceptance and limitations

**PASS — execution:** all 16 generated full-connected corner decks converged and completed 121-point AC sweeps in ngspice 45.2.

**PASS — sensitivity attribution:** Treble dominates the 1–10 kHz output change; Bass/Middle corners are minor in that band; the documented speaker Rm spread has negligible 1–10 kHz effect.

**OPEN — real knob-position mapping:** factory 250 kΩ-A taper/rotation mapping is not yet sourced. Electrical fractions must not be presented as physical knob percentages.

**OPEN — speaker inductance bounds:** Le=0.9 mH remains a proxy value, not a validated production tolerance interval. Do not invent a corner range.

**OPEN — complete-reference response acceptance:** the 4 Ω load is a diagnostic control, not the factory two-speaker load. No canonical circuit component or topology was changed. Static-rail AC does not qualify clipping, blocking, power, supply ripple, dynamic tremolo or large-signal OT behaviour.

## Next step

Close the evidence gap for the 250 kΩ-A control taper and the C12N voice-coil inductance range using an allowed, traceable source. Until those bounds are supported, keep the current R0.6 control setting and speaker model as explicit proxies, not factory-exact values. Then rerun the same full-connected corner matrix with evidence-backed limits.
