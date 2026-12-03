# AB763 complete connected static-rail AC diagnostic — R0.1

**Date:** 2026-12-03  
**Canonical repository/branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Derived decks:**  
- `tests/AB763_FULL_R0.6_NORMAL_AC_DIAG_R0.1.cir`
- `tests/AB763_FULL_R0.6_VIBRATO_AC_DIAG_R0.1.cir`

**Workflow:** [ngspice-full-static-ac.yml](../.github/workflows/ngspice-full-static-ac.yml)  
**Run:** [47029833154 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47029833154)  
**ngspice:** 45.2  
**Raw log artifact:** [15683820107](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47029292801/artifacts/15682917796)

## Purpose and scope

This is the first converged small-signal AC analysis of the complete connected R0.6 reference. Both NORMAL and VIBRATO variants retain the complete audio paths, reverb network, tremolo/roach network, phase inverter, 6L6GC output quartet, coupled output transformer, NFB path and speaker load.

The canonical R0.6 transient decks are unchanged. These are separate diagnostic derivatives.

### Static-rail method

AC analysis requires a DC operating point. The 50 Hz HT and bias sine sources were therefore replaced only in these diagnostic copies with DC-equivalent source values:
- HT rectifier inputs: +464.48 V and −464.48 V;
- bias rectifier source: −60.94 V;
- standby switch forced closed for the operating point.

The original HT rectifier diode strings, filter network, bias rectifier/divider, and all downstream circuit blocks remain connected. This is a static operating-point approximation, not a transient PSU-ripple simulation and not a new transformer specification.

## DC operating point

| Node | Static AC-fixture OP | R0.6 transient-window mean (NORMAL/VIBRATO) |
|---|---:|---:|
| A rail | 460.1454 V | 460.2478 / 459.9234 V |
| B rail | 459.3162 V | 459.4392 / 459.1024 V |
| C rail | 446.9329 V | 447.0594 / 446.7313 V |
| D rail | 409.0139 V | 409.1326 / 408.8303 V |
| BIAS_RAW | −59.5784 V | −59.59044 / −59.59043 V |
| NBIAS | −52.0103 V | approximately −52.022 V |

The static DC rails closely reproduce the mean rails from the retained R0.6 transient evidence. Representative tube voltages are also close: V1A plate 270.5496 V / cathode 2.07696 V; V3 plate 440.6907 V / cathode 8.71832 V; V7 plate 459.4275 V / screen 458.9099 V / grid −52.0103 V.

The static roach state resolves to LAMP_STATE ≈0.1244 and LDR_STATE ≈3.417 MΩ. This is a frozen DC state; it does not represent the time-varying tremolo modulation of the transient run.

## Small-signal output response

A normalized 1 V AC source is applied to the selected channel input; the other channel input is AC-grounded. Output is measured at the loaded speaker-hot node OUT_HOT. The values below are output dBV for a 1 V AC input.

| Frequency | NORMAL | VIBRATO |
|---|---:|---:|
| 100 Hz | 13.7064 dBV | 18.8033 dBV |
| 1 kHz | 32.0534 dBV | 50.6413 dBV |
| 10 kHz | 43.7499 dBV | 65.7113 dBV |

Measured output phase at 1 kHz relative to the selected input:
- NORMAL: +1.591°
- VIBRATO: +2.283°

Both full connected AC analyses completed 121 AC data points from 10 Hz to 100 kHz and exported the complete magnitude/phase sweep to the run artifact.

The exported sweep peaks broadly at 7.356 kHz (NORMAL, 44.065 dBV) and 7.943 kHz (VIBRATO, 66.085 dBV), then rolls off toward 100 kHz. The corresponding 4 Ω resistive-load control and impedance analysis are recorded in [AB763_FULL_CONNECTED_AC_SPEAKER_LOAD_SENSITIVITY_R0.1.md](AB763_FULL_CONNECTED_AC_SPEAKER_LOAD_SENSITIVITY_R0.1.md). The speaker proxy contributes approximately 5.25 dB of the 1–10 kHz rise; the remaining rise with 4 Ω is associated with the selected tone-stack setting and the amplifier/OT closed-loop transfer. The R0.6 decks set Treble upper/lower resistor split is 200k/50k, giving a 20% wiper-voltage fraction from the signal-side for a linear divider; Bass and Middle use 125k/5k lower-leg equivalents. These are resistor splits, not validated mechanical positions of the factory A-taper pots. Equal-split treble sensitivity is documented in [AB763_FULL_CONNECTED_TREBLE_SPLIT_SENSITIVITY_R0.1.md](AB763_FULL_CONNECTED_TREBLE_SPLIT_SENSITIVITY_R0.1.md).

## Acceptance and interpretation

**PASS — static-rail DC operating point converged and the complete connected NORMAL/VIBRATO circuits produced AC responses in ngspice 45.2.**

Combined with the isolated-device derivative checks:
- 12AX7/12AT7: seven measured-bias AC-vs-DC gm comparisons passed within 0.0002%;
- 6L6GC: four measured-bias AC-vs-DC gm comparisons passed below 0.001%;
- all three tube-model families used in R0.6 therefore pass the tested small-signal derivative-consistency checks at representative measured bias conditions.

This does **not** close all complete-reference AC validation. The 1–10 kHz rise has been separated into a speaker-load contribution (~5.25 dB) and a remaining 4 Ω response. The exported full sweep shows a broad 5.8–8 kHz peak rather than a narrow oscillatory spike. The remaining rise is consistent with the high Treble setting and amplifier/OT transfer, but must be compared with the factory tone-stack/output-stage response before final frequency-response acceptance. The static fixture also freezes the roach/LDR state and does not include 50 Hz supply ripple or time-varying tremolo.

## Remaining OPEN items

1. Explain and validate the rising 1–10 kHz response, including the speaker and output-transformer surrogate limits.
2. Characterize the full AC sweep shape and any peaking/phase margin implications; existing R1.41 NFB polarity/Middlebrook evidence remains authoritative and is not repeated here.
3. Assess how static LDR operating state relates to the transient tremolo modulation; do not treat this static AC deck as a tremolo-rate model.
4. Keep PSU ripple, startup, large-signal clipping, grid-current conduction and blocking/recovery claims tied to the existing transient/model limitations.

## Next step

Compare the remaining 4 Ω response with the factory AB763 tone-stack transfer and the OT model boundaries, then check realistic control-position and speaker-load corners. Do not modify the canonical R0.6 decks until a discrepancy with the factory reference is demonstrated.
