# TWIN 2x12 authoritative low-frequency target reconciliation R0.2

Date: 2026-12-07  
Branch: `cab-fender-twin-bassman`  
Basis: R3.31 / TWIN_2X12_LOW_FREQUENCY_COMPONENT_RECOMPUTATION_R0.1.md  
Status: ANALYTICAL RECOMPUTATION COMPLETE; COMPONENT NETWORK MATCHES TARGET; FULL SYSTEM RELEASE OPEN

## 1. Authoritative target equations

Use only the declared cabinet-only target: first-order open-back dipole envelope multiplied by the Jensen C12N free-air second-order high-pass resonance. No microphone, room, axis, placement, or spatial-comb terms.

For frequency f:
- Dipole envelope: H_d(s) = s / (s + 2 pi fc_d), with fc_d = 343 / (2 pi * 0.50) = 109.18 Hz.
- C12N resonance high-pass: H_s(s) = s^2 / (s^2 + (2 pi Fs / Q) s + (2 pi Fs)^2), with Fs = 113 Hz and Q = 1.02.
- Combined target: H_T(s) = H_d(s) * H_s(s).
- Normalize magnitude to |H_T(j 2 pi * 1000)| = 1 (0 dB).

The exact magnitude equations used for the table are:
|H_d| = r_d / sqrt(1 + r_d^2), r_d = f/fc_d.
|H_s| = r_s^2 / sqrt((1-r_s^2)^2 + (r_s/Q)^2), r_s = f/Fs.

## 2. Existing component network and recomputation

Existing circuit values are retained:
- HP1 RC: R = 31.0 kOhm, C = 47 nF.
- Unity buffer between HP1 and HP2.
- HP2 Sallen-Key high-pass: R1 = R2 = 63.4 kOhm; C1 = C2 = 22 nF; K = 1 + 102k/100k = 2.02.
- Output divider: 9.09 kOhm series, 10 kOhm shunt, 100 kOhm load.

Calculated component-network values:
- HP1 fc = 109.2347 Hz.
- HP2 fc = 114.1059 Hz.
- HP2 Q = 1/(3-K) = 1.020408.
- Output divider is a constant gain term and cancels in the response normalized at 1 kHz.

## 3. Direct comparison

All values are dB relative to each response's own 1 kHz magnitude.

| f (Hz) | Target (dB) | Component network (dB) | Error (dB) |
|---:|---:|---:|---:|
| 20 | -44.834 | -45.011 | -0.177 |
| 26 | -38.000 | -38.179 | -0.179 |
| 40 | -26.787 | -26.970 | -0.183 |
| 50 | -20.997 | -21.183 | -0.186 |
| 70 | -12.424 | -12.608 | -0.184 |
| 80 | -9.209 | -9.383 | -0.174 |
| 100 | -4.567 | -4.694 | -0.127 |
| 113 | -2.697 | -2.783 | -0.086 |
| 150 | -0.500 | -0.507 | -0.007 |
| 169 | -0.186 | -0.179 | +0.007 |
| 200 | -0.005 | +0.008 | +0.013 |
| 250 | +0.048 | +0.060 | +0.012 |
| 500 | +0.017 | +0.020 | +0.003 |
| 1000 | 0.000 | 0.000 | 0.000 |
| 1500 | -0.003 | -0.004 | -0.001 |
| 2000 | -0.004 | -0.005 | -0.001 |
| 3000 | -0.005 | -0.006 | -0.001 |
| 4000 | -0.005 | -0.006 | -0.001 |
| 6000 | -0.006 | -0.007 | -0.001 |
| 8000 | -0.006 | -0.007 | -0.001 |
| 10000 | -0.006 | -0.007 | -0.001 |
| 20000 | -0.006 | -0.007 | -0.001 |

Maximum absolute error across this frequency set: 0.186 dB (at 50 Hz). This independently reproduces the earlier component-network comparison and establishes that the listed HP1/HP2 values are already an adequate approximation to the declared analytical target. Do not change them merely to chase a sub-0.2 dB difference.

## 4. Gain and implementation notes

- The divider's loaded passband gain must be checked as an absolute-level item, not inferred from the normalized response.
- The ideal-op-amp transfer match does not establish real-device stability, noise, output swing, or tolerance-corner acceptance.
- The HP1-to-HP2 buffer is mandatory; the earlier unbuffered arrangement loaded HP1 and shifted the response.
- Retain the component values pending the integrated finite-GBW and tolerance checks.

## 5. Disposition / next Twin gate

- Authoritative Twin LF target equation: DEFINED.
- LF component network nominal match: PASS analytically, max sampled error 0.186 dB.
- Component changes: NONE.
- Next: integrate the preserved Twin upper-band parallel-MFB network, summer and LP2 with this LF chain; inspect absolute gain and loaded node levels; then run the full 20 Hz–20 kHz response, real amplifier macromodel, ±12 V headroom, stability, noise and complete tolerance corners.
- Do not begin Bassman LF component synthesis until the independent open-back Bassman LF reference geometry is resolved. Preserve the existing Bassman upper-band and driver electrical work.
