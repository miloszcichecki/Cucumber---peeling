# AB763 NFB polarity, Middlebrook return ratio and integrated R0.6 diagnostic — R1.42

**Date:** 2026-12-03  
**Branch:** `work/AB763-R1.41-NFB-corrected-full-integration-20261203`  
**Restore point:** `restore/AB763-R1.42-pre-full3s-20261203` at `971f6d34ff0666a845e170c88c430164ac502576`.

## 1. Corrected Middlebrook injection orientation

The R0.6 return-ratio deck used the reciprocal of the two-node voltage-injection ratio. That is why its AC phase/gain conclusions contradicted the closed-loop transient. The corrected R1.0 deck uses:

- injection source: `V_NFB_INJ OUT_HOT NFB_SRC DC 0 AC 1`;
- `V_X = -V(NFB_SRC)` (feedback-side drive);
- `V_Y = V(OUT_HOT)` (amplifier-side response);
- `T_v = V_Y/V_X`.

With the arbitrary-impedance correction:
[
T = \frac{T_v-r}{1+r},\qquad r=Z_2/Z_1
]
where `Z1` is the impedance looking into the feedback/tail/PI side and `Z2` is the impedance looking into the amplifier output plus connected speaker load.

Canonical R1.0 deck:
- `tests/AB763_NFB_RETURN_RATIO_HAMMOND_1750W_R1.0.cir`

Wrong-polarity control:
- `tests/AB763_NFB_RETURN_RATIO_HAMMOND_1750W_WRONG_DOTS_R1.0.cir`

Both completed in quick workflow run 130 (`47009314518`), artifact `15673975915`, ngspice 45.2.

## 2. Corrected true loop-gain results

The complex injection ratio was corrected with the measured complex `Z2/Z1` from `tests/AB763_NFB_INJECTION_IMPEDANCE_R0.7.cir`.

### R0.6 candidate polarity — Khot=+0.9997981, Kcold=−0.9997981

Four unity-gain crossings:
| Frequency | Phase margin |
|---:|---:|
| 125.50 Hz | 75.62° |
| 177.11 Hz | 141.76° |
| 1.236 kHz | 126.96° |
| 535.61 kHz | 52.92° |

Minimum phase margin: **52.92°**.

Phase −180° crossing: approximately **12.40 Hz**, with `|T|=0.01231`, giving gain margin **+38.19 dB**.

### Wrong-dot control — Khot=−0.9997981, Kcold=+0.9997981

Four unity-gain crossings; the most restrictive phase margin is approximately **38.95°**. The phase −180° crossing is approximately **42.39 kHz**, with `|T|=29.83`, giving gain margin **−29.49 dB**. This is the unstable positive-feedback control.

At the candidate unity crossings, `|Z2/Z1|` remains small:
| Frequency | Z1 | Z2 | |Z2/Z1| |
|---:|---:|---:|---:|
| 125.9 Hz | 919.83 Ω | 3.04 Ω | 0.00331 |
| 177.8 Hz | 919.81 Ω | 6.69 Ω | 0.00727 |
| 1.259 kHz | 919.78 Ω | 4.53 Ω | 0.00492 |
| 541.2 kHz | 919.87 Ω | 20.41 Ω | 0.02219 |

The impedance ratio reaches approximately 0.1146 at 10 MHz; the correction is retained rather than extending a simple voltage-injection approximation beyond the measured band.

## 3. Independent transient polarity control

Run 4 (`47009320219`), artifact `15674390112`, completed the R0.3 transient controls:
| Case | Output RMS, 100–500 µs |
|---|---:|
| Correct R0.6 candidate polarity, NFB closed | 0.179938 V |
| NFB open | 0.327451 V |
| Wrong-dot polarity, NFB closed | 130.416 V |

This agrees with the corrected R1.0 AC return-ratio result: R0.6 candidate polarity provides negative feedback; the opposite dot assignment produces runaway. The 10 kΩ grid-stopper diagnostic also failed to cure the wrong-dot runaway, confirming that the failure was not fixed by changing output grid-stopper values.

## 4. Full integrated R0.6 functional diagnostic

The complete Normal and Vibrato decks use:
- factory C-FD signal topology, both channels, reverb, optical tremolo, PI and 4×6L6GC output stage;
- Hammond 1750W 2k:4 replacement proxy for TR3, with 2.50 H primary, 22.8 Ω primary DCR, 0.410 Ω secondary DCR, 1.31 mH primary-referred leakage;
- 5 mH per-half HT secondary leakage as a bounded engineering surrogate, with 12 Ω per-half source resistance;
- R0.6 candidate secondary phase Khot positive / Kcold negative.

Run 9 (`47009192116`), artifact `15672438851`, completed both temporary 50 µs / 1.6 s diagnostic copies:
| Measurement, 1.4–1.6 s | NORMAL | VIBRATO |
|---|---:|---:|
| A rail | 460.827 V | 460.494 V |
| B rail | 460.007 V | 459.660 V |
| C rail | 447.883 V | 447.545 V |
| D rail | 410.015 V | 409.706 V |
| Bias grid | −52.053 V | −52.053 V |
| Heater RMS | 6.2893 V | 6.2893 V |
| Output RMS | 0.178585 V | 1.38675 V |
| Neon current RMS | 0.8336 mA | 0.8320 mA |

Tremolo model state in the same interval: neon voltage about 55.5 V average; lamp-state 0–0.989; LDR resistance about 47.6 kΩ–2.95 MΩ. The V5 oscillator and optical path are active. This confirms functional integration to 1.6 s, not the final 3 s high-resolution run.

## 5. Factory evidence boundary

The C-FD schematic/layout show the NFB connection but do not draw TR3 winding dots. The R0.6 candidate polarity is therefore a functional inference supported by both corrected AC return-ratio analysis and time-domain transient comparison. It is not a direct factory dot marking. The Hammond 1750W is a replacement parameter proxy, not original 125A29A winding data.

## 6. Acceptance status and next gate

**Closed:** 1750W proxy ratio/inductance/leakage; correct Middlebrook orientation and impedance correction; candidate NFB phase; wrong-dot control; full NORMAL/VIBRATO functional transient to 1.6 s; active tremolo lamp/LDR model.

**Still open:** canonical 10 µs / 3.0 s NORMAL and VIBRATO runs; HT leakage 1/5/10 mH sensitivity; output-load and tube corners; high-resolution audio THD/clipping/blocking/recovery; reverb tank/transformer production spread; heater/bias/tube tolerance corners. No hardware guarantee is implied.
