# AB763 TR3 impedance/leakage and NFB injection-plane closure — R1.39



> **SUPERSEDED BY R1.41 — DO NOT USE THE PRIOR PHASE/POLARITY ACCEPTANCE.** The R0.2 closed-loop transient comparison found the opposite result: the deck using the former "factory-dot" signs runs away, while opening NFB or reversing the secondary signs is stable. Consequently the prior designation of normal R0.6 as the stable factory-dot baseline, the reversed-dot "wrong polarity" classification, and all phase-margin/gain-margin conclusions based on those curves are withdrawn pending a corrected AC injection/sign analysis. The measured injection-point impedance data remain useful as a separate impedance check, but do not validate the return-ratio sign or stability conclusion.

**Date:** 2026-12-03  
**Branch:** `main`  
**Restore branch created before this increment:** `restore/AB763-R1.39-TR3-impedance-NFB-Zcheck-20261203`  
**Restore HEAD:** `e872aa2726017588b1695484111252e4191fc1cb`

## 1. Scope and continuity

This increment continues from the transformer impedance and leakage calculations already in progress. It does not restart the factory drawing reconstruction. The cancelled full-run 107 and subsequent quick validation runs were inspected; their results are separated below.

## 2. TR3 1750W proxy — measured ngspice confirmation

Dedicated decks:
- `tests/AB763_TR3_125A29A_OPEN_RATIO_R0.5.cir`
- `tests/AB763_TR3_125A29A_SHORT_LEAKAGE_R0.5.cir`

Executed with ngspice 45.2 in successful quick workflow run 121 (run ID `47004060622`, job `143904239978`, artifact `15672040400`).

### Open-secondary test, 1 kHz

Measured:
- full-primary open-circuit inductance: **2.499875 H** (target 2.50 H);
- primary DCR: **22.800 Ω**;
- secondary open-circuit voltage: 44.7145 mV for 1 V primary;
- measured turns ratio: **22.36410:1**;
- derived impedance ratio: **2000.61:4 Ω**.

### Short-secondary test, 1 kHz

Measured:
- primary-referred short-circuit impedance: 227.682 Ω + j8.2307 Ω;
- primary-referred leakage inductance: **1.309956 mH** (target 1.31 mH);
- secondary DCR in the model: **0.410 Ω**.

These are a numerical confirmation that the R0.5 coupled-inductor network reproduces the selected Hammond 1750W replacement-proxy parameters. They are **not measurements of an original Fender 125A29A unit**. Factory C-FD does not specify those winding values.

## 3. NFB injection-plane impedance condition

Dedicated deck:
- `tests/AB763_NFB_INJECTION_IMPEDANCE_R0.7.cir`

The deck independently calculates:
- (Z_1): impedance looking into the feedback divider, tail and PI grid side;
- (Z_2): impedance looking into the amplifier output side with the speaker load connected;
- (|Z_2/Z_1|): voltage-injection validity ratio.

At 1 kHz:
- (|Z_1|=919.781\,\Omega);
- (|Z_2|=4.6242\,\Omega);
- (|Z_2/Z_1|=0.0050275), or **−45.97 dB**.

Across 20 Hz–20 kHz:
- maximum (|Z_2/Z_1|=0.0075064) at approximately 192 Hz (**−42.49 dB**);
- the output-side impedance remains much smaller than the feedback-side impedance throughout the audio band.

This supports use of the voltage-injection form for this modeled injection plane over 20 Hz–20 kHz. It does not by itself prove closed-loop stability.

Successful quick run 121 includes this deck and its full raw data artifact.

## 4. Canonical and reversed NFB polarity comparison

The current R0.6 Middlebrook decks use the factory C-FD speaker-hot/return convention and the 2k:4 TR3 proxy:
- `tests/AB763_NFB_RETURN_RATIO_R0.6.cir`
- `tests/AB763_NFB_RETURN_RATIO_REVERSED_R0.6.cir`

The raw complex response was post-processed from the successful quick-run artifact. For the canonical factory-dot convention, the negative-real-axis crossing in the 1 Hz–10 MHz sweep occurs at approximately:
- 42.322 kHz;
- real return ratio ≈ **−0.03368**;
- corresponding gain margin ≈ **+29.45 dB**.

For the deliberately reversed secondary polarity:
- negative-real-axis crossing ≈ 11.659 kHz;
- real return ratio ≈ **−96.29**;
- corresponding gain margin ≈ **−39.67 dB**.

This comparison strongly distinguishes the factory-dot candidate from the deliberately reversed case. It is not yet a full stability PASS: the canonical magnitude response has multiple unity-gain crossings (about 125.7 Hz, 176.8 Hz, 1.253 kHz and 532 kHz), so a single conventional phase-margin number would be misleading. A complete Nyquist/pole-count assessment and confirmation of the original 125A29A lead/dot convention remain required.

The 1760W comparison decks R0.7/R0.8 are sensitivity/reference variants only; do not substitute their values for the selected 1750W R0.5 proxy.

## 5. Workflow 107 disposition

Run 107 (`47000455725`) is **cancelled**, not still executing. The job log and the downloaded artifact `15670666167` were inspected. R0.5 NORMAL did not fail at parsing: its transient data were written up to **1.06457297 s** (734,642 rows in each of four output traces), then ngspice stopped with:
`doAnalyses: TRAN: Timestep too small; time = 1.06457, timestep = 1.25e-17: trouble with node "v_ht_b#branch"`.
The later RMS/AVG measurement errors are secondary: the requested 2.8–3.0 s interval was never reached. The workflow's generic "parser/vector/file/matrix error" label was triggered by those downstream `Error: measure ... out of interval` messages and is misleading. R0.5 VIBRATO started but was cancelled before completion. The large artifact was uploaded despite cancellation (artifact `15670666167`).

The later dedicated quick tests completed successfully in run 121. The full integrated NORMAL/VIBRATO decks are not thereby validated. The next fault to isolate is the high-voltage rectifier/transformer transient around the HT-B source branch; do not misdiagnose this as an NFB or TR3 leakage issue.

## 6. Next work — resume point

1. Isolate the R0.5 NORMAL HT rectifier transient timestep collapse at 1.06457 s on `v_ht_b#branch`. First create a reduced HT/rectifier/reservoir/choke deck with the same diode and source models; test damping, reverse-recovery and solver-tolerance changes independently before modifying the canonical full deck.
2. Run a focused, expanded-band NFB Nyquist/pole assessment using the now-validated injection impedance condition. Do not collapse the multiple unity crossings into one PM value.
3. Reconcile the NFB secondary terminal/dot against the factory C-FD drawing and the 125A29A wiring evidence; keep the 1750W replacement phase adaptation explicitly labelled as a proxy.
4. Only then resume the complete integrated NORMAL and VIBRATO model runs, followed by bias/heater/power and large-signal checks.

## 7. Acceptance boundary

**Closed in R1.39:** the 1750W proxy's 1 kHz open inductance, turns/impedance ratio and short-circuit leakage; NFB injection-plane impedance separation over the audio band; successful execution of the dedicated quick decks.

**Still open:** original 125A29A winding data, complete NFB Nyquist/pole-count assessment, full integrated NORMAL/VIBRATO simulation, exact run-107 parser/runtime fault, full startup/power/bias/heater validation, large-signal clipping/blocking/recovery and final hardware-ready acceptance.

No claim is made that the complete Twin Reverb model is yet running or validated.
