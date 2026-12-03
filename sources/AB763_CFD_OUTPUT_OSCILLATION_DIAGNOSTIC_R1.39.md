# AB763 output-stage oscillation diagnosis — R1.39

Date: 2026-12-03  
Canonical repository: `miloszcichecki/Cucumber---peeling`, branch `main`.

> **SUPERSEDED BY R1.41 FOR NFB POLARITY.** The preliminary R1.39 suspicion that omitted 6L6GC grid current was the primary cause was not confirmed. Controlled closed-loop/open-loop/reversed-secondary tests and corrected Middlebrook analysis show that the old TR3 secondary phase creates positive feedback; the opposite phase is the NFB-stable functional candidate. See `sources/AB763_CFD_NFB_POLARITY_MIDDLEBROOK_CORRECTION_R1.41.md`. The no-grid-current model limitation still matters for large-signal clipping/blocking accuracy, but it does not explain the polarity-dependent runaway observed here.

## Restore point

Before this diagnostic split, the exact main tip was `52379abda51ede9627f62cca7de5bbebab810b50`. A restore branch was created:
`restore/AB763-main-before-oscillation-debug-20261203`.

The earlier R0.5 integrated decks and the R0.1 long transient diagnostic are retained unchanged.

## Evidence from completed run 124

GitHub Actions run 124 (`47006664103`), commit `52379abda51ede9627f62cca7de5bbebab810b50`, completed successfully at the process level. The isolated closed-loop audio/PI/output-stage deck did **not** pass electrically:

- ngspice completed 549,183 transient data rows over 0.25 s.
- Output RMS from 0.20–0.25 s: **100.749 V**.
- Output minimum: **−1,261.645 V** at 0.2302616 s.
- Output maximum: **+985.763 V** at 0.2451124 s.

Those output levels are physically impossible for the intended Twin Reverb output stage. This is a real model-level instability/solver runaway, not a passing transient. The workflow's PASS label only means ngspice returned and the requested measurement completed; it does not mean the circuit is stable.

The full R0.5 NORMAL run 107 stopped at 1.06457297 s with:
`Timestep too small; timestep=1.25e-17; trouble with node v_ht_b#branch`.
The later RMS measures failed because the transient had already aborted. The failure is consistent with the severe instability seen in the isolated output-stage deck; it must not be reported as a successful full amplifier simulation.

## Independent tests that did complete

Run 124's quick AC tests completed:
- TR3 open-circuit ratio test: `Vpri=1.000 V`, `Vsec≈−44.7145 mV`, ratio ≈22.3641:1, `Lpri≈2.499875 H`.
- TR3 short-secondary leakage test: `Lleak≈1.309956 mH`.
- NFB injection impedance ratio `|Z2/Z1|` remains below 0.115 through 10 MHz (at 10 MHz: Z1≈919.70 Ω, Z2≈105.37 Ω, ratio≈0.11457). The chosen voltage-injection method is therefore supported by the impedance criterion over the tested band.
- Hammond 1750W proxy R0.8 AC return ratio has multiple 0 dB crossings. The most restrictive calculated phase margin is about **14.23° at 183.5 Hz**; gain margin is about **29.72 dB at 41.48 kHz**. This is marginal phase margin, but by itself it does not explain the large high-frequency transient output excursions.

The reduced HT rectifier startup tests (BASE, 18 Ω source resistance and 0.2 µs diode transit-time variant) completed. This rules out a simple parser failure in those reduced supply decks, but does not yet validate the full loaded PSU under tube-stage interaction.

## Diagnostic matrix R0.2

Four short transient decks are added without changing the canonical R0.5 amplifier:
1. `AB763_NFB_TRANSIENT_CLOSED_R0.2.cir` — baseline closed-loop.
2. `AB763_NFB_TRANSIENT_OPEN_LOOP_R0.2.cir` — NFB opened at the OT-secondary injection plane.
3. `AB763_NFB_TRANSIENT_REVERSED_DOTS_R0.2.cir` — OT secondary polarity reversed as a loop-sign control.
4. `AB763_NFB_TRANSIENT_GRIDSTOPPER_10K_R0.2.cir` — 10 kΩ individual output-tube grid stoppers as a diagnostic-only damping test (not a proposed factory-value change).

Each runs a 500 µs transient with 50 ns maximum step and measures output RMS/min/max from 100–500 µs. The comparison distinguishes a global-NFB loop problem from an intrinsic output-stage/OT parasitic mode and tests whether the existing 1.5 kΩ grid stoppers adequately damp the model.

## Workflow correction

The quick AC/transformer workflow no longer runs the long transient deck. The transient diagnostics have their own workflow and timeout. Both workflows use `cancel-in-progress: false`, so a new commit cannot silently cancel a still-running diagnostic.

## Status

**NOT PASS / NOT A COMPLETE WORKING AMPLIFIER.** The R0.5 full deck remains blocked by the output-stage transient instability and associated timestep failure. Do not alter the factory circuit topology to force a pass. First compare the four isolated transient cases; then repair the transformer/tube parasitic representation or feedback compensation with documented evidence, rerun AC and transient margins, and only then return to the full loaded power-supply deck.


## 5. R0.2 isolated transient comparison — run 2

GitHub Actions run 2 (`47008178292`), commit `19d8532a7a8ba8a18496a768dd2b9f8d80cfe080`, completed all four 500 µs transient decks. The output RMS/min/max measurements are:

| Case | Output RMS, 100–500 µs | Minimum | Maximum |
|---|---:|---:|---:|
| R0.2 closed NFB, R0.5 dot sense | 130.416 V | −1317.404 V | +906.830 V |
| R0.2 NFB opened at OT secondary | 0.327451 V | +0.016743 V | +0.421109 V |
| R0.2 reversed OT secondary dot sense | 0.179938 V | −0.244884 V | +0.209675 V |
| R0.2 closed NFB, 10 kΩ output grid stoppers | 128.544 V | −1266.970 V | +882.381 V |

This comparison isolates the instability to the **closed NFB path with the R0.5 transformer polarity assignment**. Opening the NFB loop removes the large output excursion. Reversing the secondary dot sense also removes it and reduces output level relative to the open-loop case. Increasing the four output-tube grid stoppers from the factory 1.5 kΩ to a diagnostic 10 kΩ does not materially change the failure.

Therefore the R0.5 assumed relation `OUT_HOT dotted with V9/V10` is rejected as the working NFB polarity for this model. R0.6 is a candidate with the opposite phase: `OUT_HOT dotted with V7/V8`. The C-FD schematic/layout do not explicitly draw transformer polarity dots; this is a functional inference from the requirement that the factory global-NFB loop be negative, not a claim that the drawing marks a dot.

## 6. AC return-ratio status correction

The R0.6/R0.8 AC return-ratio curves do not yet agree with the time-domain polarity comparison. Their previous phase-margin/gain-margin figures must be treated as **unvalidated** until the voltage-injection sign convention and loop-break orientation are reconciled against the transient result. Do not use the former 14.23° / 29.72 dB figures as a stability PASS or as the basis for final compensation.

## 7. R0.6 full integrated smoke candidates

- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.6_NORMAL_SMOKE.cir`
- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.6_VIBRATO_SMOKE.cir`

These change only the TR3 secondary polarity relative to R0.5, preserve the complete factory-reference topology and all other component values, run the complete supply/audio path to 1.2 s, and measure rails, bias, preamp, reverb, tremolo, PI and output in the 1.0–1.05 s window. They are smoke candidates, not yet a full 3 s final validation. Their workflow is separate from quick AC tests and is configured not to cancel in-progress jobs.
