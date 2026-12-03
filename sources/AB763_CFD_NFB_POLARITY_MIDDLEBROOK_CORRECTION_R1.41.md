# AB763 NFB polarity and Middlebrook correction — R1.41

**Date:** 2026-12-03  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Restore point before this increment:** `restore/AB763-pre-R1.41-tests-and-middlebrook-postprocessor-20261203`  
**Scope:** resolve the NFB polarity conflict between isolated transient tests and the previous R1.39 AC interpretation; establish the NFB-stable TR3 secondary phase candidate and prepare the complete R0.6 integrated reference.

## 1. Critical correction to R1.39

The earlier R1.39 Middlebrook document assigned the two voltages on the wrong sides of the series-injection break. Its stated impedance correction was appropriate, but its Vx/Vy orientation was reversed for this injection point. Consequently, its conclusion that the R0.5 secondary phase was stable is withdrawn.

Middlebrook's voltage-injection method defines (T=v_y/v_x), where (v_x) is the injected voltage on the load/forward side and (v_y) is the response of the dependent generator. The injected source voltage is (v_z=v_x+v_y). Reference: R. D. Middlebrook, *Measurement of loop gain in feedback systems*, 1975, Fig. 1 / Eq. 18: https://www.venableinstruments.com/hubfs/Middlebrook_Measurement%20of%20loop%20gain%20in%20feedback%20systems.pdf

At the AB763 break between the OT speaker output and the NFB divider:
- (V_x=-V(NFB_SRC)), on the feedback-network side;
- (V_y=V(OUT_HOT)), on the amplifier-output side;
- (T_v=V_y/V_x=-V(OUT_HOT)/V(NFB_SRC)).

The old assignment (V_x=V(OUT_HOT)), (V_y=-V(NFB_SRC)) measured the reciprocal ratio and is superseded.

Because the injection-point impedance ratio is small but not zero, use Middlebrook's arbitrary-impedance correction:
[
r=Z_2/Z_1,qquad T_v=(1+r)T+r,qquad T=(T_v-r)/(1+r).
]
Here (Z_2) is the impedance looking backward into the amplifier output plus connected speaker load; (Z_1) is the impedance looking forward into the feedback divider, tail and PI-grid path. The independent measurement deck is `tests/AB763_NFB_INJECTION_IMPEDANCE_R0.7.cir`.

## 2. Functional NFB polarity result

The factory C-FD schematic/layout do not explicitly draw transformer winding dots. Therefore no claim is made that the drawing directly specifies the TR3 winding dot or lead-colour convention. The required functional condition is negative global feedback.

The transient control matrix from completed diagnostic run 2 (GitHub run `47008178292`, commit `19d8532a7a8ba8a18496a768dd2b9f8d80cfe080`) established:
- old R0.5 secondary phase, NFB closed: output RMS 130.416 V; minimum −1317.404 V; maximum +906.830 V;
- same phase, NFB opened: output RMS 0.327451 V;
- opposite secondary phase: output RMS 0.179938 V; minimum −0.244884 V; maximum +0.209675 V;
- old phase with 10 kΩ output grid stoppers: output RMS 128.544 V; minimum −1266.970 V; maximum +882.381 V.

Thus the old R0.5 secondary phase is a positive-feedback/unstable control in this model. The opposite phase is the NFB-stable functional candidate. Increasing grid-stopper resistance does not cure the old phase.

The stable candidate is encoded as:
- `K_OT_PRIMARY = -0.9999`;
- `K_OT_HOT = +0.9997981`;
- `K_OT_COLD = -0.9997981`.

The old R0.5 signs remain preserved as a historical restore point.

## 3. Corrected AC loop-gain results

New AC decks:
- `tests/AB763_NFB_RETURN_RATIO_HAMMOND_1750W_R1.0.cir` — NFB-stable phase;
- `tests/AB763_NFB_RETURN_RATIO_HAMMOND_1750W_WRONG_DOTS_R1.0.cir` — old-phase control.

Post-processing is reproducible with `scripts/analyze_nfb_middlebrook_r1.py`, which combines the raw complex voltage-injection ratio with the measured complex impedance ratio and applies (T=(T_v-r)/(1+r)).

Completed main-branch quick workflow run 131 (GitHub run `47009864140`, commit `1324199b3c18e4f424d319f50a5e499882308787`) produced the R1.0 AC data and passed the reproducible post-processing gate. The corrected results are:

### NFB-stable secondary phase

| Unity crossing | Phase margin |
|---:|---:|
| 125.48 Hz | 75.59° |
| 177.13 Hz | 141.76° |
| 1.236 kHz | 126.96° |
| 535.74 kHz | 52.91° |

- Minimum phase margin: **52.91°**.
- Phase −180° crossing at 12.404 Hz: gain margin **+38.19 dB**.
- Additional −180° crossing at 4.332 MHz: gain margin **+28.87 dB**.

### Wrong-dot control

- Minimum phase margin at the unity crossings: 38.95°.
- Phase −180° crossing at 42.390 kHz: gain margin **−29.49 dB**.

The negative gain margin in the wrong-dot control agrees with its transient runaway. The corrected stable-phase result agrees with the low-amplitude closed-loop transient. The old R1.39 phase/gain margins are withdrawn.

## 4. Integrated R0.6 smoke evidence

The R0.6 smoke and full decks on main preserve the full Normal/Vibrato C-FD signal paths, HT supply, bias, heaters, tremolo, reverb, PI, output quartet, TR3 and two-speaker load. The main R0.6 decks also incorporate the R1.40 HT transformer leakage/regulation refinements. They use the NFB-stable functional TR3 secondary phase; R0.5 remains the opposite-polarity historical restore.

Completed full-smoke workflow run 3 (GitHub run `47008756851`, commit `312c538d53ada447b3b0dd75a3549ef65b1c1d0a`) ran both decks through 1.2 s and completed without timestep failure. Measurement window: 1.00–1.05 s.
- Normal output RMS: 0.158659 V at 10 mV RMS input.
- Vibrato output RMS: 1.24356 V at 10 mV RMS input.
- Heater bus RMS: 6.289 V.
- Output-tube cathode-current model values: V7/V8 ≈34.36 mA each; V9/V10 ≈22.28 mA each (Normal smoke). This indicates a bias-balance adjustment/corner that must be resolved before final acceptance.
- HT/B+ and all measured preamp, PI, reverb and tremolo nodes remained finite through the smoke interval.

This is a 1.2 s functional smoke PASS only. It is not the final 3 s full-resolution run, a clipping/THD validation, or a hardware guarantee.

## 5. R0.6 complete integrated decks and next acceptance gates

Canonical full decks on main:
- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.6_NORMAL.cir`
- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.6_VIBRATO.cir`

These are the current canonical integrated decks. They include the NFB-stable TR3 secondary phase and the R1.40 HT transformer leakage/regulation refinements. The final workflow runs the complete 3.0 s / 10 µs decks.

Full 3.0 s / 10 µs transient validation passed in main-branch run 2 (GitHub run `47009606308`, commit `7b5ad9ce50886e2ab360d32b43fb7b2c90b51b20`). Both Normal and Vibrato decks reached exactly 3.000000 s, produced all measurements and data files, and completed with `ngspice-45.2 done`; no timestep abort or numerical failure. The preceding run 1 failed only because the workflow expected the wrong data filename; the wrapper path was corrected before run 2.

Measured at 2.8–3.0 s:
- Normal output RMS: 0.179864 V; Vibrato output RMS: 1.40332 V (10 mV peak, 1 kHz input; channel controls differ, so do not compare these as equal-gain tests).
- Normal BRAW: 460.262 V; Vibrato BRAW: 459.938 V.
- D rail: 409.133 V Normal; 408.830 V Vibrato.
- Heater bus: 6.2893 V RMS.
- Output-tube cathode current: V7/V8 31.880 mA each, V9/V10 31.591 mA each in Normal; 31.880 mA vs 31.594 mA in Vibrato. Pair mismatch is about 0.29 mA.
- PI plates: 254.85 V / 251.64 V Normal; PI cathode/tail: 96.97 V / 94.95 V; NFB node 0.383 V.
- Tremolo lamp/LDR model is active; average LDR resistance about 1.73 MΩ, range 66.3 kΩ–3.18 MΩ; neon current 0.428 mA RMS.
- Reverb return/tank path is active; tank output RMS 0.000685 V Normal and 0.005896 V Vibrato.

Remaining acceptance gates:
1. Add large-signal grid-current/blocking/recovery and output-power/THD validation; the current CC0 6L6GC model explicitly omits G1 current.
2. Sweep the 1750W OT proxy, speaker load, HT source/leakage and tube corners. The original Fender 125A29A winding impedance/capacitance remain undocumented and must stay bounded engineering assumptions.
3. Validate input-jack loading/normal-contact states and both input sensitivity settings across corners; the full transient pass is not yet a full RF/noise or hardware stability guarantee.

**Status:** The full Normal + Vibrato AB763 integrated model has now completed the 3.0 s transient run in ngspice. NFB polarity and the 1750W replacement proxy are supported by corrected Middlebrook AC analysis and independent transient controls. Reverb, tremolo, HT, bias and heater paths remain active in the integrated run. Remaining work is large-signal model validation, input/jack corner tests, speaker/tank/transformer corners and output-power/THD checks. This is a validated SPICE reference model, not a claim of hardware-ready or bench-measured performance.
