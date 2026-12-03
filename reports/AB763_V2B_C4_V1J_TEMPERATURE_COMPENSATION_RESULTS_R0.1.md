# AB763 V2B C4 V1J temperature-compensation results R0.1

**Date:** 2026-12-03  
**Scope:** isolated C4 Normal V1B load-cell equivalent; diode-connected 2N5088 in the NPN base-divider return  
**CI run:** [47170637924 — FAILURE at strict all-temperature gate](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47170637924)  
**Evidence artifact:** [15757976640](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47170637924/artifacts/15757976640)  
**Disposition:** V1J FAIL; no temperature-compensated resistor candidate accepted

## Test definition

- Official Central 2N5088 and 2N5087 SPICE models downloaded during CI; model SHA-256 values retained in the artifact.
- 21 operating-point/AC decks: seven NPN base-feed values (370–430 kOhm) at 0, 27 and 50 C.
- Diode-connected 2N5088 added in series with the 100 kOhm lower NPN base-divider resistor.
- Existing provisional values retained for local comparison: NPN emitter resistor 515 Ohm, PNP collector pull-up 1.30 MOhm, AC shunt 65.1 kOhm.
- Reused reference targets, without repeating factory-reference measurements: NPN current 1.324780 mA; incremental KA impedance 58.1939178 kOhm at 1 kHz.
- Screening gates: current ±1%, NPN VCE >= 0.5 V, PNP VEC >= 1.0 V, and 1 kHz impedance ±1%.

## Results

All 21 decks completed and the corrected analyzer produced complete CSV/JSON evidence. No RB value passed all three temperatures.

| NPN base-feed RB | Ic range across 0/27/50 C | NPN VCE range | PNP VEC range | ZKA at 1 kHz range | Passing |
|---:|---:|---:|---:|---:|---:|
| 370 kOhm | 1.2286–1.2401 mA | 6.982–7.044 V | 0.281–0.289 V | 3.820–3.823 kOhm | 0/3 |
| 380 kOhm | 1.1336–1.1448 mA | 7.408–7.468 V | 0.246–0.253 V | 3.649–3.660 kOhm | 0/3 |
| 390 kOhm | 1.0428–1.0537 mA | 7.806–7.864 V | 0.222–0.228 V | 3.605–3.614 kOhm | 0/3 |
| 400 kOhm | 0.9559–0.9666 mA | 8.185–8.241 V | 0.202–0.207 V | 3.585–3.592 kOhm | 0/3 |
| 410 kOhm | 0.8726–0.8831 mA | 8.545–8.600 V | 0.184–0.188 V | 3.574–3.580 kOhm | 0/3 |
| 420 kOhm | 0.7928–0.8032 mA | 8.889–8.943 V | 0.167–0.171 V | 3.567–3.572 kOhm | 0/3 |
| 430 kOhm | 0.7164–0.7267 mA | 9.218–9.271 V | 0.152–0.156 V | 3.562–3.567 kOhm | 0/3 |

Overall: **0/21 PASS**.

## Engineering interpretation

1. The diode-connected base-divider return does not deliver the target current over the tested RB range. At 370 kOhm the current is still approximately 6.4–7.3% below target; larger RB values reduce it further.
2. The NPN itself has ample collector headroom, but the PNP high-side load transistor does not. Its VEC is only 0.152–0.289 V, placing it close to saturation.
3. The low measured incremental impedance (3.56–3.82 kOhm, about 93.4–93.9% below the 58.194 kOhm target) is consistent with the PNP load transistor losing active-region headroom. The prior local gate checked NPN VCE but did not check PNP VEC; this is now an explicit gate.
4. The V1J strict analyzer initially had a filename-regex defect. The generator and analyzer were corrected, PNP emitter/collector voltages were added to each deck, and the complete 21-case rerun was performed. The corrected artifact contains parsed CSV and JSON; the final CI failure is the intended electrical gate, not a parser failure.
5. The diode-compensated base divider is rejected as a candidate. Do not freeze any V1J values into the production BOM and do not claim C4 or V2B connected-cascade acceptance.

## Next iteration: V1K

Redesign the PNP high-side load bias before another NPN base-divider refinement. Sweep the PNP base-divider top resistor and emitter resistor as a coordinated pair, while retaining the measured KA operating-point fixture and existing AC test method. Require both transistors to remain in their active regions, NPN current to match 1.324780 mA, and ZKA to match 58.1939178 kOhm at 1 kHz across 0/27/50 C. Only candidates passing all temperatures may proceed to tolerance corners and connected M-030/M-034 V2B integration.
