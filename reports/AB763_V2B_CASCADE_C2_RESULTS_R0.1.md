# AB763 V2B discrete cascade C2 — official-model run review R0.1

**Corrected workflow:** [47162954458 — SUCCESS](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47162954458)  
**Corrected artifact:** [15754356842](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47162954458/artifacts/15754356842)  
**Earlier diagnostic run:** 47162299313 (its 1 V AC / DC 0 Zout fixture was withdrawn because it clamped the output node's DC bias).  
**Simulator:** ngspice 45.2  
**Disposition:** EXECUTION PASS; CANDIDATE NOT YET ACCEPTED

## Reused factory targets

No tube-reference measurements were repeated. The candidate uses the accepted V2A C2/TMB output levels and the existing V2B two-port data:
- 100 mVpk guitar-equivalent: GV2 = 3.8882 mVpk; PV2 target = 1.05772 Vpk.
- 250 mVpk guitar-equivalent: GV2 = 9.6977 mVpk; PV2 target = 2.63916 Vpk.
- Loaded gain target at 1 kHz: 271.9 V/V.
- Zin at 1 kHz: 824.629 kΩ / −32.94°.
- Zout at 1 kHz: 36.622 kΩ / −3.54°.
- Additional original Zout targets: 37.270 kΩ / −4.10° at 100 Hz and 28.967 kΩ / −18.05° at 10 kHz.

## C2 measured results

| Measurement | C2 result | Target | Difference |
|---|---:|---:|---:|
| Loaded gain, 1 kHz | 297.1249 V/V | 271.9 V/V | +9.28% |
| Gain phase, 1 kHz | +179.485° | Inverting | Correct polarity |
| Zin magnitude, 1 kHz | 824.662 kΩ | 824.629 kΩ | +0.004% |
| Zin phase, 1 kHz | −33.654° | −32.94° | −0.714° |
| Zout magnitude, 100 Hz | 36.503 kΩ | 37.270 kΩ | −2.06% |
| Zout magnitude, 1 kHz | 36.503 kΩ | 36.622 kΩ | −0.32% |
| Zout phase, 1 kHz | −0.0817° | −3.54° | +3.46° |
| Zout magnitude, 10 kHz | 36.497 kΩ | 28.967 kΩ | +26.0% |

| Transient case | PV2 fundamental | Target | H2–H10 THD |
|---|---:|---:|---:|
| 100 mVpk guitar-equivalent | 1.15524 Vpk | 1.05772 Vpk | 0.02304% |
| 250 mVpk guitar-equivalent | 2.88078 Vpk | 2.63916 Vpk | 0.05969% |

The corrected Zout fixture injects 1 mA AC with DC=0 after removing the downstream load, preserving the transistor DC operating point. The corrected run confirms 36.50472 kΩ at 1 kHz and −0.0795° phase. The 10 kΩ V2B2 collector resistor substantially corrected C1's excessive gain. C2 remains about 9.3% high, consistently at both signal levels. Output impedance magnitude is close at 1 kHz but its frequency dependence and phase do not yet match the tube reference, especially at 10 kHz.

## DC operating point and shared KA

| Quantity | C2 |
|---|---:|
| Shared KA | 2.148968 V |
| Normal-load PNP/NPN current | 1.161233 mA |
| V2B1 collector current | 1.452689 mA |
| V2B2 collector current | 0.923017 mA |
| V2B3 collector current | 0.374343 mA |
| PN1 (load-cell shared collector) | 3.418266 V |
| NLOAD emitter | 3.314603 V |
| NLOAD VCE | 0.103663 V |

The original R0.8 settled reference has KA=2.1726 V and V1B/V2B plate currents approximately 1.32478 mA each. C2 therefore misses the shared-node DC target by −23.6 mV, its physical Normal-load current is about 12.3% low, and its V2B1 current is about 9.7% high. More importantly, QNLOAD is near saturation at only 0.104 V VCE. The load cell is not yet a valid active-region implementation.

## C3 design response

C3 is a targeted bias/gain iteration, not a topology acceptance:
- R_PLOAD_E: 4.47 kΩ → 3.95 kΩ to raise the PNP/NPN load current toward the existing 1.32478 mA reference.
- R_NLOAD_BTOP: 249 kΩ → 230 kΩ to raise the NPN sink base bias and preserve the required emitter current at the reference KA voltage.
- Add 1 MΩ pull-up from VP to PN1 to establish collector headroom and move QNLOAD out of saturation; this is a physical resistor.
- R_V2B1_E: 1.2 kΩ → 1.3 kΩ to bring V2B1 current and total KA current back toward the measured 1.32478 mA / 2.1726 V reference.
- R_V2B2_C: 10 kΩ → 9.15 kΩ as a first-order reduction from 297.1 V/V toward 271.9 V/V.
- A separate KA-load test fixture holds KA at the already measured 2.1726 V reference and measures the load-cell differential impedance. The voltage source is test instrumentation only, not a production element.

The complete M-030 physical load network (interelectrode capacitances and 47 nF / 220 kΩ MIX branch) and the full M-034 connected dry/reverb boundary remain required before full integration. No original reference measurements are repeated.

**No C2 or C3 circuit PASS is claimed by this report.**
