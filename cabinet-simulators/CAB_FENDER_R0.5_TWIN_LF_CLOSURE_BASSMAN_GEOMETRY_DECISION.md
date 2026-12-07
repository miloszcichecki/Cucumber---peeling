# CAB-FENDER R0.5 — Twin LF closure and Bassman reference-geometry decision

Date: 2026-12-07  
Branch: `cab-fender-twin-bassman`  
Status: **Twin and Bassman LF nominal blocks recalculated; full cascade passes independent ideal-equation checks. Device-level and physical acoustic validation remain open.**

## 1. Decisions made

### Twin Reverb 2x12
The LF target remains the declared open-back dipole envelope multiplied by the C12N free-air resonance. A new component selection removes almost all of the previous component approximation error. The previous R0.4/R0.5 draft values 63.4 kOhm / 102 kOhm / 100 kOhm in the Sallen-Key HP2 are superseded by the values below.

### Bassman 5F6-A 4x10
Select the **Tube Amp Doctor K-CBM** as the reproducible reference cabinet geometry: 597 x 575 x 267 mm external, four-speaker floating baffle, two-part-open rear. TAD separately publishes its 4x10 baffle as 558.8 x 533.4 x 9.525 mm. These facts define the reference cabinet class and baffle dimensions; they do not prove that every original 1958–1960 Fender cabinet had identical rear panels.

The 75.4 L / 80 Hz / QL=7 Small vented-box model is permanently withdrawn from the physical Bassman reference. It remains historical exploratory data only.

## 2. Bassman geometry convention

The TAD K-CBM baffle's long horizontal dimension is 533.4 mm. For the cabinet-only first-order dipole envelope, declare this as the nominal effective front-to-rear path scale:

- L_eff = 0.5334 m
- c = 343 m/s
- fc,d = c / (2 pi L_eff) = **102.3437 Hz**

This is a declared engineering approximation based on the actual published baffle dimension, not a measured rear-aperture length. The TAD listing confirms a two-part-open rear but does not publish the two panel dimensions or opening dimensions. The model therefore does not claim aperture-slot resonance, panel resonance, diffraction or exact original-cabinet behaviour.

For sensitivity, use L_eff = 0.45–0.60 m around the nominal baffle scale. This gives fc,d = 121.31–90.98 Hz. Relative to 1 kHz, the resulting target spread is:
- 40 Hz: -24.248 to -22.096 dB (2.152 dB span)
- 50 Hz: -17.960 to -15.953 dB (2.007 dB span)
- 80 Hz: -4.115 to -2.563 dB (1.552 dB span)
- 100 Hz: +0.480 to +1.763 dB (1.283 dB span)
- 150 Hz: +0.841 to +1.638 dB (0.797 dB span)

This range is retained as the cabinet-geometry uncertainty envelope, not concealed by a single false-precision number.

## 3. Bassman acoustic/electrical LF target

For four identical P10R drivers in parallel, the small-signal resonance frequency and Qts of the identical-driver array remain the per-driver values:

- Fs = 97 Hz
- Qts = 1.62
- L_eff = 0.5334 m

Use:
`H_B(s) = [s/(s+2 pi fc,d)] [s^2/(s^2+(2 pi Fs/Qts)s+(2 pi Fs)^2)]`

Normalize the magnitude to its own 1 kHz value. This is a deliberately bounded open-back cabinet-only reference; it is not the old vented alignment and does not add a sealed-box volume term.

| Frequency | Bassman target, dB rel. 1 kHz |
|---:|---:|
| 20 Hz | -41.493 |
| 40 Hz | -22.958 |
| 50 Hz | -16.749 |
| 70 Hz | -6.969 |
| 80 Hz | -3.159 |
| 97 Hz | +0.920 |
| 100 Hz | +1.280 |
| 150 Hz | +1.348 |
| 200 Hz | +0.679 |
| 500 Hz | +0.067 |
| 1 kHz | 0.000 |

## 4. New LF component values

All values are THT-friendly E-series resistor candidates and film-capacitor candidates. The buffers are required to prevent the first RC stage and the Sallen-Key stage from loading each other and to isolate the parallel MFB inputs.

### Twin 2x12
- HP1: C = 47 nF, R = 31.0 kOhm; calculated fc = 109.2347 Hz.
- Buffer: unity.
- HP2 Sallen-Key: C1=C2=22 nF; R1=R2=64.0 kOhm; Rf=100 kOhm, Rg=98.0 kOhm.
- Calculated HP2 f0 = 113.0362 Hz; Q = 1.02083.
- Output divider: 9.09 kOhm series, 10.0 kOhm shunt, 100 kOhm load.

### Bassman 4x10
- HP1: C = 47 nF, R = 33.2 kOhm; calculated fc = 101.9962 Hz.
- Buffer: unity.
- HP2 Sallen-Key: C1=C2=22 nF; R1=R2=75.0 kOhm; Rf=13.8 kOhm, Rg=10.0 kOhm.
- Calculated HP2 f0 = 96.4575 Hz; Q = 1.61290.
- Output divider: 12.4 kOhm series, 10.0 kOhm shunt, 100 kOhm load.
- Unity output buffer follows the divider.

### LF response errors, 2,001 points, 20 Hz–1 kHz

| Path | RMS error | Maximum absolute error | Worst frequency |
|---|---:|---:|---:|
| Twin | 0.00517 dB | 0.00971 dB | 20 Hz |
| Bassman | 0.08229 dB | 0.13952 dB | 59.22 Hz |

Both nominal LF component realizations meet the declared ideal-equation gates. This replaces the earlier Twin 0.186 dB result; the new Twin HP2 values were selected specifically to align its pole frequency and Q more closely with the target.

## 5. Output-level reconciliation

At 1 kHz, including each LF output divider and the specified 100 kOhm load:

- Twin: 1.010940 V/V
- Bassman: 1.009141 V/V
- Inter-channel difference: **-0.01547 dB** (Bassman relative to Twin)

This meets the existing 0.1 dB channel-level matching objective at nominal values.

## 6. Full 20 Hz–20 kHz cascade calculation

The revised LF sections were cascaded analytically with the preserved four parallel MFB branches, signed summer and final Sallen-Key LP2. The exact rounded-component transfer equations are evaluated on 2,001 logarithmically spaced points. Targets are the product of the declared LF target and the existing normalized four-PEQ-plus-LP2 target.

| Path | RMS error | Maximum absolute error | Worst frequency | Gate |
|---|---:|---:|---:|---|
| Twin | 0.11901 dB | 0.33327 dB | 5.291 kHz | PASS (0.15 / 0.40 dB) |
| Bassman | 0.19192 dB | 0.61784 dB | 3.798 kHz | PASS (0.20 / 0.65 dB) |

These are independent ideal-equation results, not an ngspice execution. The updated combined SPICE deck is `CAB_FENDER_FULL_CASCADE_AC_R0.4.cir`; its execution and finite-device validation are still required.

## 7. Files and preserved decisions

- `CAB_FENDER_FULL_CASCADE_AC_R0.4.cir`: updated combined LF + upper-band ideal-op-amp deck for both profiles.
- `validate_full_cascade_r04.py`: independent 2,001-point full-band equation checker.
- Keep the P10R electrical array and existing Bassman upper-band MFB topology unchanged.
- The previous R0.4 Bassman vented LF section is superseded and must not be copied into a new production schematic.
- No microphone, room, axis, placement, speaker directivity or spatial-comb model is added.

## 8. Open release gates

1. Execute the new combined deck in ngspice and compare its output vectors against the independent checker.
2. Run the authenticated TLE2074AIN manufacturer model (or an alternate authenticated device model) on +/-12 V, including full 20 Hz–20 kHz gain/phase and loaded output.
3. Close output swing/common-mode, GBW/phase margin, capacitive-load stability, slew/transient recovery, noise/distortion, supply current and thermal limits.
4. Run full passive tolerance and paired-mismatch corners on the revised cascade.
5. Freeze the complete schematic, priced Poland-available THT BOM and 60 x 90 mm PCB only after the above gates pass.
6. For acoustic validation beyond the declared nominal model, obtain the actual K-CBM rear-panel dimensions or measure a physical reference cabinet. The present effective dipole-length envelope is explicit and reproducible, but it does not pretend to be a measured rear aperture.

**Release status: nominal analytical design advanced; neither cabinet is authorized for fabrication yet.**

## 9. Geometry sources

- TAD K-CBM cabinet dimensions and “two-part open” rear: https://www.tubeampdoctor.com/en/cabinet-for-tweed-bassman-style-5f6a
- TAD K-CBM 4x10 floating baffle dimensions: https://www.tubeampdoctor.com/en/detail/index/sArticle/746
- Fender historical overview of the 5F6-A 4x10 lineage: https://www.fender.com/articles/parts-and-accessories/going-low-the-history-of-the-bassman
- Mojotone narrow-panel 5F6-A cabinet reference: https://mojotone.com/blogs/fender-field-guide/fender-narrow-panel-tweed-bassman
