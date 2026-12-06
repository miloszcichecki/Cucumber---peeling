# CAB FENDER — LF target reconciliation R0.2

**Branch:** `cab-fender-twin-bassman`  
**Parent checkpoint:** `b6ad940c3937bb07be5edce84ee0051ebb4c08fc`  
**Purpose:** close the Twin low-frequency normalization discrepancy using the exact transfer function already stated in the acoustic model. Preserve the Bassman discrepancy as OPEN rather than inventing a correction.

## 1. Twin: common mathematical definition

The Twin low-frequency target is explicitly defined as the product of:
- first-order open-back dipole high-pass, (f_{c1}=109.18\,Hz);
- second-order C12N free-air high-pass, (f_{c2}=113\,Hz), (Q=1.02).

For (s=j2\pi f):

`H_T(s) = [s/(s+2π·109.18)] · [s²/(s²+(2π·113/1.02)s+(2π·113)²)]`

The published target is normalized to its own 1 kHz magnitude:

`T_T(f)=20log10(|H_T(j2πf)|/|H_T(j2π·1000)|)`.

This removes any ambiguity from absolute gain trims and gives exactly 0.000 dB at 1 kHz.

## 2. Recalculated Twin target

| f (Hz) | Corrected equation target (dB rel. 1 kHz) | Previous acoustic table | Old table error |
|---:|---:|---:|---:|
| 40 | -26.787 | -27.31 | -0.523 |
| 50 | -20.997 | -21.52 | -0.523 |
| 70 | -12.424 | -12.94 | -0.516 |
| 80 | -9.209 | -9.73 | -0.521 |
| 100 | -4.567 | -5.08 | -0.513 |
| 113 | -2.697 | -3.21 | -0.513 |
| 150 | -0.500 | -1.01 | -0.510 |
| 200 | -0.005 | -0.51 | -0.505 |
| 250 | +0.048 | -0.45 | -0.498 |
| 500 | +0.017 | -0.40 | -0.417 |
| 1000 | 0.000 | 0.00 | 0.000 |

**Finding:** the previous acoustic table is not the numerical result of the two transfer functions it claims to combine. Its error is not a single constant normalization offset: the residual changes from about −0.52 dB in the lower band to −0.417 dB at 500 Hz and zero at 1 kHz. The corrected equation target above is therefore the authoritative Twin LF target from this point forward. The old acoustic-table entries must not be used as circuit acceptance vectors.

## 3. Check against the R0.4 Twin circuit

R0.4 uses:
- HP1: 31.0 kΩ / 47 nF (109.23 Hz);
- HP2: Sallen-Key, 63.4 kΩ / 22 nF, (Q≈1.0204), calculated (f_0≈114.11\,Hz);
- a passive output level trim, which cancels in the normalized response.

The R0.4 deck's reported Twin target vector is the corrected equation target rounded to three decimals. The reported circuit errors (−0.181 dB at 40 Hz, −0.184 dB at 50 Hz, falling to 0 dB at 1 kHz) are consistent with the small component-value shift from 109.18/113 Hz to 109.23/114.11 Hz. Thus:
- the R0.4 Twin filter has a valid **limited LF transfer-function PASS** against the corrected equation target at the selected points;
- the former acoustic table must be corrected, not the R0.4 component values;
- this does not validate upper-band response, real op-amp behavior, tolerance corners, noise, transient performance, or hardware.

## 4. Bassman: discrepancy remains OPEN

The R0.4 Bassman target vector differs from the acoustic-model table by approximately +1.29 dB over 40–150 Hz, then by a frequency-dependent amount at higher points. The existing acoustic document states the Small vented-box coefficient set and the frequency variable, but the repository does not yet contain a reproducible script/deck that generates the acoustic table and R0.4 target vector from one explicit numerator, denominator, normalization, and parameter set.

Do **not** apply a fixed −1.29 dB correction or retune the two MFB sections to hide this. Before Bassman LF acceptance, create an independently executable equation-level reference for the Small vented-box transfer, verify the correct frequency scaling and numerator, normalize at 1 kHz, and compare its dense sweep against the component-level MFB circuit. The P10R free-air resonance must not be cascaded a second time.

## 5. Updated acceptance ledger

| Item | State | Reason |
|---|---|---|
| Twin LF equation target | **CLOSED — corrected** | Exact product of the two stated high-pass functions, normalized at 1 kHz |
| Twin R0.4 selected-point AC comparison | **PASS, LIMITED** | Maximum reported error 0.184 dB against the corrected equation target |
| Previous Twin acoustic table | **SUPERSEDED** | Does not evaluate to its stated mathematical model |
| Bassman LF equation/reference | **OPEN** | Reproducible transfer numerator/scaling/normalization not yet independently demonstrated |
| Bassman R0.4 AC comparison | **NOT ACCEPTED** | Existing CI vector is not reconciled to the acoustic model |
| Full-band filters and real op-amp validation | **OPEN** | Not implemented/validated |
| Schematic, BOM, PCB and manufacturing files | **NOT RELEASED** | Complete two-channel design is not yet validated |

## 6. Next executable engineering work

1. Preserve the R0.4 deck as a baseline; do not overwrite it.
2. Add a machine-readable target generator (Python standard numerical functions or an independently checked SPICE behavioral reference) that emits both normalized reference curves from explicit equations.
3. Resolve the Bassman Small-model numerator and scaling against the cited equation before using any target points.
4. Only then synthesize and test the upper-band shaping stages; include the LF networks in the complete 20 Hz–20 kHz sweep.
5. Keep all current conclusions simulation-only. No PCB release until real op-amp macro-model, ±12 V headroom, stability, load, transient, noise and component corners pass.

