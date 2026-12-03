# AB763 12AX7 / 12AT7 AC linearization at measured integrated bias — R0.1

**Date:** 2026-12-03  
**Canonical repository/branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Deck:** `tests/AB763_TRIODES_INTEGRATED_BIAS_AC_R0.1.cir`  
**Workflow run:** [47028651216 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47028651216)  
**ngspice:** 45.2  
**Raw log artifact:** [15683006947](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47028651216/artifacts/15683006947)

## Purpose and boundary

This device-level diagnostic checks the 12AX7 and 12AT7 model derivatives at seven representative electrode-bias conditions extracted from the retained canonical R0.6 NORMAL transient log (2.8–3.0 s). It does not modify either R0.6 integrated deck.

For each operating point, ngspice performs:
1. a DC operating-point solution;
2. a central DC plate-current derivative using a symmetric ±1 mV G1 perturbation;
3. an AC analysis with a normalized 1 V grid perturbation and extraction of real plate-current response at 1 kHz.

The test includes V1A/V2A first-stage representative, V1B/V2B shared-node second-stage representative, V4A recovery, V4B mix driver, V3 paralleled 12AT7 reverb driver (both triodes), and V6 PI hot/cold halves. V5 oscillator/roach driver is intentionally not represented by a static bias point because it is actively oscillating; it remains a separate dynamic-control path.

## Bias conditions and DC-current cross-check

| Stage | Model | Plate | Grid | Cathode | Model DC plate current | Integrated transient mean |
|---|---|---:|---:|---:|---:|---:|
| V1A/V2A first stage | 12AX7 | 270.6300 V | 0 V | 2.077539 V | 1.385055 mA | 1.385026 mA |
| V1B/V2B second stage | 12AX7 | 276.6318 V | 0 V | 2.173813 V | 1.323670 mA | 1.325008 mA |
| V4A recovery | 12AX7 | 276.6270 V | 0 V | 2.17294 V | 1.325073 mA | 1.325056 mA |
| V4B mix driver | 12AX7 | 276.6452 V | 0 V | 2.17294 V | 1.325386 mA | 1.324874 mA |
| V3 reverb driver (both triodes) | 12AT7 ×2 parallel | 440.8058 V | 0 V | 8.721794 V | 3.961450 mA total | 3.964452 mA total |
| V6 PI hot half | 12AT7 | 254.8513 V | 94.94852 V | 96.96954 V | 2.343853 mA | 2.344001 mA |
| V6 PI cold half | 12AT7 | 251.6392 V | 94.86529 V | 96.96954 V | 1.954636 mA | 1.954202 mA |

The current comparisons are consistent with the transient-window means to within approximately 0.1% for these points. They are still time-window averages from a driven transient, not an independently solved quiescent operating point.

## AC versus central DC finite-difference gm

| Stage | (g_m) DC finite difference | (g_m) AC @ 1 kHz | Relative mismatch |
|---|---:|---:|---:|
| V1A/V2A | 1.72215163 mS | 1.722154 mS | 0.0001% |
| V1B/V2B | 1.68359088 mS | 1.683594 mS | 0.0002% |
| V4A | 1.68449883 mS | 1.684502 mS | 0.0002% |
| V4B | 1.68470017 mS | 1.684703 mS | 0.0002% |
| V3 parallel pair | 2.40486505 mS | 2.404868 mS | 0.0001% |
| V6 PI hot | 2.73085345 mS | 2.730859 mS | 0.0002% |
| V6 PI cold | 2.43470546 mS | 2.434711 mS | 0.0002% |

## Acceptance

**PASS — the ngspice AC small-signal derivative matches the central DC finite-difference derivative within the 0.1% acceptance gate at all seven measured 12AX7/12AT7 bias points.**

Together with the 6L6GC measured-bias R0.2 check, this closes the device-model derivative consistency checks for all three tube-model families used in the R0.6 reference.

## Remaining OPEN items

- These are isolated-device fixtures biased from measured complete-reference transient averages. They do not measure the small-signal transfer of the fully connected, loaded AB763.
- V5A/V5B oscillator and optocoupler/LDR dynamic operation are not represented by static DC bias fixtures.
- Frequency-dependent capacitance effects, output conductance, interstage loading, reverb/tremolo feedback, NFB and transformer/speaker interaction still require a connected-system AC analysis.
- The tube models retain their documented limitations, including no G1 grid-current conduction and no heater warm-up/leakage physics.

## Next step

Create a non-invasive AC analysis of the complete connected R0.6 reference around a defensible settled operating condition. Preserve the canonical transient decks and do not claim a complete-reference AC PASS until the loaded response, phase and relevant loop behaviour are measured.
