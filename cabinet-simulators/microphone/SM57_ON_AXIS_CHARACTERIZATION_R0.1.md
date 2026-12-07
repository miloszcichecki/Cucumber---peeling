# SHURE SM57 — RESPONSE CHARACTERIZATION AND FIRST ANALOG FIT R0.1

Date: 2026-12-07
Status: source review and preliminary curve fit. Not a validated hardware circuit.

## 1. Authoritative source

Primary source: Shure SM57 User Guide, version 3.6 (2025-A), official Shure PDF:
https://pubs.shure.com/view/guide/SM57/en-US.pdf

Relevant source data:
- Frequency response: 40 Hz–15 kHz.
- Polar pattern: cardioid.
- Dynamic moving-coil transducer.
- Output impedance: 310 Ω.
- Sensitivity: -56.0 dBV/Pa (1.6 mV/Pa) open-circuit at 1 kHz.
- Shure's typical response graph and polar plots are published on guide page 5.
- Shure explicitly notes the bass proximity effect: about +6 to +10 dB below 100 Hz at approximately 6 mm from the source.
- For guitar/bass amplifiers, Shure's guide describes distinct outcomes at 2.5 cm on-axis at cone centre versus 2.5 cm at cone edge, and at larger distances. These are useful qualitative checks, not a measured radial transfer function.

## 2. What is and is not being modelled here

This first fit models only the SM57's published on-axis frequency-response shape. It is not a physical moving-coil microphone model and does not model capsule impedance, sensitivity, self-noise, distortion, proximity, speaker-cone position or off-axis response.

The official published graph is a typical response curve, not a numeric data table. The points below were estimated by visually reading/digitizing the printed graph. They are intentionally labelled approximate and must not be treated as manufacturer-guaranteed values or measurement-grade data.

## 3. Approximate digitized on-axis curve

Reference level is normalized to 0 dB at 1 kHz. Values are approximate readings from Shure's graph, not exact manufacturer data.

| Frequency (Hz) | Approx. relative response (dB) |
|---:|---:|
| 40 | -11.0 |
| 50 | -9.0 |
| 70 | -6.8 |
| 100 | -4.8 |
| 150 | -2.5 |
| 200 | -1.2 |
| 300 | -1.0 |
| 500 | -1.1 |
| 800 | -0.4 |
| 1000 | 0.0 |
| 1500 | +0.6 |
| 2000 | +1.7 |
| 3000 | +3.0 |
| 4000 | +4.7 |
| 5000 | +5.6 |
| 6000 | +6.2 |
| 7000 | +5.0 |
| 8000 | +3.0 |
| 9000 | +4.2 |
| 10000 | +3.1 |
| 12000 | +1.3 |
| 15000 | -4.0 |
| 18000 | -8.0 |

The 18 kHz point is outside the stated 15 kHz response range and is included only to represent the visible graph's high-frequency roll-off. It is not a guaranteed response point.

## 4. Preliminary continuous-time transfer-function fit

A compact 4-section analog target was fitted to the approximate curve:
1. first-order high-pass, corner approximately 129.37 Hz;
2. second-order peaking section centred approximately 5.360 kHz;
3. second-order peaking section centred approximately 10.513 kHz;
4. first-order low-pass, corner approximately 10.000 kHz.

The fit was normalized to 0 dB at 1 kHz. An independent complex-response recalculation gives RMS error **0.46 dB over 40 Hz–15 kHz** (22 in-band points), with maximum absolute error 0.96 dB at 9 kHz. Including the additional 18 kHz point outside the stated response band gives RMS **0.73 dB**. This is a fit statistic against approximate hand-digitized points, not a microphone measurement accuracy claim. Detailed residuals and the analog realization derivation are in `SM57_TRANSFER_FIT_AUDIT_AND_ANALOG_DERIVATION_R0.1.md`.

For a normalized Laplace variable s (rad/s), the fitted stages are:

- HP: H1(s) = s / (s + 812.86779)
- Peak 1: H2(s) = (s² + 58988.4195 s + 1.134305883e9) / (s² + 25257.0328 s + 1.134305883e9)
- Peak 2: H3(s) = (s² + 28201.1191 s + 4.363574754e9) / (s² + 17590.4770 s + 4.363574754e9)
- LP: H4(s) = 1 / (s/62831.8554 + 1)
- Overall normalization gain: 0.96938697

This is a mathematical target for the first SPICE AC check. The two peaking sections must subsequently be translated into practical active analog filter circuits using real op-amp macromodels and ordinary component values. Do not copy these transfer coefficients directly into a production BOM.

## 5. SPICE test status

Companion file: `SM57_ON_AXIS_FIT_XSPICE_R0.1.cir`.

The deck uses ngspice XSPICE `s_xfer` blocks to verify the continuous-time fit. XSPICE support must be enabled in the ngspice build. The deck is a behavioural response target, not a physical op-amp circuit.

- Analytical curve fitting: PASS (Python/SciPy fit, RMS ≈ 0.73 dB to approximate graph points).
- ngspice execution: OPEN (no ngspice binary in the current build environment; run in the user's browser ngspice 47).
- Physical active-filter implementation: OPEN.
- Tolerance/corner analysis: OPEN.
- Listening comparison against an actual SM57 recording: OPEN.

## 6. Next SM57 actions

1. Run the companion XSPICE deck in ngspice 47 and compare its AC result with the included approximate point table.
2. Replace the behavioural sections with practical active-filter stages and validate the actual op-amp model on ±12 V.
3. Check output level, clipping margin, noise, component tolerance spread and stability.
4. Only then add position/off-axis behaviour as a separate card/system; do not bake those controls into this on-axis model.
5. Keep the second microphone channel provisioned on the same microphone-simulation card, but do not populate it for Stage 1.

## 7. Citation / source notes

Shure official guide: https://pubs.shure.com/view/guide/SM57/en-US.pdf
Relevant statements and graph: guide pages 4–5. The 40 Hz–15 kHz range, cardioid pattern, impedance and sensitivity are published specifications. The digitized point table and fitted transfer function are this project's approximations.
