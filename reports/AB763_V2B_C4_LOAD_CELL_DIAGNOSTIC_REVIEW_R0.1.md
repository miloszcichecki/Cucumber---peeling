# AB763 V2B C4 physical load-cell diagnostic review R0.1

**Date:** 2026-12-03  
**Scope:** isolated Normal V1B load-cell equivalent only; not full V2B cascade integration  
**Disposition:** C4 V1F local nominal screening PASS; tolerance and connected acceptance remain OPEN

## Governing reference targets

Reused accepted M-030 / R0.8 values; no factory reference measurements were repeated:

- KA DC bias fixture: 2.172600 V.
- NPN load-cell collector current target: 1.324780 mA.
- Incremental plate-to-cathode impedance target at 1 kHz: 58.1939178 kOhm.
- Screening minimum NPN VCE: 0.5 V.

The isolated fixture uses a DC source only to hold the already-measured KA bias and a 1 mA AC differential current source only for measurement. Neither source is part of the production circuit.

## Execution history

| Iteration | Cases | Result | Finding |
|---|---:|---|---|
| C4 V1B | 15 | 0 PASS | Original coarse RB/RE sweep; parser and model-name regex defects fixed in commit 4376d44 |
| C4 V1C | 99 | 0 PASS | Fine RB/RE sweep; no candidate met current, VCE and Z gates together |
| C4 V1D | 7 | 0 PASS | Increasing PN1 pull-up from 1.0 MOhm to 1.3 MOhm raised Z only to 55.520 kOhm |
| C4 V1E | 7 | 3 PASS | AC shunt R_RP around 65 kOhm reached the 58.194 kOhm target while leaving DC bias unchanged |
| C4 V1F | 3 | 3 PASS | Nearby bias pair improved current error while retaining VCE headroom and the 1 kHz impedance match |
| C4 V1G | 5 | 3 PASS | Emitter-resistor refinement shows 513–515 Ohm passing; 511–512 Ohm approach saturation |
| C4 V1F | 3 | 3 PASS | Nearby bias pair improved current error while retaining VCE headroom and the 1 kHz impedance match |

### V1E measured result

All seven cases used the same DC bias point:
- R_NLOAD_BTOP = 310 kOhm
- R_NLOAD_E = 515 Ohm
- R_PN1_PULLUP = 1.30 MOhm
- VCE = 4.913555 V
- I_C(Q_NLOAD) = 1.312551 mA, error = -0.9231%

| R_RP | ZKA at 1 kHz | Error vs 58.1939 kOhm | Screen |
|---:|---:|---:|---|
| 61.7 kOhm | 55.520 kOhm | -4.5946% | FAIL |
| 63.5 kOhm | 56.972 kOhm | -2.1000% | FAIL |
| 64.9 kOhm | 58.095 kOhm | -0.1701% | PASS |
| 65.0 kOhm | 58.175 kOhm | -0.0325% | PASS |
| 65.1 kOhm | 58.255 kOhm | +0.1049% | PASS |
| 66.5 kOhm | 59.372 kOhm | +2.0248% | FAIL |
| 68.1 kOhm | 60.643 kOhm | +4.2081% | FAIL |

V1E CI run [47167936372 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47167936372), artifact [15755354150](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47167936372/artifacts/15755354150). The strict physical gate passed 3/7 cases.


### V1F combined bias / AC-shunt verification

All three cases used R_NLOAD_BTOP = 309 kOhm, R_NLOAD_E = 515 Ohm and R_PN1_PULLUP = 1.30 MOhm. The measured operating point was unchanged by the AC-shunt variation:

- I_C(Q_NLOAD) = 1.315667 mA, error = -0.6879%.
- NLOAD VCE = 1.577029 V.
- KA = 2.172600 V.

| R_RP | ZKA at 1 kHz | Error vs 58.1939 kOhm | Screen |
|---:|---:|---:|---|
| 64.9 kOhm | 57.98026 kOhm | -0.3671% | PASS |
| 65.0 kOhm | 58.05997 kOhm | -0.2302% | PASS |
| 65.1 kOhm | 58.13966 kOhm | -0.0932% | PASS |

V1F CI run [47168241806 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47168241806), artifact [15757405907](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47168241806/artifacts/15757405907). The strict physical gate passed 3/3 cases. The best nominal match in this small sweep is R_RP = 65.1 kOhm; this is a provisional diagnostic value, not a frozen production BOM selection.


### V1G emitter-resistor refinement

Fixed values: R_NLOAD_BTOP = 309 kOhm, R_PN1_PULLUP = 1.30 MOhm and R_RP = 65.1 kOhm. The emitter sweep shows a clear headroom boundary:

| R_NLOAD_E | I_C error | VCE | ZKA at 1 kHz | Screen |
|---:|---:|---:|---:|---|
| 511 Ohm | -0.5942% | 0.2472 V | 35.500 kOhm | FAIL |
| 512 Ohm | -0.5977% | 0.2955 V | 51.169 kOhm | FAIL |
| 513 Ohm | -0.6218% | 0.6378 V | 58.062 kOhm | PASS |
| 514 Ohm | -0.6547% | 1.1059 V | 58.108 kOhm | PASS |
| 515 Ohm | -0.6879% | 1.5770 V | 58.140 kOhm | PASS |

V1G CI run [47168666814 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47168666814), artifact [15756809188](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47168666814/artifacts/15756809188). The strict physical gate passed 3/5 cases. The 511–512 Ohm values are rejected because VCE is below the 0.5 V screening floor and the impedance collapses.


## Interpretation and limitations

1. C4 V1E demonstrates that the local small-signal impedance target can be met without disturbing the chosen DC bias point: the 100 uF coupling capacitor isolates the R_RP change at DC.
2. 64.9 kOhm is the preferred provisional THT 1% nominal because it is a standard E96 value and measured -0.1701% from the target. 65.0 and 65.1 kOhm also passed this one nominal run.
3. V1F improves current error to -0.6879% and retains 1.577 V VCE. This is a better nominal margin than V1E, but it still requires tolerance and temperature-corner validation.
4. The pass is only a local, nominal, 27 C ngspice screen. It does not establish tolerance-corner robustness, temperature stability, connected loading, frequency-dependent impedance, or full V2B cascade performance.
5. The original C3 candidate remains NOT ACCEPTED. The V2B cascade still needs the complete M-030 interelectrode capacitances and 47 nF / 220 kOhm MIX branch, and the M-034 connected dry-path boundary.
6. No production BOM values are frozen by this review.

## Next gate

V1F passed all three nominal cases. Carry R_NLOAD_BTOP = 309 kOhm, R_NLOAD_E = 515 Ohm, R_PN1_PULLUP = 1.30 MOhm and R_RP = 65.1 kOhm forward only as a provisional diagnostic candidate. Next, run resistor/device/temperature corners and inspect the frequency-dependent impedance. Then integrate the candidate into the connected V2B cascade with the complete M-030 and M-034 boundaries. Do not mark the complete C3/V2B replacement as PASS based on this isolated fixture.
