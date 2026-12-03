> **SUPERSEDED FOR CURRENT FACTORY-REFERENCE RESPONSE (2026-12-03).** This R0.6 matrix used the earlier simplified-to-ground tone-stack representation. Its numerical output/tone-stack results are not accepted as R0.7 factory-reference response. Use [R0.7 validation](AB763_R0.7_FACTORY_REFERENCE_VALIDATION_R0.1.md) and the R0.2 fixed-switch AC fixtures instead. Keep this report as historical diagnostic evidence only.

# AB763 full-connected tone-stack and OT boundary AC matrix — R0.1

**Date:** 2026-12-03  
**Canonical repository/branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Workflow run:** [47031519415 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031519415)  
**Raw artifact:** [15683417845](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47031519415/artifacts/15683417845)  
**ngspice:** 45.2  
**Diagnostic commit:** `9ee67505d81970c9536c0c57cfc97ce356e3c3e1`

## Purpose and method

This matrix continues the R0.6 complete-connected static-rail AC investigation. It separates the contribution of the factory three-control tone stack from the downstream amplifier/OT response and bounds the response sensitivity to two documented Hammond replacement-transformer parameter sets.

Eight diagnostic derivatives were run: NORMAL and VIBRATO for each of:
- R0.6 Hammond 1750W proxy, current R0.6 Treble split 200 kΩ upper / 50 kΩ lower;
- same 1750W proxy with equal Treble split 125 kΩ / 125 kΩ;
- Hammond 1760W R0.7 secondary-inductance interpretation, 11.46 mH;
- Hammond 1760W R0.8 ratio-consistent secondary-inductance interpretation, 9.11 mH.

All decks retain the connected R0.6 audio paths, reverb/tremolo networks, PI, 6L6GC quartet, NFB, static-rail supply fixture and output stage. A constant 4 Ω resistor is used only as a diagnostic load to remove the C12N proxy's frequency-dependent impedance. Each sweep contains 121 points from 10 Hz to 100 kHz, with a normalized 1 V AC channel input.

The tone-stack transfer was measured directly as `VTRW/PV1` or `NTRW/PN1` (treble-wiper voltage relative to the first-stage plate). The downstream transfer was measured as `OUT_HOT/TREBLE_WIPER`. This partitions the total response without disconnecting the circuit.

## Full-connected output results

Output is dBV for a normalized 1 V AC input. The peak is the maximum of the exported 121-point sweep.

| Channel / OT / control | 1 kHz | 10 kHz | 1–10 kHz rise | Broad peak |
|---|---:|---:|---:|---:|
| NORMAL — 1750W R0.6, 200/50 | 31.663 | 38.110 | +6.447 dB | 5.843 kHz / 38.716 dBV |
| NORMAL — 1750W R0.6, 125/125 | 39.070 | 45.809 | +6.738 dB | 6.310 kHz / 46.383 dBV |
| NORMAL — 1760W R0.7, 200/50 | 31.156 | 37.594 | +6.438 dB | 5.843 kHz / 38.205 dBV |
| NORMAL — 1760W R0.8, 200/50 | 31.669 | 38.113 | +6.444 dB | 5.843 kHz / 38.719 dBV |
| VIBRATO — 1750W R0.6, 200/50 | 50.251 | 60.072 | +9.821 dB | 7.356 kHz / 60.626 dBV |
| VIBRATO — 1750W R0.6, 125/125 | 57.659 | 67.770 | +10.111 dB | 7.356 kHz / 68.309 dBV |
| VIBRATO — 1760W R0.7, 200/50 | 49.744 | 59.556 | +9.812 dB | 7.356 kHz / 60.113 dBV |
| VIBRATO — 1760W R0.8, 200/50 | 50.257 | 60.074 | +9.817 dB | 7.356 kHz / 60.629 dBV |

All eight operating points converged and all eight AC sweeps completed with 121 rows. The workflow's automated checks passed.

## Tone-stack / downstream separation

Measured transfer values are dB.

| Channel / Treble split | Tone stack at 1 kHz | Tone stack at 10 kHz | Downstream at 1 kHz | Downstream at 10 kHz |
|---|---:|---:|---:|---:|
| NORMAL — 200/50 | −23.191 | −14.613 | +21.647 | +20.729 |
| NORMAL — 125/125 | −15.786 | −6.877 | +21.645 | +20.729 |
| VIBRATO — 200/50 | −23.192 | −14.614 | +40.236 | +42.691 |
| VIBRATO — 125/125 | −15.786 | −6.879 | +40.236 | +42.691 |

The equal-resistance Treble split changes the loaded tone-stack transfer by approximately **+7.405 dB at 1 kHz** and **+7.735 dB at 10 kHz** in both channels. The measured downstream transfer is effectively unchanged at those frequencies. The full-output changes (+7.407 dB at 1 kHz and +7.698 dB at 10 kHz) are therefore attributable to the tone-stack split in this fixture, not to an unexplained gain change in the OT/output stages.

This validates the electrical sensitivity of the current resistor split. It does **not** map either split to a mechanical knob angle: the factory control is 250 kΩ-A and its exact taper/rotation mapping remains OPEN.

## OT replacement-proxy boundary

Compared with the R0.6 Hammond 1750W proxy at the same 200/50 Treble split and 4 Ω control load:

- Hammond 1760W R0.7 (11.46 mH secondary L) changes output by approximately **−0.507 dB at 1 kHz** and **−0.516 dB at 10 kHz** in both channels; at 100 Hz it is about +0.521 dB.
- Hammond 1760W R0.8 (9.11 mH secondary L) changes output by approximately **+0.006 dB at 1 kHz** and **+0.003 dB at 10 kHz**; at 100 Hz it is about +1.095 dB.

The two 1760W interpretations therefore produce a small midband difference in this closed-loop AC fixture, while their low-frequency behaviour differs more. These are bounded replacement-proxy sensitivities only. They are not measurements of an original Fender 125A29A.

## Interpretation and acceptance boundary

**PASS — diagnostic execution:** all eight full-connected static-rail AC derivatives converged and completed the 121-point sweeps in ngspice 45.2.

**PASS — tone-stack attribution:** the 125/125 versus 200/50 comparison isolates the approximately 7.4–7.7 dB change to the loaded Treble network; the measured downstream transfer remains unchanged.

**OPEN — complete-reference frequency-response acceptance:** the 4 Ω resistor is a diagnostic control, not the factory two-speaker cabinet. The speaker proxy, factory speaker variant and control-position corners still affect the final response.

**OPEN — mechanical control mapping:** the 250 kΩ-A taper curve/rotation mapping has not been validated. Do not equate 125/125 with a physical 50% knob position.

**OPEN — OT/hardware fidelity:** Hammond 1750W and 1760W values are replacement specifications, not original 125A29A winding measurements. These AC comparisons do not prove transient stability, rated power, clipping behaviour or original-transformer equivalence. The existing R0.6 Middlebrook result remains the NFB stability evidence for the canonical 1750W proxy; no new Middlebrook or transient acceptance is claimed for the 1760W variants.

The canonical R0.6 decks were not modified. All eight files are diagnostic derivatives only.

## Next step

Run realistic Bass/Middle/Treble electrical-position corners and speaker-proxy parameter corners against the same full-connected 4 Ω control fixture. Keep electrical resistor fractions distinct from mechanical A-taper positions. Preserve canonical R0.6 until a factory-reference discrepancy is demonstrated.
