# CAB FENDER — Twin Reverb 2x12 + Tweed Bassman 5F6-A 4x10
## Driver electrical models — R0.1

**Scope:** two independent line-level cabinet-simulator channels on one PCB. This document records the speaker-driver electrical models only. It is not the acoustic cabinet transfer function and does not claim that the cabinet simulators are complete.

## Repository audit

The existing `main` branch is the Fender Twin Reverb AB763 amplifier-reference project. It already contains a two-driver Jensen C12N-class electrical load model and measured AC sensitivity runs. It contains no P10R/Bassman cabinet-simulator design files. This work is therefore isolated on branch `cab-fender-twin-bassman`; no canonical AB763 files on `main` are modified.

Existing evidence reused:
- `circuits/reference/AB763_SPEAKER_SYSTEM_SOURCE_REVIEW_R0.1.md`
- `sources/AB763_CFD_SPEAKER_INTERFACE_LOAD_R1.25.md`
- `sources/AB763_FULL_CONNECTED_AC_SPEAKER_LOAD_SENSITIVITY_R0.1.md`

## Driver and array reference values

All values below are for the 8-ohm versions.

| Parameter | Twin: Jensen C12N, each | Bassman: Jensen P10R, each |
|---|---:|---:|
| Re | 6.05 ohm | 6.68 ohm |
| Le at 1 kHz | 0.90 mH | 0.54 mH |
| Fs | 113 Hz | 97 Hz |
| Qms | 7.52 | 14.83 |
| Qes | 1.18 | 1.82 |
| Qts | 1.02 | 1.62 |
| Mms | 29.9 g | 15.2 g |
| Cms | 66 um/N | 177 um/N |
| BL | 10.46 Tm | 5.83 Tm |
| Vas | 22.6 L | 27.4 L |
| Sensitivity | 97.7 dB | 94.2 dB |
| AES power | 50 W | 25 W |

Sources: Jensen C12N 8-ohm specification and existing repository source review; Jensen P10R 8-ohm specification sheet (links below).

## Historical array wiring and derived values

- Twin Reverb 2x12: two 8-ohm C12N drivers in parallel → 4-ohm nominal array.
- Tweed Bassman 5F6-A 4x10: four 8-ohm P10R drivers in parallel → 2-ohm nominal array.

| Aggregate parameter | Twin 2x C12N | Bassman 4x P10R |
|---|---:|---:|
| Nominal impedance | 4 ohm | 2 ohm |
| DC resistance (Re/N) | 3.025 ohm | 1.670 ohm |
| Le/N | 0.450 mH | 0.135 mH |
| Fs | 113 Hz | 97 Hz |
| Aggregate Vas (sum) | 45.2 L | 109.6 L |
| Qts of each identical driver | 1.02 | 1.62 |

These are electrical array equivalents for identical drivers in parallel. The acoustic array is not a single enlarged piston: spacing, baffle, rear radiation and mutual acoustic coupling remain separate effects.

## Motional impedance branch derivation

Use the standard small-signal electromechanical equivalent: voice-coil Re and Le in series with the electrically reflected mechanical motional impedance, represented as a parallel RLC branch.

For one driver:
- Lmot = (BL)^2 * Cms
- Cmot = Mms / (BL)^2
- Rmot = (BL)^2 / Rms, with Rms = 2*pi*Fs*Mms/Qms

### P10R calculation

Using Jensen 8-ohm P10R data:
- Lmot = 6.016 mH
- Cmot = 447.205 uF
- Rms = 0.625 N*s/m
- Rmot = 54.41 ohm
- calculated Qes = 1.821; calculated Qts = 1.621
- calculated resonance from Lmot/Cmot = 97.03 Hz

The derived Qes/Qts and resonance agree with Jensen's published values within rounding. Jensen's table also lists an "R_ES" value of 102 ohm; that value does not reconcile with the Rmot derived from the published Fs, Mms, BL and Qms (54.4 ohm). Do not silently substitute 102 ohm into this motional RLC. Preserve it as an unresolved datasheet-field discrepancy until its definition is confirmed.

Four identical P10R branches in parallel:
- Re_array = 1.670 ohm
- Le_array = 0.135 mH
- Rmot_array = 13.603 ohm
- Lmot_array = 1.504 mH
- Cmot_array = 1,788.82 uF

### C12N calculation / inherited model

The existing AB763 repository model uses two individual C12N-class branches in parallel:
- per driver Re=6.05 ohm, Le=0.90 mH
- per-driver motional RLC: Rmot=42.5 ohm, Lmot=7.221 mH, Cmot=273.28 uF
- repository records a Q-derived Rmot cross-check of approximately 38.8 ohm and retains 38.8–42.5 ohm as a model corner.

Equivalent two-driver array:
- Re_array = 3.025 ohm
- Le_array = 0.450 mH
- Rmot_array = 21.25 ohm (using the inherited 42.5-ohm nominal)
- Lmot_array = 3.6105 mH
- Cmot_array = 546.56 uF

The existing C12N model is a provisional current-datasheet proxy, not a measured 1960s production sample.

## Important boundary

The 4-ohm Twin and 2-ohm Bassman figures describe historical speaker wiring, not loads that the line-level simulator output must drive. The PCB output is line-level. The electrical impedance model is useful for source/load and electro-acoustic modelling; it is not itself the cabinet's acoustic frequency response.

The next acoustic modelling step must use the published frequency-response curves as target data, with explicit IEC-baffle notch caveats for P10R, and must keep the original cabinet/baffle radiation contribution separate from the driver impedance model. No guessed sealed/ported hi-fi alignment is permitted.

## Sources
- Jensen C12N current specification: https://www.jensentone.com/specification-sheet/16
- Jensen P10R current specification: https://www.jensentone.com/specification-sheet/36
- Jensen P10R product information: https://www.jensentone.com/vintage-alnico/p10r
- Existing C12N repository source review: https://github.com/miloszcichecki/Cucumber---peeling/blob/main/circuits/reference/AB763_SPEAKER_SYSTEM_SOURCE_REVIEW_R0.1.md
