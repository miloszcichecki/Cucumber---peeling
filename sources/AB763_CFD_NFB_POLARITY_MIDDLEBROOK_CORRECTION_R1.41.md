# AB763 NFB polarity and Middlebrook correction — R1.41

**Date:** 2026-12-03  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Restore point before this increment:** `restore/AB763-before-R1.41-NFB-closure-20261203`  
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

Completed quick workflow run 129 (GitHub run `47008639537`, commit `7b835db5df89bd92a3bcdf7681a1c4b10dea0c26`) produced the R1.0 AC data. The corrected results are:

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

The complete R0.6 smoke decks preserve the full Normal/Vibrato C-FD signal paths, HT supply, bias, heaters, tremolo, reverb, PI, output quartet, TR3 and two-speaker load. They differ from R0.5 in the selected functional TR3 secondary phase.

Completed full-smoke workflow run 3 (GitHub run `47008756851`, commit `312c538d53ada447b3b0dd75a3549ef65b1c1d0a`) ran both decks through 1.2 s and completed without timestep failure. Measurement window: 1.00–1.05 s.
- Normal output RMS: 0.158659 V at 10 mV RMS input.
- Vibrato output RMS: 1.24356 V at 10 mV RMS input.
- Heater bus RMS: 6.289 V.
- Output-tube cathode-current model values: V7/V8 ≈34.36 mA each; V9/V10 ≈22.28 mA each (Normal smoke). This indicates a bias-balance adjustment/corner that must be resolved before final acceptance.
- HT/B+ and all measured preamp, PI, reverb and tremolo nodes remained finite through the smoke interval.

This is a 1.2 s functional smoke PASS only. It is not the final 3 s full-resolution run, a clipping/THD validation, or a hardware guarantee.

## 5. R0.6 complete integrated decks and next acceptance gates

Canonical full decks created from the preserved R0.5 full decks:
- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.6_NORMAL.cir`
- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.6_VIBRATO.cir`

They retain all R0.5 components and model boundaries; only the TR3 secondary phase and revision annotations change. The full integrated workflow is updated to use R0.6, not R0.5, and to retain a restore-safe non-cancelling concurrency policy.

Remaining acceptance gates:
1. Complete both R0.6 integrated 1.6 s diagnostic runs without timestep abort and verify the actual last data time.
2. Run the full 3.0 s / 10 µs transient decks after the 1.6 s diagnostic passes.
3. Correct bias-balance so output-pair currents are within the intended matching band; test the balance-control range and both endpoints.
4. Add large-signal grid-current/blocking/recovery and output-power/THD validation; the current CC0 6L6GC model explicitly omits G1 current.
5. Sweep the 1750W OT proxy, speaker load, HT source/leakage and tube corners. The original Fender 125A29A winding impedance/capacitance remain undocumented and must stay bounded engineering assumptions.

**Status:** NFB polarity and baseline 1750W proxy small-signal stability are now supported by independent AC and transient evidence. The complete Twin Reverb remains under validation; no final hardware-ready PASS is claimed.
