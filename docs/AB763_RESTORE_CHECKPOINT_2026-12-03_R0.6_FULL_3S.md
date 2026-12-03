> **HISTORICAL CHECKPOINT — SUPERSEDED FOR CURRENT WORK (2026-12-03).** Resume from [R0.7 factory-reference checkpoint](AB763_RESTORE_CHECKPOINT_2026-12-03_R0.7_FACTORY_REFERENCE.md), not from this R0.6 state. R0.6 tone-stack AC response and speaker-corner numerical results are superseded by the factory-connected R0.7 tone stack and R0.2 switch-state-corrected AC fixtures. Retain this file only as historical evidence for the earlier NFB-polarity and 3-second transient work.

# AB763 restore checkpoint — 2026-12-03, R0.6 full 3-second pass

## Repository and restore

- Canonical repository: `miloszcichecki/Cucumber---peeling`
- Canonical branch: `main`
- Main tip when checkpoint written: `f8e0dda4cf1f30e50569f56521ca81f33009436a`
- Restore branch: `restore/AB763-R0.6-full-3s-NFB-stable-20261203`
- Preserve R0.5 as the historical opposite-NFB-polarity restore; do not overwrite it.

## Canonical integrated files

- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.6_NORMAL.cir`
- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.6_VIBRATO.cir`

Both include the complete C-FD Normal/Vibrato reference: HT supply and filters, bias, heaters, both channel preamps, reverb send/driver/tank/recovery/mix, optical tremolo, PI, four 6L6GC output tubes, TR3 and two-speaker load. R0.6 uses the NFB-stable functional TR3 secondary phase candidate:
- `K_OT_HOT = +0.9997981`
- `K_OT_COLD = -0.9997981`
- `K_OT_PRIMARY = -0.9999`

The factory C-FD drawing does not explicitly mark winding dots. This is the electrically required negative-feedback phase inferred from AC and transient validation, not a claim that the drawing specifies the transformer lead-colour convention.

## Completed validations

1. **Full integrated 3.0 s / 10 µs transient PASS**
   - GitHub Actions run: `47009606308` (final run 2)
   - Commit: `7b5ad9ce50886e2ab360d32b43fb7b2c90b51b20`
   - Artifact: `15673905729`
   - Both Normal and Vibrato reached exactly 3.000000 s, produced data and measurements, and completed ngspice 45.2 without timestep abort.
   - Output RMS (2.8–3.0 s): Normal 0.179864 V; Vibrato 1.40332 V. Input is 10 mV peak at 1 kHz; channel control settings/topologies differ, so these are not equal-gain tests.
   - BRAW: Normal 460.262 V; Vibrato 459.938 V.
   - D rail: Normal 409.133 V; Vibrato 408.830 V.
   - Heater bus: 6.2893 V RMS.
   - Output tube cathode current (2.8–3.0 s transient-window means; corrected against the retained R0.6 raw logs): Normal V7/V8 31.15348 mA each, V9/V10 30.74147 mA each; Vibrato V7/V8 31.87980 mA each, V9/V10 31.59420 mA each. Pair mismatch: Normal 0.41201 mA; Vibrato 0.28560 mA. These are driven-transient means, not quiescent DC operating-point values. See `sources/AB763_6L6GC_INTEGRATED_BIAS_AC_LINEARIZATION_R0.2.md` for measured electrode averages and device-level AC derivative checks.
   - Reverb/tremolo paths active; see R1.41 for measured tank and LDR/lamp details.

2. **Corrected Middlebrook AC NFB PASS**
   - GitHub Actions run: `47009864140` (quick run 131)
   - Commit: `1324199b3c18e4f424d319f50a5e499882308787`
   - Corrected complex impedance-ratio post-processing script: `scripts/analyze_nfb_middlebrook_r1.py`
   - Stable polarity minimum PM 52.91°, minimum GM +38.19 dB.
   - Wrong-dot control GM −29.49 dB.
   - Script combines measured complex `Tv` and `r=Z2/Z1` using Middlebrook correction `T=(Tv-r)/(1+r)`.

3. **Isolated transient polarity controls PASS**
   - GitHub Actions run: `47009864196` (transient run 5)
   - Commit: `1324199b3c18e4f424d319f50a5e499882308787`
   - Stable secondary polarity: output RMS 0.179938 V, min −0.244884 V, max +0.209675 V.
   - Wrong-dot control: output RMS 130.416 V, min −1317.404 V, max +906.830 V.
   - Open-loop control: output RMS 0.327451 V.
   - 10 kΩ grid stopper did not cure wrong-dot runaway.

4. **Full integrated R0.6 smoke PASS**
   - GitHub Actions run: `47008756851`
   - Both channels completed the 1.2 s smoke interval.

## Key documents

- `sources/AB763_CFD_NFB_POLARITY_MIDDLEBROOK_CORRECTION_R1.41.md` — authoritative NFB polarity, Middlebrook correction and integrated results.
- `sources/AB763_CFD_TR3_1750W_PROXY_BOUNDARY_R1.38.md` — Hammond 1750W 2k:4 replacement proxy boundaries.
- `sources/AB763_CFD_OUTPUT_OSCILLATION_DIAGNOSTIC_R1.39.md` — historical diagnosis, marked superseded for NFB polarity by R1.41.
- `sources/AB763_CFD_NFB_MIDDLEBROOK_VALIDATION_R1.39.md` — historical analysis, marked superseded by R1.41.
- `scripts/analyze_nfb_middlebrook_r1.py` — reproducible AC loop-gain post-processor.

## Do not claim final hardware readiness

The integrated 3-second SPICE reference is running and stable in its present operating point, but remaining validation is required:
- the CC0 6L6GC model omits G1 grid current; large-signal clipping, blocking and recovery are not yet validated;
- output power, THD, clipping symmetry and frequency response under power need tests;
- input-jack HIGH/LOW loading and normal-contact states need complete AC/transient/corner validation;
- speaker, OT, HT and reverb tank/transformer parameter corners must be swept;
- original Fender 125A29A winding impedance/capacitance are not published; Hammond 1750W is a documented replacement proxy, not original winding measurements.

Resume from this checkpoint without restarting the completed full R0.6 run, Middlebrook analysis or polarity controls.


## AC small-signal continuation checkpoint — 2026-12-03

- Isolated model derivative consistency is now validated for all three model families used by R0.6:
  - 12AX7 and 12AT7: seven measured-bias points, AC gm versus central DC finite difference mismatch ≤0.0002%.
  - 6L6GC: four measured-bias points, mismatch <0.001%.
- Full connected R0.6 NORMAL and VIBRATO static-rail AC diagnostics both converged in ngspice 45.2 and completed 121 points from 10 Hz to 100 kHz.
- Static rail DC equivalent was calibrated to the retained transient means: HT source inputs ±464.48 V; bias source −60.94 V; solved A/B/C/D = 460.1454/459.3162/446.9329/409.0139 V; NBIAS = −52.0103 V.
- Full connected AC results and limitations are recorded in [AB763_FULL_CONNECTED_STATIC_RAIL_AC_DIAGNOSTIC_R0.1.md](../sources/AB763_FULL_CONNECTED_STATIC_RAIL_AC_DIAGNOSTIC_R0.1.md). Run: [47029292801 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47029292801).
- Do not claim complete-reference AC frequency-response acceptance yet. The measured gain rises strongly between 1 kHz and 10 kHz in both channels; investigate output transformer/speaker surrogate behaviour and missing high-frequency parasitics.
- Static LDR state does not model tremolo-rate modulation; DC-equivalent HT/bias sources do not model supply ripple. Canonical R0.6 transient decks remain unchanged.
- **Exact next task:** investigate the 1–10 kHz gain rise using existing AC evidence and the existing OT/speaker network. Do not change canonical R0.6 components/topology until the cause is isolated and documented.


## AC response / speaker-load continuation — 2026-12-03

- Full connected static-rail AC sweeps are exported (121 points, 10 Hz–100 kHz) for NORMAL and VIBRATO with the two-speaker proxy and with a diagnostic 4 Ω resistor control.
- The 4 Ω control reduces the 1–10 kHz rise by 5.249 dB in both channels, quantifying the contribution of the C12N proxy's voice-coil inductance.
- Two-speaker proxy impedance: 3.948 Ω at 1 kHz; 28.407 Ω at 10 kHz. Broad system peaks are 7.356 kHz NORMAL / 7.943 kHz VIBRATO with the speaker proxy; the 4 Ω control peaks at 5.843 / 7.356 kHz.
- R0.6 treble split is 200k upper / 50k lower, giving a 20% wiper-voltage fraction for a linear divider (not a mechanical A-taper knob percentage); Bass and Middle use 125k and 5k lower-leg equivalents. Factory C-FD potentiometer values are 250 kΩ Bass, 10 kΩ Middle, 250 kΩ Treble. See [treble split sensitivity](../sources/AB763_FULL_CONNECTED_TREBLE_SPLIT_SENSITIVITY_R0.1.md). This setting contributes to the response and is not a factory-mandated knob position.
- Detailed evidence: [AB763_FULL_CONNECTED_STATIC_RAIL_AC_DIAGNOSTIC_R0.1.md](../sources/AB763_FULL_CONNECTED_STATIC_RAIL_AC_DIAGNOSTIC_R0.1.md) and [AB763_FULL_CONNECTED_AC_SPEAKER_LOAD_SENSITIVITY_R0.1.md](../sources/AB763_FULL_CONNECTED_AC_SPEAKER_LOAD_SENSITIVITY_R0.1.md).
- No canonical circuit changes were made. The 4 Ω deck is a diagnostic control only.
- **Exact next task:** compare the remaining 4 Ω response with the factory AB763 tone-stack transfer and the OT model boundaries, then assess control-position and speaker-load corners. Preserve canonical R0.6 until a factory-reference discrepancy is demonstrated.


## Treble control correction — 2026-12-03

- Corrected the earlier mistaken “80% treble” interpretation. R0.6 uses 200k upper / 50k lower; for a linear divider this is a 20% wiper-voltage fraction from the signal-side. It is not a physical A-taper knob percentage.
- Equal-resistance 125k/125k sensitivity control completed in run [47030189345 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47030189345). It raises 1 kHz output by ~7.4 dB and 10 kHz by ~7.7 dB in both channels.
- The factory part is 250 kΩ-A; the exact audio-taper position mapping remains OPEN. No canonical setting was changed.
- Evidence: [AB763_FULL_CONNECTED_TREBLE_SPLIT_SENSITIVITY_R0.1.md](../sources/AB763_FULL_CONNECTED_TREBLE_SPLIT_SENSITIVITY_R0.1.md).


## Full-connected tone-stack and OT boundary AC matrix — 2026-12-03

- Eight full-connected NORMAL/VIBRATO diagnostic derivatives completed in [run 47031519415 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031519415), ngspice 45.2, 121 points per deck (10 Hz–100 kHz). Raw evidence: [artifact 15683417845](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031519415/artifacts/15683417845).
- With the same 4 Ω diagnostic load, changing Treble from 200k/50k to 125k/125k changes the measured loaded tone-stack transfer by +7.405 dB at 1 kHz and +7.735 dB at 10 kHz in both channels. The downstream `OUT_HOT/TREBLE_WIPER` transfer remains effectively unchanged. The output change is therefore isolated to the Treble network.
- The 1760W R0.7 (11.46 mH secondary L) proxy is about −0.507 dB at 1 kHz and −0.516 dB at 10 kHz versus the R0.6 1750W proxy. The 1760W R0.8 (9.11 mH) proxy is within +0.006 dB / +0.003 dB at those frequencies. Both differ more at 100 Hz.
- The exact 250 kΩ-A mechanical taper/rotation mapping remains OPEN. Hammond values remain replacement proxies, not original Fender 125A29A measurements.
- No canonical R0.6 deck or component value was changed. The 4 Ω load remains a diagnostic control, not the factory speaker cabinet.
- **Exact next task:** run Bass/Middle/Treble electrical-position corners and speaker-proxy parameter corners using full-connected diagnostic derivatives. Do not label electrical fractions as mechanical knob positions without a verified A-taper curve; preserve canonical R0.6.
- Detailed evidence: [AB763_FULL_CONNECTED_TONE_STACK_OT_BOUNDARY_AC_R0.1.md](AB763_FULL_CONNECTED_TONE_STACK_OT_BOUNDARY_AC_R0.1.md).


## Full-connected control-position and speaker-proxy corners — 2026-12-03

- Sixteen diagnostic-only full-connected NORMAL/VIBRATO decks completed in [run 47031970238 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031970238); raw generated decks, logs, manifest and 121-point data: [artifact 15683129145](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031970238/artifacts/15683129145).
- Treble electrical positions E10/E20/E50/E80/E90 were tested as linear resistor splits. Relative to E20 (R0.6 200k/50k), E10 changes 1–10 kHz output by about −5.82/−5.86 dB; E50 by +7.41/+7.70 dB; E80 by +11.01/+11.84 dB; E90 by +11.89/+12.95 dB in both channels.
- Bass E10/E90 and Middle E10/E90 have small effects in the 1–10 kHz band: Bass <0.01 dB, Middle about ±0.08 dB. Bass has a larger effect only below 25 Hz.
- Speaker Rm 38.8 Ω versus 42.5 Ω per driver changes the full two-speaker proxy response by at most 0.1101 dB (at 125.9 Hz); at 1–10 kHz the change is negligible.
- The 250 kΩ-A mechanical taper mapping and a bounded C12N voice-coil Le interval remain OPEN. Le=0.9 mH was held fixed; no unsupported tolerance was invented.
- No canonical R0.6 deck or component value was changed.
- **Exact next task:** source and close the 250 kΩ-A taper/rotation curve and a traceable voice-coil inductance range. Only then rerun the control/speaker corners with those bounds.
- Detailed evidence: [AB763_FULL_CONNECTED_CONTROL_SPEAKER_CORNERS_R0.1.md](AB763_FULL_CONNECTED_CONTROL_SPEAKER_CORNERS_R0.1.md).
