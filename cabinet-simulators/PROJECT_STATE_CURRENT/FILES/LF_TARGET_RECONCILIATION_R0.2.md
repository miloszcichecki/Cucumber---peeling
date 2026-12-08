# CAB FENDER — LF target reconciliation R0.2

**Branch:** `cab-fender-twin-bassman`  
**Parent checkpoint:** `b6ad940c3937bb07be5edce84ee0051ebb4c08fc`  
**Purpose:** close the Twin normalization discrepancy and independently reconstruct the Bassman Small vented-box transfer from its published coefficient equations. Both target paths are now explicitly defined and normalized at 1 kHz.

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

## 4. Bassman: Small vented-box equation independently reconstructed

Small's published fourth-order high-pass transfer is:

`G_H(s)=(s/ω_0)^4 / [(s/ω_0)^4+a_3(s/ω_0)^3+a_2(s/ω_0)^2+a_1(s/ω_0)+1]`

with `ω_0=√(ω_Sω_B)`, equivalently `f_0=F_s√h`, and `h=F_b/F_s`. The coefficient equations are:

`a1=1/(Q_L√h)+√h/Q_TS`  
`a2=(α+1)/h+h+1/(Q_L Q_TS)`  
`a3=1/(Q_TS√h)+√h/Q_L`

Using the stated P10R and provisional box values: Fs=97 Hz, QTS=1.62, QL=7, Fb=80 Hz, four drivers with Vas=27.4 L each, Vb=75.4 L net. Thus α=(4×27.4)/75.4=1.4535809 and h=80/97=0.8247423. Recalculation gives a1=0.7178935, a2=3.8878925, a3=0.8094496, f0=88.090862 Hz. These reproduce the coefficients in the acoustic-model basis to the displayed precision.

The independent reference implementation is `generate_lf_reference_targets.py`; it calculates the coefficients from the driver/box parameters (rather than hard-coding the rounded coefficients), uses the x⁴ numerator, and normalizes to the model's own 1 kHz magnitude. This agrees with Small's Eq. 57 and the published coefficient equations (Small, 1973; see https://aes.org/publications/elibrary-page/?id=1967 and the equation transcription at https://www.speakerbench.com/doc/alignment_theory.html).

The R0.4 MFB stages were independently evaluated from their ideal-op-amp circuit equations over 2,001 logarithmically spaced points from 20 Hz to 1 kHz. Maximum absolute normalized response error against the independently generated Small target is 0.040 dB at 142.8 Hz. The Bassman low-frequency mathematical reference and ideal component network are therefore reconciled. The earlier acoustic table values are superseded by the corrected values in `ACOUSTIC_MODEL_BASIS_R0.1.md`.

The P10R free-air second-order resonance is **not** cascaded a second time; it is already incorporated in the Small vented-box model through QTS and the system coefficients.

## 5. Updated acceptance ledger

| Item | State | Reason |
|---|---|---|
| Twin LF equation target | **CLOSED — corrected** | Exact product of the two stated high-pass functions, normalized at 1 kHz |
| Twin R0.4 selected-point AC comparison | **PASS, LIMITED** | Maximum reported error 0.184 dB against the corrected equation target |
| Previous Twin acoustic table | **SUPERSEDED** | Does not evaluate to its stated mathematical model |
| Bassman LF equation/reference | **CLOSED — provisional enclosure assumptions** | Small high-pass numerator, coefficient equations, scaling and 1 kHz normalization independently reconstructed |
| Bassman R0.4 ideal-network comparison | **PASS, LIMITED** | Dense 2,001-point numerical comparison; maximum error 0.040 dB versus reconstructed Small target |
| Full-band filters and real op-amp validation | **OPEN** | Not implemented/validated |
| Schematic, BOM, PCB and manufacturing files | **NOT RELEASED** | Complete two-channel design is not yet validated |

## 6. Next executable engineering work

1. Preserve the R0.4 deck as a baseline; do not overwrite it.
2. Keep `generate_lf_reference_targets.py` as the machine-readable source for both normalized curves; retain the earlier Twin-only generator for history.
3. Extend the automated ngspice acceptance to a dense frequency sweep and tighter error thresholds, preserving R0.4 as the baseline.
4. Synthesize and test realizable upper-band shaping stages; include the LF networks in the complete 20 Hz–20 kHz sweep.
5. Keep all conclusions simulation-only. No PCB release until real op-amp macro-model, ±12 V headroom, stability, load, transient, noise and component corners pass.

