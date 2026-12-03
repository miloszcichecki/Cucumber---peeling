# AB763 C-FD HT rectifier transient convergence correction — R1.40

**Date:** 2026-12-03  
**Scope:** HT secondary source impedance, rectifier commutation, and truthful transient-run acceptance  
**Status:** 50 us / 1.6 s NORMAL and VIBRATO functional diagnostic PASS; 10 us / 3.0 s full-length validation pending

## 1. Observed failure

The first R0.5 full-path transient run did not complete its requested 3.0 s interval. The Normal deck stopped at approximately 1.174449 s with ngspice reporting:

`Timestep too small; time = 1.174449, timestep = 2.5e-17, trouble with node v_ht_a#branch`

The Vibrato deck also terminated before reaching the requested end time. The previous workflow incorrectly treated the run as successful because it only searched for parser errors and a generic data-row marker; it did not reject a timestep abort or verify the final simulation time. Its earlier PASS status is withdrawn.

## 2. Model correction

The HT secondary sources previously used a 12 ohm winding-resistance surrogate but no explicit series leakage inductance. Both 340-0-340 V secondary half-source branches now include:

- `L_HT_A_LEAK = 5 mH` in series with the A half-winding;
- `L_HT_B_LEAK = 5 mH` in series with the B half-winding;
- the existing 12 ohm series winding-resistance surrogate remains.

The 5 mH values are bounded engineering surrogates for omitted transformer leakage, not factory-documented component values. At 50 Hz their reactance is approximately 1.57 ohm per half, small relative to the 12 ohm DCR surrogate, while limiting abrupt rectifier charging-current commutation. Sweep this parameter after the first stable run; do not promote it to a factory fact.

## 3. Workflow correction

The dedicated full-integrated workflow now runs a temporary diagnostic copy at 50 us maximum step for 1.6 s. The canonical R0.5 circuit decks remain at 10 us / 3.0 s.

The diagnostic step is suitable for:
- DC rail and bias settling;
- 1 kHz output RMS;
- 50/100 Hz supply ripple;
- the approximately 4 Hz tremolo envelope and oscillator frequency.

It is not a high-resolution THD or clipping measurement. A later high-resolution audio transient is still required.

Measurement windows formerly at 2.8–3.0 s are shifted to 1.4–1.6 s in the temporary diagnostic copies. The workflow now fails if:
- ngspice reports a timestep-too-small or transient-abort condition;
- a measurement is outside the simulated interval;
- the expected completion marker is absent;
- the generated R0.5 transient data does not reach at least 1.599 s.

This prevents another false PASS on a partially simulated waveform.

## 4. Acceptance gate

The correction is not considered validated until both Normal and Vibrato decks reach 1.6 s, produce their R0.5 data files, and pass the new end-time/error checks. The 5 mH HT leakage surrogate must then be swept (at least 1, 5 and 10 mH) to ensure the result is not an artefact of one assumed value.



## 5. R0.6 functional diagnostic result — run 9

The R0.6 full integrated diagnostic workflow completed successfully in GitHub Actions run 9 (`47009192116`), commit `d4bd29065a885efedb72cbde9685136cbdef8ff2`, artifact `15672438851`.

Both NORMAL and VIBRATO temporary diagnostic copies reached **1.600 s** without timestep-too-small, parser, or measurement-window errors:
- NORMAL: 33,387 transient rows;
- VIBRATO: 33,411 transient rows.

Measured over 1.4–1.6 s:
- NORMAL: A=460.827 V, B=460.007 V, C=447.883 V, D=410.015 V; bias grid=−52.053 V; heater=6.2893 V RMS; output=0.178585 V RMS.
- VIBRATO: A=460.494 V, B=459.660 V, C=447.545 V, D=409.706 V; bias grid=−52.053 V; heater=6.2893 V RMS; output=1.38675 V RMS.
- Both runs: neon lamp voltage≈55.5 V average; neon current≈0.833 mA RMS; lamp state spans approximately 0–0.989; LDR resistance spans approximately 47.6 kΩ–2.95 MΩ.

The result confirms that the 5 mH/half-winding HT leakage surrogate removes the previous full-path timestep collapse through 1.6 s and that the V5 oscillator/neon/LDR behavioral chain is active in the settled window. It does **not** establish the original transformer leakage value or production roach parameters.

## 6. Remaining validation

The 1.6 s diagnostic uses a temporary 50 µs maximum timestep. It is suitable for rail/bias settling, 50/100 Hz supply ripple, and the ~4 Hz tremolo envelope, but not high-resolution audio distortion or clipping. The canonical decks remain 10 µs / 3.0 s. The next gate is to run those unmodified canonical decks through 3.0 s and verify final-time markers and all four data outputs. Then sweep HT leakage at 1/5/10 mH and run output-load/tube corners.
