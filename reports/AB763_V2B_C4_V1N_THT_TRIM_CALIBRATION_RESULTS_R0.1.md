# AB763 V2B C4 V1N THT trim calibration results R0.1

**Date:** 2026-12-03  
**Scope:** two serviceable THT bias trimmers; one fixed setting tested at 0/27/50 C  
**CI run:** [47172604325 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47172604325)  
**Evidence artifact:** [15759123979](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47172604325/artifacts/15759123979)  
**Disposition:** nominal fixed-setting gate PASS for one setting; no demonstrated tolerance-robustness improvement

## Test definition

- Official Central 2N5088 and 2N5087 models downloaded during CI; model hashes retained.
- 363 decks: 11 NPN trimmer settings (0–20 kOhm in 2 kOhm steps), 11 PNP trimmer settings (0–10 kOhm in 1 kOhm steps), each at 0/27/50 C.
- THT trimmer concept: 20 kOhm in series with a 350 kOhm NPN fixed resistor, and 10 kOhm in series with a 36 kOhm PNP fixed resistor.
- Existing one-junction PNP upper-feed and one-junction NPN lower-return temperature tracking retained.
- Same current, current-balance, NPN VCE, PNP VEC and 1 kHz ZKA gates used throughout. The same trimmer settings were used at every temperature; no temperature-specific retuning.

## Results

All 363 simulations completed. Five individual temperature cases passed, but only **one trim pair** passed all three temperatures:

- NPN trim = **10 kOhm**, giving effective NPN base-feed resistance 360 kOhm.
- PNP trim = **3 kOhm**, giving effective PNP base-feed resistance 39 kOhm.

This is exactly the V1L nominal resistor point; the trim search did not identify a better all-temperature setting.

| Temperature | Current error | NPN VCE | PNP VEC | ZKA at 1 kHz | Result |
|---:|---:|---:|---:|---:|---|
| 0 C | +0.3131% | 6.954 V | 1.473 V | 58.328 kOhm | PASS |
| 27 C | +0.6592% | 6.343 V | 2.071 V | 58.231 kOhm | PASS |
| 50 C | +0.9349% | 5.703 V | 2.701 V | 58.134 kOhm | PASS |

Only 2/121 settings passed at 0 C, 1/121 at 27 C and 2/121 at 50 C. The all-temperature intersection is the single original nominal setting.

## Engineering interpretation

1. The two-trimmer arrangement is electrically capable of reproducing the V1L nominal candidate, but it does not create useful calibration latitude in this grid.
2. Since only one setting passes at 27 C and it is the existing nominal point, a simple two-trimmer calibration is not a solution to the V1M independent ±1% corner failure.
3. Do not add these two trim pots to the production design based on V1N. They remain a diagnostic concept only.
4. V1M remains the governing robustness result: 8/192 independent resistor corners pass. V1L/V1N are nominal temperature results, not tolerance-corner acceptance.

## Next gate: V1O

Refine the PNP divider around the sensitivity identified by V1M: the 39 kOhm PNP base-feed resistor's -1% side produced all observed passing corners, while its +1% side produced none. Search a finer nominal range around 38.6–38.8 kOhm with coordinated PNP emitter resistance, then rerun the full independent ±1% resistor/temperature matrix. Do not freeze trim hardware or BOM values until every required corner passes.
