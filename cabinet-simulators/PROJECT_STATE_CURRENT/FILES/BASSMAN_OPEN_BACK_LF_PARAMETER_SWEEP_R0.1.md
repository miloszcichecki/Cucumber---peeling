# Bassman 5F6-A partially-open LF parameter sweep R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Starting checkpoint: R3.30 (`dbe2e1bc413b346d09253e70bb910aef2e818b2f`)

## Purpose and disposition

Replace the withdrawn 75.4 L / 80 Hz vented-box response as the *physical* 5F6-A reference with a transparent, parameterized partial-open-back screening model. This is not a claim that the screening model is a measured 5F6-A response.

The evidence update R0.2 records a TAD 5F6-A reproduction cabinet with a two-part-open rear, 59.7 x 57.5 x 26.7 cm external dimensions and a floating 4x10 baffle. It does not publish rear-panel opening dimensions. Therefore no exact open-area ratio, acoustic path length, net volume, or final LF corner can be inferred.

## Geometry bounds

Using the external depth 267 mm and height 597 mm only as a *geometric screening interval* for an effective path-length parameter:

- L_eff low screening value: 0.229 m (illustrative internal depth using 19.05 mm front and rear walls).
- L_eff high screening value: 0.597 m (external cabinet height; intentionally loose upper bound).
- Speed of sound: c = 343 m/s.
- First-order dipole-envelope corner: f_c = c / (2 pi L_eff).

This gives a screening interval f_c = 91.44 to 238.38 Hz. These are parameter bounds for sensitivity analysis, not a derivation of the true rear-wave path. The two rear apertures, floating baffle, chassis cut-out, edge diffraction and driver array make the real response more complex.

## Normalized first-order envelope screen

For each candidate L_eff, use H(s)=s/(s+2 pi f_c), normalized to |H(j2 pi 1000)| = 0 dB. The following values show how strongly the low-frequency target depends on the still-unknown path geometry:

| Frequency | L=0.229 m, fc=238.38 Hz | L=0.400 m, fc=136.48 Hz | L=0.597 m, fc=91.44 Hz |
|---:|---:|---:|---:|
| 40 Hz | -15.38 dB | -10.94 dB | -7.91 dB |
| 50 Hz | -13.51 dB | -9.19 dB | -6.34 dB |
| 70 Hz | -10.76 dB | -6.73 dB | -4.29 dB |
| 80 Hz | -9.71 dB | -5.84 dB | -3.59 dB |
| 100 Hz | -8.01 dB | -4.49 dB | -2.60 dB |
| 113 Hz | -7.12 dB | -3.83 dB | -2.15 dB |
| 150 Hz | -5.23 dB | -2.54 dB | -1.34 dB |
| 200 Hz | -3.60 dB | -1.58 dB | -0.79 dB |
| 250 Hz | -2.57 dB | -1.05 dB | -0.51 dB |
| 500 Hz | -0.65 dB | -0.23 dB | -0.11 dB |
| 1 kHz | 0.00 dB | 0.00 dB | 0.00 dB |

## Engineering conclusion

1. The Bassman low-frequency response cannot be finalized from the current evidence. The geometry-only screening span alone produces a 7.47 dB spread at 40 Hz and 5.41 dB at 100 Hz.
2. Do not select one of these three curves as the final target, and do not synthesize/freeze MFB component values against it.
3. Keep the existing P10R driver electrical model and upper-band analytical PEQ work intact. They are separate from the withdrawn vented-box LF block.
4. Remove the 75.4 L / 80 Hz Small vented response from the physical Bassman reference. Retain it only as a clearly labelled historical exploratory model.
5. The next valid closure input is a dimensioned rear-panel drawing or a traceable photograph with scale and panel dimensions for the selected 5F6-A reproduction reference. Then compute the two aperture areas, baffle-to-aperture path, effective acoustic length, net displacement and a bounded rear-radiation target. If no such dimensions can be sourced, explicitly adopt a declared reference cabinet geometry before component synthesis.

## Release status

- Partial-open / two-part-open construction class: provisionally evidenced by TAD reproduction specification.
- Parameterized dipole-envelope sensitivity: calculated.
- Physical Bassman LF target: OPEN / NOT FROZEN.
- Bassman LF circuit component values: NOT RELEASED.
- No PCB/BOM freeze is authorized.
