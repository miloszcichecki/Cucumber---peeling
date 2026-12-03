# AB763 V2B C4 V1K paired PNP-bias sweep results R0.1

**Date:** 2026-12-03  
**Scope:** isolated C4 Normal V1B load-cell equivalent; coordinated PNP base-divider and emitter-resistor sweep  
**CI run:** [47171048979 — FAILURE at strict all-temperature gate](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47171048979)  
**Evidence artifact:** [15758412604](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47171048979/artifacts/15758412604)  
**Disposition:** V1K FAIL; two isolated temperature points pass, but no resistor pair passes all three temperatures

## Test definition

- Official Central 2N5088 and 2N5087 models downloaded during CI; model SHA-256 values retained.
- 75 ngspice decks: 25 coordinated PNP bias pairs at 0, 27 and 50 C.
- PNP base-divider top resistor: 33/36/39/42/45 kOhm; PNP emitter resistor: 2.2/2.4/2.6/2.8/3.0 kOhm.
- NPN divider uses the V1J diode-connected 2N5088 lower-return arrangement, with 360 kOhm top resistor; NPN emitter resistor 515 Ohm.
- Existing AC shunt 65.1 kOhm and 1.30 MOhm collector pull-up retained.
- Reused reference targets: NPN current 1.324780 mA; ZKA 58.1939178 kOhm at 1 kHz.
- Strict gates: NPN current ±1%, PNP/NPN collector-current balance ±1%, NPN VCE >= 0.5 V, PNP VEC >= 1.0 V, and ZKA ±1%.

## Results

All 75 simulations completed and were parsed. Only **2/75 individual temperature cases** passed; no PNP resistor pair passed its complete 0/27/50 C triplet.

The best near-match was PNP base-feed 45 kOhm / emitter 2.8 kOhm:
- 0 C: Ic error +0.252%, PNP VEC 1.747 V, NPN VCE 6.683 V, ZKA 58.279 kOhm — PASS.
- 27 C: Ic error +1.04%, PNP VEC 0.369 V, NPN VCE 8.023 V, ZKA 6.263 kOhm — FAIL.
- 50 C: Ic error +1.47%, PNP VEC 0.354 V, NPN VCE 8.017 V, ZKA 4.213 kOhm — FAIL.

A second isolated pass occurred at 50 C for 33 kOhm / 2.2 kOhm, but at 0 and 27 C the NPN transistor approached saturation (VCE 0.16–0.20 V). This is not a viable candidate.

## Engineering interpretation

1. The paired PNP resistor sweep can produce the correct current, active-region headroom and 1 kHz impedance at an individual temperature, proving that the earlier 3.6 kOhm impedance collapse was not an immutable fixture result.
2. The acceptable operating point moves sharply with temperature. At 45 kOhm / 2.8 kOhm, the 0 C point is close to target, but the PNP VEC collapses at 27/50 C and the measured impedance falls by roughly an order of magnitude.
3. At the opposite corner (33 kOhm / 2.2 kOhm), the PNP retains ample headroom but the NPN approaches saturation at low temperature. The two devices' operating regions are not simultaneously robust with the fixed PNP divider.
4. The V1K result rejects a fixed-resistor-only PNP bias. No production values are frozen; the C4 load cell and complete V2B cascade remain NOT ACCEPTED.

## Next iteration: V1L

Add a temperature-tracking element in the PNP base-divider feed, rather than another fixed-resistor-only matrix. Evaluate one- and two-junction diode-connected 2N5088 compensation in the upper divider leg, with paired base-feed/emitter-resistor tuning. Retain the strict all-temperature current, current-balance, NPN VCE, PNP VEC and ZKA gates. Any passing candidate must then proceed to independent resistor/device corners and connected M-030/M-034 validation.
