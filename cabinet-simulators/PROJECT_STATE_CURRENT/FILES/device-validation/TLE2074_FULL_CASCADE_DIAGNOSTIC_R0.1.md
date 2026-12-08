# TI TLE2074 full-cascade diagnostic R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`

## First full-cascade device-model run

The provenance-verified TI SLOJ114 Level-2 single-channel macro-model passed its isolated inverting-loop smoke test at +/-12 V:
- 1 kHz gain: 0.999993 V/V
- 10 kHz gain: 0.999992 V/V
- 100 kHz gain: 0.999897 V/V

The first 20-instance full Twin/Bassman cascade also completed a 301-point 20 Hz–20 kHz AC analysis without ngspice parser or convergence errors, but it **failed response equivalence**:
- Twin measured 22.650 V/V at 1 kHz versus ideal reference about 1.011 V/V.
- Twin measured 34.216 V/V at 4 kHz versus ideal reference about 1.490 V/V.
- Bassman measured 22.837 V/V at 1 kHz versus ideal reference about 1.011 V/V.

This is not a pass and the TI model is not approved for the full cascade. The large gain discrepancy must not be hidden by widening the acceptance threshold.

## Diagnostic follow-up

The device-level deck has been amended to print DC operating points for key internal nodes and AC magnitudes at intermediate stages. Next:
1. Inspect DC node voltages for output saturation or invalid bias.
2. Compare 1 kHz AC magnitude stage-by-stage (LF buffer, HP2, splitter, inverter, each MFB, summer, LP2).
3. Confirm feedback polarity and the model's five-pin mapping in every stage.
4. Isolate the first stage where the model diverges from the ideal VCVS circuit.
5. Only after resolving the discrepancy run phase/stability and transient/headroom tests.

The isolated smoke-test pass proves only that the model parses and behaves in a simple closed loop; it does not establish suitability for this multi-stage network.
