# AB763 V2B C4 V1L PNP temperature-tracking results R0.1

**Date:** 2026-12-03  
**Scope:** isolated C4 Normal V1B load-cell equivalent; diode-connected upper-feed temperature tracking for the PNP current-source base divider  
**CI run:** [47171832333 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47171832333)  
**Evidence artifact:** [15757687883](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47171832333/artifacts/15757687883)  
**Disposition:** V1L all-temperature nominal gate PASS for one candidate; resistor/device corners remain OPEN

## Test definition

- Official Central 2N5088 and 2N5087 models downloaded during CI; model SHA-256 values retained.
- 150 ngspice decks: one- and two-junction diode-connected 2N5088 upper-feed compensation, 25 PNP resistor pairs, and 0/27/50 C.
- PNP base-divider top resistor 27/30/33/36/39 kOhm; PNP emitter resistor 2.2/2.4/2.6/2.8/3.0 kOhm.
- NPN divider retained one diode-connected 2N5088 in its lower return; NPN top resistor 360 kOhm and emitter resistor 515 Ohm.
- Existing PNP collector pull-up 1.30 MOhm and AC shunt 65.1 kOhm retained.
- Reused reference targets: NPN current 1.324780 mA; ZKA 58.1939178 kOhm at 1 kHz.
- Strict gates: current ±1%, PNP/NPN collector-current balance ±1%, NPN VCE >= 0.5 V, PNP VEC >= 1.0 V, and ZKA ±1%.

## Accepted nominal candidate

Exactly one resistor/junction combination passed all three temperatures:

- PNP upper-feed compensation: **one diode-connected 2N5088**
- PNP base-divider top resistor: **39.0 kOhm**
- PNP emitter resistor: **2.80 kOhm**
- NPN base-divider top resistor: **360 kOhm**
- NPN emitter resistor: **515 Ohm**
- PNP collector pull-up: **1.30 MOhm**
- AC shunt: **65.1 kOhm**

| Temperature | NPN Ic | Current error | NPN VCE | PNP VEC | ZKA at 1 kHz | Result |
|---:|---:|---:|---:|---:|---:|---|
| 0 C | 1.32893 mA | +0.3131% | 6.954 V | 1.473 V | 58.328 kOhm | PASS |
| 27 C | 1.33351 mA | +0.6592% | 6.343 V | 2.071 V | 58.231 kOhm | PASS |
| 50 C | 1.33717 mA | +0.9349% | 5.703 V | 2.701 V | 58.134 kOhm | PASS |

Current-balance error was -0.300%, -0.334% and -0.370% respectively. The ZKA error remained within ±0.24%. The strict workflow passed.

Two-junction compensation did not produce an all-temperature passing pair in this grid.

## Engineering interpretation and limits

1. A single upper-feed tracking junction materially stabilizes the PNP load-cell operating point. Unlike V1J/V1K, both transistors remain in their active regions and the 1 kHz incremental impedance stays close to the reference at all three temperatures.
2. The 39 kOhm / 2.80 kOhm PNP pair is a **provisional nominal candidate**, not a production-ready selection. At 50 C the current error is +0.935%, leaving little nominal margin to the ±1% screen.
3. This is still an isolated load-cell fixture. It does not validate independent resistor tolerances, transistor-model spread, connected V2B cascade behaviour, frequency-dependent impedance beyond the sampled screen, or the complete M-030/M-034 boundaries.
4. No factory tube-reference measurements were repeated. No production BOM or connected V2B PASS is claimed.

## Next gate: V1M

Run independent ±1% corners for the six bias/impedance-setting resistors at 0/27/50 C (192 cases total). Require every corner to pass current, PNP/NPN current balance, both transistor headroom and 1 kHz ZKA. Only after that gate should device-parameter spread and connected M-030/M-034 integration be attempted.
