# LS-Cab Mesa MOD — underside add-on and loop-gain screening R0.2

Date: 2026-12-09  
Base checkpoint: `checkpoint/LS-CAB-MESA-MOD-12V-VALIDATED-R0.1`  
Validation run: [48285111064](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48285111064)  
Circuit: 12 V Mesa MOD, C7=1.5 nF, R8=1.8 kΩ, R15=39 kΩ, C29=470 pF unchanged.  
Reference convention: white trace = Mesa; green trace = LS-Cab.

## A. Reversible underside add-on sweeps

All comparisons used the digitized white Mesa trace and the same 13 frequency points from 50 Hz to 20 kHz, normalized at 1 kHz. This 13-point screening metric is not a physical measurement and is not identical to the earlier 15-point report metric.

### 1. Capacitor/resistor bypass across R29

Tested:
- Capacitor alone across R29: 22 pF through 2.2 nF.
- Resistor alone across R29: 100 kΩ through 1 MΩ.
- Additional parallel R+C combinations.
- Series RC branch across R29: 1 kΩ–220 kΩ and 22 pF–1 nF.

Best results:
| Option | 50 Hz–20 kHz RMS error | 5–20 kHz RMS error |
|---|---:|---:|
| Baseline, no add-on | 4.749 dB | 6.510 dB |
| 220 kΩ across R29 | 4.732 dB | 6.478 dB |
| Series 220 kΩ + 470 pF across R29 | 4.734 dB | 6.480 dB |

The improvement is only 0.015–0.017 dB overall. This is below the useful precision of the digitized graph and is not a meaningful audible or engineering improvement. Do not fit these R29 add-ons.

### 2. Series-RC shunt at the output connector

Tested 55 combinations with series resistance 100 Ω–4.7 kΩ and capacitance 470 pF–10 nF, connected in series from the output connector to ground.

Best candidate:
- 150 Ω in series with 4.7 nF from output to ground.
- Total RMS error: 4.701 dB vs 4.749 dB baseline.
- High-band RMS error: 6.420 dB vs 6.510 dB baseline.
- Low/mid RMS error remains about 3.005 dB.

The 0.048 dB overall improvement is also below the precision of the digitized Mesa curve. It mostly changes the extreme top-end roll-off and does not resolve the larger 10–20 kHz shape mismatch. Do not fit this output RC branch as a recommended modification.

### Add-on conclusion

No tested underside R/C add-on provides a robust, meaningful improvement in matching the Mesa reference. The best results are smaller than the uncertainty inherent in reading the white trace from a raster graph. The original three-part MOD remains the preferred candidate; no additional underside parts are recommended at this stage.

## B. TL072 unity-follower loop-gain / phase-margin estimate

A Middlebrook-style series voltage injection was used on a standalone TL072 SLOJ067 unity follower. The estimated return ratio is calculated as T=H/(1-H), where H=Vout/Vtest. The first 0 dB loop-gain crossing is used for phase margin.

The test covers two load resistances (10 kΩ and 47 kΩ), six capacitive loads (0, 100 pF, 1 nF, 10 nF, 100 nF, 1 µF), and two output isolation resistances: 0.001 Ω (effectively direct capacitive loading) and 1 kΩ (the value of LS-Cab R31).

### Key results

| Output series resistance | Capacitive load | Phase margin range (10 kΩ–47 kΩ) |
|---:|---:|---:|
| ~0 Ω | 0 pF | 64.3–64.5° |
| ~0 Ω | 100 pF | 49.3–49.8° |
| ~0 Ω | 1 nF | 16.4–16.8° |
| ~0 Ω | 10 nF | 4.8–4.9° |
| 1 kΩ | 100 pF | 63.0–63.1° |
| 1 kΩ | 1 nF | 66.4° |
| 1 kΩ | 10 nF | 66.8° |
| 1 kΩ | 100 nF | 66.8° |
| 1 kΩ | 1 µF | 66.8° |

Interpretation:
- Direct capacitive loading of the TL072 output can severely reduce the modeled phase margin.
- With 1 kΩ series isolation, matching the LS-Cab output resistor R31, the macro-model retains approximately 63–67° phase margin for loads up to 1 µF.
- This supports retaining R31=1 kΩ; do not bypass it.
- This is a standalone follower/load-stress test of the TI macro-model. It is not a complete six-amplifier in-circuit return-ratio analysis of every LS-Cab stage.

## C. Decision

1. Keep the existing three-part Mesa MOD unchanged: C7=1.5 nF, R8=1.8 kΩ, R15=39 kΩ.
2. Keep C29=470 pF unchanged.
3. Do not add a capacitor/resistor across R29.
4. Do not add the output series-RC shunt; the numerical gain is too small to justify another part and it changes the top-end contour.
5. Retain R31=1 kΩ as output isolation.
6. Before freezing the BOM, still complete full in-circuit stage-by-stage loop-return checks and, ultimately, a physical prototype measurement against a measured Mesa reference. The current Mesa target is a digitized graph, not raw measurement data.
