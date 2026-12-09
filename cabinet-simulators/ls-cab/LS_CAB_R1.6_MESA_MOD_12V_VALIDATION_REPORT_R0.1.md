# LS-Cab Mesa MOD — independent 12 V validation R0.1

Date: 2026-12-09  
Branch: `experiment/ls-cab-spice-twin-method-r0.1`  
GitHub Actions run: [48279790560](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48279790560)  
Artifact: `ls-cab-tl072-r1.6-corrected`  
Circuit: `LS_CAB_TL072_R1.6_MESA_MOD_12V.cir`

## Tested component changes

| RefDes | Original | MOD |
|---|---:|---:|
| C7 | 4.7 nF | 1.5 nF |
| R8 | 6.8 kΩ | 1.8 kΩ |
| R15 | 10 kΩ | 39 kΩ |
| C29 | 470 pF | unchanged |

No topology, PCB, or routing changes. The MOD is limited to these three component value substitutions.

## Test environment

- ngspice 45.2
- TI SLOJ067 TL072 macro-model
- 12 V single supply; VREF ≈ 6 V
- 50% input trim for the MOD test deck
- 1 MΩ nominal output load for the main AC and transient runs
- 400-point AC analysis, 20 Hz–20 kHz
- All six TL072 amplifier sections present in the reconstructed source-topology deck

## Monte Carlo component tolerance test

120 deterministic-seed trials. All 30 fixed resistors varied independently and uniformly by ±1%. Capacitor procurement assumptions: film ±5%, ceramic 470 pF and 100 nF ±10%, 100 µF electrolytics ±20%. These are explicit procurement assumptions, not tolerances specified by the original LS-Cab BOM. The 500 kΩ trimmer was held at 50% for this test.

Normalized response spread (5th–95th percentile):

| Frequency | 5th percentile | Median | 95th percentile |
|---:|---:|---:|---:|
| 50 Hz | -8.38 dB | -7.80 dB | -7.30 dB |
| 100 Hz | +5.55 dB | +6.31 dB | +6.96 dB |
| 150 Hz | +10.88 dB | +11.38 dB | +11.98 dB |
| 200 Hz | +8.40 dB | +8.91 dB | +9.40 dB |
| 500 Hz | +1.59 dB | +1.78 dB | +1.95 dB |
| 1 kHz | 0.00 dB | 0.00 dB | 0.00 dB |
| 2 kHz | -0.02 dB | +0.17 dB | +0.36 dB |
| 3 kHz | +0.58 dB | +0.95 dB | +1.29 dB |
| 5 kHz | +4.05 dB | +5.03 dB | +5.84 dB |
| 7 kHz | +1.35 dB | +3.08 dB | +4.53 dB |
| 10 kHz | -11.78 dB | -10.45 dB | -8.75 dB |
| 15 kHz | -29.97 dB | -28.70 dB | -27.03 dB |
| 20 kHz | -44.54 dB | -43.31 dB | -41.67 dB |

The largest spread is in the upper treble: about 4.7–4.8 dB peak-to-peak at 7–10 kHz under the assumed capacitor tolerances. The main 500 Hz–3 kHz region is substantially tighter. This is a reason to identify the actual capacitor dielectric/series before freezing the BOM; it is not evidence that the nominal MOD itself is unstable.

## Large-signal / clipping check

Transient test: 1 kHz sine, input trim at 50%, 12 V supply. THD was calculated over the settled final 10 ms of a 100 ms run.

| Input amplitude (peak) | Output swing (Vpp) | Output THD | Highest internal-node THD |
|---:|---:|---:|---:|
| 0.5 V | 0.0743 V | 0.057% | 0.075% |
| 1 V | 0.1487 V | 0.057% | 0.075% |
| 2 V | 0.2973 V | 0.057% | 0.075% |
| 8 V | 1.1894 V | 0.057% | 0.075% |
| 16 V | 2.3788 V | 0.057% | 0.075% |
| 32 V | 4.7575 V | 0.057% | 0.075% |
| 40 V | 5.9469 V | 0.057% | 0.075% |
| 48 V | 6.7964 V | 13.621% | 14.619% |
| 56 V | 6.8116 V | 39.126% | 63.061% |
| 64 V | 6.8693 V | 57.529% | 62.750% |

No material compression was detected through 40 V peak at the input in this 1 kHz test. The first tested point showing strong clipping/distortion was 48 V peak; therefore the onset is bracketed between 40 and 48 V peak for this specific signal, trim setting, load, and macro-model. This is far above ordinary passive/active guitar pickup output levels, but the result is a model-based headroom estimate, not a physical measurement.

## Output load checks

Normalized response at the output connector:

| Output load | 50 Hz | 5 kHz | 10 kHz | 20 kHz |
|---|---:|---:|---:|---:|
| 10 kΩ | -8.23 dB | +4.98 dB | -10.35 dB | -43.20 dB |
| 47 kΩ | -7.85 dB | +4.98 dB | -10.36 dB | -43.20 dB |
| 100 kΩ | -7.82 dB | +4.98 dB | -10.36 dB | -43.20 dB |
| 1 MΩ | -7.81 dB | +4.98 dB | -10.36 dB | -43.20 dB |
| 10 MΩ | -7.81 dB | +4.98 dB | -10.36 dB | -43.20 dB |

A 10 kΩ resistive load produces only a small normalized response change relative to 1 MΩ. Adding 100 pF or 1 nF at the output had negligible effect in the reported points. A 10 nF shunt load reduced the top end (about 3.2 dB at 20 kHz), as expected with the 1 kΩ series output resistor.

## Conclusion and remaining gates

**The 12 V MOD passes the current model-based tolerance, ordinary-load, and 1 kHz headroom checks. It is not yet a physically validated final design.**

- The nominal MOD remains the candidate: C7 1.5 nF, R8 1.8 kΩ, R15 39 kΩ; C29 unchanged.
- Under the declared tolerance assumptions, the upper-treble response is more tolerance-sensitive than the midrange.
- 10 kΩ resistive output loading is acceptable in the model; 10 nF shunt capacitance measurably reduces the top end.
- This test does not constitute a formal phase-margin / loop-gain stability proof, and no physical LS-Cab or Mesa unit was measured.
- The Mesa reference remains a digitized raster graph (white trace = Mesa, green trace = LS-Cab), not a raw IR/WAV or laboratory sweep. RMS fit values therefore describe graph-shape matching only.

Do not freeze the purchase BOM until capacitor series/tolerances are selected and a formal loop-stability check plus a physical prototype measurement are completed.
