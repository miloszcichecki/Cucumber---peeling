# AB763 6L6GC AC linearization at measured integrated bias — R0.2

**Date:** 2026-12-03  
**Canonical repository/branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Deck:** `tests/AB763_6L6GC_INTEGRATED_BIAS_AC_R0.2.cir`  
**Workflow run:** [47028351345 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47028351345)  
**ngspice:** 45.2  
**Raw log artifact:** [15681299253](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47028351345/artifacts/15681299253)

## Purpose

This diagnostic takes the four distinct 6L6GC operating conditions from the 2.8–3.0 s measurement windows of the canonical R0.6 NORMAL and VIBRATO integrated runs. It checks the imported 6L6GC model's AC transconductance against a central finite-difference derivative of the same model's DC plate current.

The canonical R0.6 decks and their historical run artifacts are unchanged. This is a separate device-only diagnostic fixture; it is not a substitute for the complete connected amplifier.

## Bias points taken from the integrated R0.6 evidence

| Condition | Plate (V_a) | Screen (V_{g2}) | Control grid (V_{g1}) | Integrated transient mean cathode current |
|---|---:|---:|---:|---:|
| NORMAL hot pair V7/V8 | 459.5304 V | 459.0287 V | −51.99561 V | 31.15348 mA |
| NORMAL cold pair V9/V10 | 459.5329 V | 459.0430 V | −52.12349 V | 30.74147 mA |
| VIBRATO hot pair V7/V8 | 459.1911 V | 458.6556 V | −51.99555 V | 31.87980 mA |
| VIBRATO cold pair V9/V10 | 459.1898 V | 458.6631 V | −52.12279 V | 31.59420 mA |

These are time-window averages from the driven transient, not a separately solved quiescent DC operating point.

## DC model current at the mean voltages

| Condition | Plate current | Screen current | Model total cathode current | Difference from transient mean |
|---|---:|---:|---:|---:|
| NORMAL hot | 30.26348 mA | 0.87161 mA | 31.13509 mA | −0.059% |
| NORMAL cold | 29.88173 mA | 0.84116 mA | 30.72290 mA | −0.060% |
| VIBRATO hot | 30.09722 mA | 0.86032 mA | 30.95754 mA | −2.89% |
| VIBRATO cold | 29.71574 mA | 0.82996 mA | 30.54570 mA | −3.32% |

The larger VIBRATO difference is not automatically a model error: the DC current evaluated at averaged electrode voltages need not equal the time-average current of a nonlinear device under an AC-driven waveform. This difference is retained as a diagnostic observation, not tuned away.

## AC versus central DC finite-difference gm

The DC derivative uses a symmetric ±1 mV G1 perturbation around each measured mean grid voltage. The AC analysis uses a 1 V normalized AC grid source and extracts the real plate-current response at 1 kHz.

| Condition | (g_m) from DC finite difference | (g_m) from AC @ 1 kHz | Relative mismatch |
|---|---:|---:|---:|
| NORMAL hot | 3.04855555 mS | 3.048556 mS | <0.001% |
| NORMAL cold | 3.02087503 mS | 3.020876 mS | <0.001% |
| VIBRATO hot | 3.03793854 mS | 3.037939 mS | <0.001% |
| VIBRATO cold | 3.01022172 mS | 3.010222 mS | <0.001% |

## Acceptance

**PASS — the ngspice AC small-signal derivative matches the central DC finite-difference derivative within the 0.1% gate at all four measured 6L6GC bias points.**

This establishes numerical AC linearization consistency for the 6L6GC behavioural model at these four measured electrode conditions.

## Remaining OPEN items

- The result is still an isolated-device check, not an in-situ AC linearization of the fully loaded output stage.
- AC gm is checked at 1 kHz; frequency-dependent capacitance effects, output conductance, full output-stage loading, transformer feedback and load interaction still need a connected-system AC fixture.
- NORMAL and VIBRATO transient current means differ as listed above. A quiescent operating-point fixture must be distinguished from transient time averages.
- The model still omits G1 grid-current conduction and remains limited for large-signal clipping/blocking claims.
- The 12AX7 and 12AT7 models have passed their documented calibration-anchor DC/AC checks (R0.1), but their measured in-amplifier bias conditions still need equivalent derivative checks.

## Next step

Build the equivalent measured-bias DC/AC derivative checks for the 12AX7/7025 and 12AT7 sections using actual R0.6 node measurements, then construct the complete connected in-situ AC fixture without changing the canonical integrated decks.
