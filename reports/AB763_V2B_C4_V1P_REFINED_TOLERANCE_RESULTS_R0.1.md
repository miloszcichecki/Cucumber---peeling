# AB763 V2B C4 V1P refined tolerance-corner results R0.1

**Date:** 2026-12-03  
**HEAD tested:** `32e11c5c74501d8d07c2ad65684b3475cd1ba6c3`  
**CI run:** [47173388005 — FAILURE](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47173388005)  
**Evidence artifact:** [15758233691](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47173388005/artifacts/15758233691)  
**Disposition:** V1P rejected as a tolerance-robust candidate; retain 38.6 kOhm / 2.80 kOhm as nominal-only.

## Test definition

- 192 ngspice decks: 64 independent resistor corners at each of 0, 27 and 50 C.
- Six independent +/-1% resistors: NPN base-feed top 360 kOhm, NPN emitter 515 Ohm, PNP base-feed top 38.6 kOhm, PNP emitter 2.80 kOhm, PN1 pull-up 1.30 MOhm, and AC shunt 65.1 kOhm.
- Official Central 2N5088 and 2N5087 models downloaded during CI; model hashes retained in the evidence artifact.
- Strict gates unchanged from V1O: NPN current error +/-1%, PNP/NPN collector-current balance +/-1%, NPN VCE >=0.5 V, PNP VEC >=1.0 V, and ZKA at 1 kHz +/-1% of 58.1939178 kOhm.

## Execution result

All 192 decks were generated and simulated successfully with ngspice 45.2. The strict analyzer ran and produced CSV/JSON evidence. The overall gate failed:

| Temperature | Passing corners | Current error range | NPN VCE range | PNP VEC range | ZKA error range |
|---:|---:|---:|---:|---:|---:|
| 0 C | 0/64 | -2.936 to +1.740% | 0.142–8.286 V | 0.296–8.354 V | -94.933 to +1.199% |
| 27 C | 0/64 | -2.462 to +2.039% | 0.155–8.258 V | 0.304–8.329 V | -94.834 to +1.002% |
| 50 C | 0/64 | -2.049 to +2.268% | 0.165–8.233 V | 0.312–8.310 V | -94.734 to +0.813% |

Across all 192 cases, current-balance error remained between -0.716% and -0.230%, so the balance gate passed every case. The dominant failure is loss of transistor voltage headroom at opposing resistor corners, accompanied by collapse of the measured KA port impedance.

Examples at 27 C:
- Low NPN base-feed / low PNP base-feed / low PNP emitter corner: NPN VCE = 0.173 V and ZKA = 6.320 kOhm.
- High NPN base-feed / low PNP base-feed / low PNP emitter corner: PNP VEC = 0.316 V and ZKA = 3.275 kOhm.

These are real circuit operating-point failures, not missing simulations or parser failures.

## Engineering disposition

1. Do not mark V1P PASS and do not freeze the 38.6 kOhm / 2.80 kOhm pair as production values.
2. The nominal V1O result remains valid only for its tested nominal operating points; it does not imply independent-corner robustness.
3. Preserve C3 and all V1M–V1P evidence unchanged.
4. The next experiment must address the operating-point/headroom sensitivity, not merely tighten the nominal PNP base-feed value. Search coordinated NPN and PNP bias ratios and emitter degeneration, first at nominal temperature triplets, then subject the best candidate(s) to the complete independent +/-1% matrix.
5. Keep the five strict electrical gates unchanged during candidate selection. Do not relax the current, current-balance, headroom, or ZKA limits to obtain a nominal PASS.

## Next gate: V1Q

Build a bounded coordinated nominal search for NPN base-feed/emitter and PNP base-feed/emitter values. Rank candidates by worst-case distance to all five acceptance limits across 0/27/50 C. Only the strongest candidates should proceed to a full independent-corner matrix. No BOM or production freeze until every required corner passes.
