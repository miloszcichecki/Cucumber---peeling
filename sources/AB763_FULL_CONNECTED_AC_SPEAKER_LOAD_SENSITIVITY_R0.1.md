# AB763 speaker-load contribution to the 1–10 kHz AC rise — R0.1

**Date:** 2026-12-03  
**Canonical repository/branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Speaker-model AC run:** [47029833154 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47029833154)  
**Speaker-model artifact:** [15683103144](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47029833154/artifacts/15683103144)  
**4 Ω control run:** [47029844219 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47029844219)  
**4 Ω control artifact:** [15683171471](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47029844219/artifacts/15683171471)

## Question

The first full connected static-rail AC analysis showed a rise in output gain between 1 kHz and 10 kHz. This diagnostic separates the contribution of the two-speaker C12N proxy from the remaining amplifier/tone-stack/OT response.

## Method

The complete connected R0.6 NORMAL and VIBRATO static-rail AC diagnostic decks were run unchanged except for the speaker load:
- Baseline: two identical C12N-derived speaker proxies in parallel.
- Control: one constant 4 Ω resistor from `OUT_HOT` to `OUT_RETURN`.

The 4 Ω load is a diagnostic control only. It is not a proposed replacement for the factory speaker load and does not alter the canonical R0.6 decks.

Both sets export the full 121-point magnitude/phase sweep from 10 Hz to 100 kHz.

## Full-system AC results

Output values are dBV for a normalized 1 V AC input.

| Load | Channel | 100 Hz | 1 kHz | 10 kHz | 1–10 kHz rise |
|---|---|---:|---:|---:|---:|
| Two-speaker proxy | NORMAL | 13.7064 | 32.0534 | 43.7499 | +11.6965 dB |
| Two-speaker proxy | VIBRATO | 18.8033 | 50.6413 | 65.7113 | +15.0700 dB |
| Constant 4 Ω | NORMAL | 10.9690 | 31.6629 | 38.1102 | +6.4473 dB |
| Constant 4 Ω | VIBRATO | 16.0659 | 50.2508 | 60.0716 | +9.8208 dB |

Replacing the frequency-dependent speaker proxy with 4 Ω reduces the 1–10 kHz rise by **5.2492 dB in both channels**. The speaker model is therefore a substantial contributor, but it does not explain the entire rise.

## Speaker proxy impedance calculation

The two identical speaker models are in parallel. Each driver uses:
- voice-coil resistance (R_e=6.05\ \Omega);
- voice-coil inductance (L_e=0.9\ \text{mH});
- motional branch (R_m=42.5\ \Omega), (L_m=7.221\ \text{mH}), (C_m=273.28\ \mu\text{F}).

The calculated combined impedance is:

| Frequency | Combined impedance | Magnitude |
|---|---:|---:|
| 100 Hz | (7.047+j8.607\ \Omega) | 11.124 Ω |
| 1 kHz | (3.029+j2.533\ \Omega) | 3.948 Ω |
| 10 kHz | (3.025+j28.245\ \Omega) | 28.407 Ω |

The load magnitude rises by **17.14 dB from 1 kHz to 10 kHz** because of the voice-coil inductance. This is consistent with the direction of the additional 5.25 dB output-gain rise observed with the speaker proxy.

## Full-sweep peaks

| Load | Channel | Peak frequency | Peak output |
|---|---|---:|---:|
| Two-speaker proxy | NORMAL | 7.356 kHz | 44.065 dBV |
| Two-speaker proxy | VIBRATO | 7.943 kHz | 66.085 dBV |
| Constant 4 Ω | NORMAL | 5.843 kHz | 38.716 dBV |
| Constant 4 Ω | VIBRATO | 7.356 kHz | 60.626 dBV |

The peaks are broad rather than narrow, and the output phase at the peak is close to 0°. The full response rolls off again toward 100 kHz. This does not look like a narrow oscillation in the measured closed-loop transfer, but it is not by itself a stability proof.

## Tone-stack setting context

The R0.6 decks use these fixed control positions:
- Treble: 200 kΩ upper / 50 kΩ lower split of the 250 kΩ pot — 20% wiper-voltage fraction from the signal-side for a linear divider, not an 80% mechanical A-taper position.
- Bass: 125 kΩ lower segment of the 250 kΩ pot — approximately 50%.
- Middle: 5 kΩ of the 10 kΩ pot — approximately 50%.

The factory C-FD layout identifies Bass 250 kΩ-A, Middle 10 kΩ-A and Treble 250 kΩ-A. The fixed split values in the R0.6 deck therefore represent one particular control setting, not a universal flat response. See the factory layout reference: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

## Interpretation

- The speaker proxy adds approximately 5.25 dB of the 1–10 kHz gain rise.
- A further 6.45 dB NORMAL / 9.82 dB VIBRATO rise remains with a constant 4 Ω load. That remaining response belongs to the tone-stack setting and the amplifier/OT closed-loop transfer, not the speaker impedance alone.
- The Treble control is set relatively high (approximately 80%). This is a material part of the modeled voicing and must not be mistaken for a fixed intrinsic response of the amplifier.
- No canonical component or topology change is justified by these data.

## Status

**PASS — the speaker-load sensitivity control executed and quantified the speaker proxy's contribution.**

The high-frequency rise is now partly explained by the documented speaker impedance and the chosen tone-stack control position. Exact original speaker model and user-selected control positions remain assumptions/corners. Further changes must wait until the remaining 4 Ω response is compared with the factory tone-stack/output-stage transfer and the OT model boundaries.
