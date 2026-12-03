# AB763 C-FD HT rectifier transient convergence correction — R1.40

**Date:** 2026-12-03  
**Scope:** HT secondary source impedance, rectifier commutation, and truthful transient-run acceptance  
**Status:** correction applied; 50 us / 1.6 s diagnostic run pending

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

