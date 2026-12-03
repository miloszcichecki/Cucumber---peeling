# AB763 output-stage oscillation diagnosis — R1.39

Date: 2026-12-03  
Canonical repository: `miloszcichecki/Cucumber---peeling`, branch `main`.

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
