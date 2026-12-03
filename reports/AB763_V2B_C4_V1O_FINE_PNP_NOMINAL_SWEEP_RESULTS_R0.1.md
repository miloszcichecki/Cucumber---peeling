# AB763 V2B C4 V1O fine PNP nominal sweep results R0.1

**Date:** 2026-12-03  
**Scope:** fine nominal sweep around the PNP divider sensitivity identified in V1M  
**CI run:** [47173054014 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47173054014)  
**Evidence artifact:** [15758897916](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47173054014/artifacts/15758897916)  
**Disposition:** 11 nominal resistor pairs pass all temperatures; select 38.6 kOhm / 2.80 kOhm for the next corner test

## Test definition

- 165 ngspice decks: PNP base-feed top resistor 38.0–39.0 kOhm in 0.1 kOhm increments, PNP emitter resistor 2.70/2.75/2.80/2.85/2.90 kOhm, and 0/27/50 C.
- One diode-connected 2N5088 in the PNP upper feed and one in the NPN lower-divider return.
- NPN base-feed 360 kOhm, NPN emitter 515 Ohm, PNP pull-up 1.30 MOhm, AC shunt 65.1 kOhm.
- Strict gates: current ±1%, PNP/NPN collector-current balance ±1%, NPN VCE >=0.5 V, PNP VEC >=1.0 V, and ZKA at 1 kHz ±1%.

## Results

All 165 simulations completed. **11 PNP resistor pairs passed all three nominal temperatures.**

The selected balanced candidate is:

- PNP base-feed top: **38.6 kOhm**
- PNP emitter resistor: **2.80 kOhm**
- NPN base-feed top: 360 kOhm
- NPN emitter resistor: 515 Ohm
- One diode-connected 2N5088 in each of the PNP upper-feed and NPN lower-return compensation positions.

| Temperature | Current error | NPN VCE | PNP VEC | ZKA at 1 kHz | Z error |
|---:|---:|---:|---:|---:|---:|
| 0 C | -0.255% | 4.477 V | 3.980 V | 58.293 kOhm | +0.170% |
| 27 C | +0.083% | 3.878 V | 4.566 V | 58.179 kOhm | -0.026% |
| 50 C | +0.352% | 3.255 V | 5.179 V | 58.069 kOhm | -0.214% |

Current-balance error: -0.446%, -0.480% and -0.514%.

This point gives a more balanced current-error range and useful headroom in both transistors than the original 39 kOhm / 2.80 kOhm candidate. It is still a nominal-only result.

## Next gate: V1P

Use 38.6 kOhm / 2.80 kOhm as the new nominal candidate and rerun all 64 independent ±1% combinations of the same six resistors at 0/27/50 C (192 cases). Do not infer tolerance robustness from this nominal sweep.
