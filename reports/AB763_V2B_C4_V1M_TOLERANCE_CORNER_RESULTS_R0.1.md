# AB763 V2B C4 V1M resistor-tolerance corner results R0.1

**Date:** 2026-12-03  
**Scope:** V1L one-junction PNP temperature-tracking candidate; independent ±1% corners of six resistors  
**CI run:** [47172083288 — FAILURE at strict every-corner gate](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47172083288)  
**Evidence artifact:** [15759437487](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47172083288/artifacts/15759437487)  
**Disposition:** V1M FAIL; nominal V1L candidate is not robust to independent ±1% resistor corners

## Test definition

- Official Central 2N5088 and 2N5087 SPICE models downloaded during CI; model SHA-256 values retained.
- 192 ngspice cases: all 64 independent ±1% combinations of six resistors at 0, 27 and 50 C.
- Candidate nominal: one diode-connected 2N5088 in the PNP upper feed; PNP base top 39.0 kOhm, PNP emitter 2.80 kOhm; NPN base top 360 kOhm, NPN emitter 515 Ohm; PNP collector pull-up 1.30 MOhm; AC shunt 65.1 kOhm.
- Strict gates retained: NPN current ±1%, PNP/NPN collector-current balance ±1%, NPN VCE >=0.5 V, PNP VEC >=1.0 V, and ZKA at 1 kHz ±1%.

## Results

All 192 simulations completed and were parsed. Only **8/192 corners passed**.

| Temperature | Passing corners | NPN current-error range | NPN VCE range | PNP VEC range | ZKA error range |
|---:|---:|---:|---:|---:|---:|
| 0 C | 4/64 | -2.933% to +2.449% | 0.148–8.287 V | 0.292–8.315 V | -95.037% to +1.109% |
| 27 C | 0/64 | -2.459% to +2.791% | 0.161–8.260 V | 0.300–8.290 V | -94.958% to +1.003% |
| 50 C | 4/64 | -2.043% to +3.032% | 0.171–8.235 V | 0.307–8.271 V | -94.882% to +0.894% |
| **Total** | **8/192** | | | | |

The severe impedance failures correlate with one of the two transistors losing active-region headroom. The nominal V1L point passes at all three temperatures, but independent resistor variation can move the collector node into a near-saturation region.

## Engineering interpretation

1. V1L demonstrates that one upper-feed tracking junction can achieve the required nominal 0/27/50 C operating points.
2. V1M rejects the present fixed-resistor implementation as a production candidate: 8/192 independent ±1% corners pass, and no corner passes at 27 C.
3. The next design should not simply widen the resistor sweep and select a lucky nominal point. Introduce a serviceable THT calibration element in the bias network and evaluate a defined one-time trim procedure, while preserving the temperature-tracking junction.
4. Any trimmer-based solution must be tested with fixed resistor corners and a realistic adjustment range. The adjustment must be set at the nominal calibration temperature and then remain within limits at 0/27/50 C without readjustment.
5. No production BOM values or connected V2B acceptance are claimed.

## Next gate: V1N

Evaluate a THT trim element in the PNP/NPN bias network. Simulate a calibration sweep at 27 C, select settings using only the 27 C current/impedance targets, freeze that setting, then verify the same setting at 0 and 50 C for independent ±1% resistor corners. Keep the two transistor headroom gates and current-balance gate mandatory. Do not use temperature-specific retuning.
