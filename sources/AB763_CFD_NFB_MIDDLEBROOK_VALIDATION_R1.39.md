# AB763 C-FD NFB polarity and Middlebrook validation — R1.39



> **SUPERSEDED BY R1.41 — DO NOT USE THE PRIOR PHASE/POLARITY ACCEPTANCE.** The R0.2 closed-loop transient comparison found the opposite result: the deck using the former "factory-dot" signs runs away, while opening NFB or reversing the secondary signs is stable. Consequently the prior designation of normal R0.6 as the stable factory-dot baseline, the reversed-dot "wrong polarity" classification, and all phase-margin/gain-margin conclusions based on those curves are withdrawn pending a corrected AC injection/sign analysis. The measured injection-point impedance data remain useful as a separate impedance check, but do not validate the return-ratio sign or stability conclusion.

**Date:** 2026-12-03  
**Scope:** factory TR3 dot polarity, series-injection return ratio, and injection-point impedance validation  
**Status:** baseline proxy PASS; exact factory TR3/load corners remain open

## 1. Primary references and model boundary

- Factory Fender Twin Reverb AB763 C-FD schematic: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
- Factory C-FD chassis layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
- Hammond 1750W replacement-proxy datasheet: https://www.hammfg.com/files/parts/pdf/1750W.pdf
- R. D. Middlebrook, *Measurement of loop gain in feedback systems*, voltage-injection arbitrary-impedance correction (Fig. 13 / Eq. 18): https://www.venableinstruments.com/hubfs/Middlebrook_Measurement%20of%20loop%20gain%20in%20feedback%20systems.pdf#page=15

The factory drawing controls the TR3 polarity and speaker-jack functional nodes. Hammond 1750W is a parameter proxy for the original Fender 125A29A, not proof of the exact factory winding data. The baseline load is the documented two-driver C12N-derived 4-ohm proxy; Oxford/JBL variants remain sensitivity cases.

The factory dot/lead mapping is encoded at the named `OUT_HOT` / `OUT_RETURN` interface in the R0.5/R0.6 decks. This phase adaptation takes precedence over Hammond's default wire-colour dot convention. The R0.6 reversed-secondary deck is retained as a deliberate wrong-polarity control.

## 2. Transformer parameter calibration used by the NFB tests

The 1750W proxy uses:
- full primary inductance: 2.50 H;
- two primary half-windings: 0.625 H each;
- primary-half mutual coefficient: `Kpp=-0.9999`;
- secondary inductance: 5.00 mH;
- secondary DCR: 0.410 ohm;
- primary DCR: 22.8 ohm total, represented as 11.4 ohm per half;
- per-half-to-secondary coupling: `Kps=0.9997981`.

Do not confuse the per-half K coefficient with the effective full-primary-to-secondary coupling (approximately 0.9998231). The latter must not be copied into each half-winding K statement.

Dedicated ngspice 45.2 open/short tests (quick workflow run 117, artifact `15670179337`) report:
- primary open-circuit inductance: 2.499875 H;
- turns ratio: 22.3641:1, consistent with nominal 2k:4 ohm (22.3607:1);
- short-circuit primary leakage: 1.309956 mH, matching the published 1.31 mH target.

## 3. Correct return-ratio method

The canonical factory-dot deck is `tests/AB763_NFB_RETURN_RATIO_R0.6.cir`; the wrong-polarity control is `tests/AB763_NFB_RETURN_RATIO_REVERSED_R0.6.cir`.

The voltage-injection source is inserted in series at the NFB return interface. With the source polarity used in the deck:
- `V_X = V(OUT_HOT)`;
- `V_Y = -V(NFB_SRC)`;
- measured voltage-injection ratio `T_v = V_Y/V_X).

For arbitrary impedance ratio, Middlebrook gives:

`T_v = (1 + Z_2/Z_1) T + Z_2/Z_1`

so the corrected true loop gain is:

`T = (T_v - r)/(1+r)`, where `r=Z_2/Z_1`.

The old expression `-V(OUT_HOT)/V_TEST` is not the return ratio and is withdrawn.

The independent impedance deck `tests/AB763_NFB_INJECTION_IMPEDANCE_R0.7.cir` measures:
- `Z_2`: impedance looking backward into the amplifier output plus connected speaker load;
- `Z_1`: impedance looking forward into the feedback divider, tail path and PI grid branch.

It uses 1 V AC sources and zero-volt voltage-source current sensors, so the impedance is calculated from the measured source current. Quick workflow run 121, artifact `15672040400`, completed successfully.

## 4. Factory-dot baseline results

The corrected true loop gain, using the R0.6 factory-dot voltage-injection data and measured complex `Z_2/Z_1`, gives:

| Unity-gain crossing | Phase margin |
|---:|---:|
| 125.65 Hz | 105.03° |
| 177.39 Hz | 39.12° |
| 1.248 kHz | 53.98° |
| 538.27 kHz | 133.89° |

**Minimum phase margin: approximately 39.1°.**

The corrected phase-180° crossing is approximately 44.71 kHz, with `|T|=-30.97 dB`, giving **gain margin approximately +30.97 dB**.

At the stability-critical crossings, measured impedances are:

| Frequency | `|Z_1|` | `|Z_2|` | `|Z_2/Z_1|` |
|---:|---:|---:|---:|
| 125.65 Hz | 919.83 ohm | 3.03 ohm | 0.00329 |
| 177.39 Hz | 919.81 ohm | 6.67 ohm | 0.00725 |
| 1.248 kHz | 919.78 ohm | 4.53 ohm | 0.00493 |
| 44.71 kHz | 919.83 ohm | 5.87 ohm | 0.00638 |
| 538.27 kHz | 919.87 ohm | 20.45 ohm | 0.02223 |

Thus `Z_2` is substantially smaller than `Z_1` at all reported crossings. The complex correction above is applied rather than assuming the raw voltage-injection ratio is exact. The impedance ratio rises to approximately 0.115 by 10 MHz; do not extend the simple voltage-injection approximation beyond the validated region without a further method.

## 5. Reversed-secondary control

With the secondary polarity deliberately reversed, the corrected return ratio has:
- negative gain margin approximately **−39.65 dB** at 11.67 Hz;
- negative gain margin approximately **−28.88 dB** at 4.38 MHz.

This is the expected positive-feedback control and confirms that the factory-dot orientation is the stable sign in the current PI/output mapping.

## 6. 1760W sensitivity proxies

The separate 1760W sensitivity decks use per-half coupling calibrated with winding DCR and the stated secondary-inductance interpretation:
- R0.7 raw 11.46 mH secondary: `Kps=0.99983549`;
- R0.8 ratio-derived 9.11 mH secondary: `Kps=0.99983617`;
- both use `Kpp=-0.9999`.

Their corrected baseline results are lower-margin than the 1750W proxy:
- R0.7 minimum PM approximately 8.99°, GM approximately +29.17 dB;
- R0.8 minimum PM approximately 14.23°, GM approximately +29.72 dB.

These are alternate replacement-proxy sensitivities, not the factory TR3 result. Their exact impedance-ratio validity should be checked separately before using them as formal corner limits.

## 7. Closure and remaining limits

**Closed for the baseline model:** factory NFB polarity sign; Middlebrook return-ratio extraction; measured injection-point impedance ratio; 1750W proxy turns ratio, primary inductance and short-circuit leakage.

**Still open for final Twin Reverb release:**
1. exact 125A29A winding impedance/capacitance and production spread;
2. speaker-load alternatives and EXT SPKR jack/load corners;
3. reverb transformer/tank transfer and decay validation;
4. output-stage grid-current conduction, clipping and full-power behavior;
5. tube/transformer/passive/HT/bias production and temperature corners;
6. full-resolution transient and audio-band distortion checks.

This is a baseline-model stability PASS for the stated proxy and load, not a hardware guarantee or final overall amplifier PASS.
