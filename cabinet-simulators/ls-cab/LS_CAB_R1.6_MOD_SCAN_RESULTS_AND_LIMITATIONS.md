# LS-Cab R1.6 — results of one-part and combo modification scans

Date: 2026-12-09
Branch: `experiment/ls-cab-spice-twin-method-r0.1`
Source deck: `LS_CAB_TL072_R1.6.cir`
Engine: ngspice 45.2, TI SLOJ067 TL072 macro-model

## Scope and limitations

The comparison target is the white Mesa 4x12 V30 response digitized from the LS-Cab author's build document, not a verified measurement of a named Mesa cabinet SKU. The source microphone, axis, distance, room, measurement chain and exact cabinet/speaker production revision are unknown. This is therefore a comparison against the published graph only, not proof of acoustic identity or listening equivalence.

The scan is a small-signal AC simulation of the R1.6 9 V netlist. The 15 digitized graph points are evaluated after normalizing each curve at 1 kHz. The high-band score uses the available graph points from 5 to 20 kHz; low-band guard uses 50 Hz to 5 kHz. Candidate values are exploratory, not approved BOM changes.

## Reproducible baseline metrics

- LS-Cab green graph error, 50 Hz–5 kHz: 3.140 dB RMS.
- Mesa white graph error, 50 Hz–5 kHz: 3.860 dB RMS.
- LS-Cab green graph error, 5–20 kHz: 22.939 dB RMS.
- Mesa white graph error, 5–20 kHz: 19.292 dB RMS.

The baseline mismatch is concentrated in the upper range. At the digitized points, R1.6 is approximately 19.4 dB below the Mesa graph at 7 kHz, 25.9 dB below at 10 kHz, and 27.6 dB below at 15 kHz. At 20 kHz the mismatch narrows to about 4.1 dB. This shape should not be over-interpreted because it is a comparison of a simulated electrical transfer curve with an undocumented microphone-dependent cabinet measurement.

## Single-component scan

Best single-component Mesa-target candidate while keeping 50 Hz–5 kHz error within +0.5 dB of baseline:

- R4: 22 kΩ -> 5.5 kΩ in the coarse scan (practical E24 value: 5.6 kΩ).
- Mesa high-band RMS improves from 19.292 dB to 13.51 dB.
- Mesa low-band RMS changes from 3.860 dB to 3.27 dB.

This is a meaningful first result, but not sufficient on its own.

## Pair/triple scan

Best three-part candidate in the tested grid for the Mesa target:

- C7: 4.7 nF -> 1.5 nF
- R15: 10 kΩ -> 39 kΩ
- R8: 6.8 kΩ -> 1.8 kΩ

All are standard through-hole values. Simulated scores:

| Metric | Baseline R1.6 | Candidate |
|---|---:|---:|
| Mesa graph, 50 Hz–5 kHz | 3.860 dB | 3.015 dB |
| Mesa graph, 5–20 kHz | 19.292 dB | 6.422 dB |
| Green LS-Cab graph, 50 Hz–5 kHz | 3.140 dB | 1.462 dB |
| Green LS-Cab graph, 5–20 kHz | 22.939 dB | 6.157 dB |

A nearby alternative, C7=1.2 nF / R15=39 kΩ / R8=1.8 kΩ, scores 6.473 dB against the Mesa high band and 3.015 dB against its low band. The 1.5 nF candidate ranks marginally better for the Mesa high-band score.

## Interpretation

The scan suggests that the high-frequency mismatch is not fixed by changing only the output load or the trimmer. A three-component retune can substantially reduce the graph error without worsening the 50 Hz–5 kHz band. The strongest candidate is C7/R15/R8, not the previously discussed R4-only modification.

However:
1. This is still a model-based candidate, not an acoustic validation.
2. The combination scan currently evaluates the 9 V R1.6 deck only.
3. No transient clipping/headroom, noise, stability, tolerance Monte Carlo of the modified combination, or listening A/B has yet been validated.
4. The source graph itself has undocumented measurement conditions.
5. The R1.6 reference netlist and original BOM remain unchanged.

## Recommended next validation

Before making a physical mod recommendation:
1. Repeat the candidate scan with the 12 V deck.
2. Run tolerance Monte Carlo on the selected three-part combination.
3. Inspect the function and node voltages around C7, R15 and R8 to ensure the result is not an artifact of an unintended model connection.
4. Export normalized response curves and frequency-by-frequency residuals.
5. Only then create a separate Mesa-MOD netlist and BOM delta. Do not overwrite R1.6 original.
