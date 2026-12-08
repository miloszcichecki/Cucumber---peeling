# RESTORE POINT R3.34 — Twin LF precision closure / Bassman partial-open reference decision

Date: 2026-12-07  
Branch: `cab-fender-twin-bassman`  
Previous restore point: R3.33

## Engineering commits in this checkpoint
- `b0600d445c99693dc60957b22790c4d581284eff` — combined full-cascade AC deck with revised LF networks.
- `bf95d50e81c81867c725f749109f80a81a1d3a1c` — independent 2,001-point full-cascade equation validator.
- `aab74b77d9d1945dbf5f843fe46f9167c16c22c9` — Twin LF and Bassman reference-geometry engineering report.
- `fea4b22de03f474d06aaad5cee6d12d59f4ab569` — corrected raw-output filename in the combined deck.

## Twin 2x12 state

Recomputed and refined the HP2 Sallen-Key component values:
- HP1: 31.0 kOhm / 47 nF.
- HP2: 64.0 kOhm / 22 nF each; gain K = 1 + 100 kOhm / 98.0 kOhm.
- HP2 calculated f0 = 113.0362 Hz; Q = 1.02083.
- Output divider retained: 9.09 kOhm series, 10.0 kOhm shunt, 100 kOhm load.

New 2,001-point 20 Hz–1 kHz ideal-equation LF result: RMS 0.00517 dB, maximum 0.00971 dB. The previous 63.4 kOhm / 102 kOhm / 100 kOhm HP2 selection is superseded.

Integrated analytically with the preserved MFB/summer/LP2 upper band over 2,001 points from 20 Hz to 20 kHz:
- RMS error 0.11901 dB.
- Maximum absolute error 0.33327 dB at 5.291 kHz.
- PASS against 0.15 dB RMS / 0.40 dB maximum ideal-equation gates.

## Bassman 4x10 state

The withdrawn 75.4 L / 80 Hz / QL=7 vented alignment is not used as the physical 5F6-A reference.

Declared reproducible geometry: Tube Amp Doctor K-CBM 4x10 reproduction:
- External: 597 x 575 x 267 mm.
- Rear: two-part open.
- Published floating baffle: 558.8 x 533.4 x 9.525 mm.
- Nominal effective dipole path scale: L_eff = 0.5334 m, chosen from the published baffle width.
- Dipole corner: 102.3437 Hz.
- P10R resonance model: Fs 97 Hz, Qts 1.62.

This is an explicit cabinet-only engineering convention. TAD does not publish the exact rear panel/opening dimensions, so do not claim that the nominal dipole length is a measured aperture path or a universal factory-original Fender geometry. Retain L_eff 0.45–0.60 m as the sensitivity envelope.

New Bassman LF component candidate:
- HP1: 33.2 kOhm / 47 nF.
- HP2: 75.0 kOhm / 22 nF each; K = 1 + 13.8 kOhm / 10.0 kOhm.
- HP2 calculated f0 = 96.4575 Hz; Q = 1.61290.
- Output divider: 12.4 kOhm series, 10.0 kOhm shunt, 100 kOhm load; followed by unity buffer.

New 2,001-point 20 Hz–1 kHz LF result: RMS 0.08229 dB, maximum 0.13952 dB at 59.22 Hz.

Nominal 1 kHz LF passband levels:
- Twin 1.010940 V/V.
- Bassman 1.009141 V/V.
- Inter-channel difference -0.01547 dB.

Integrated analytically with the preserved Bassman MFB/summer/LP2 upper band over 2,001 points from 20 Hz to 20 kHz:
- RMS error 0.19192 dB.
- Maximum absolute error 0.61784 dB at 3.798 kHz.
- PASS against 0.20 dB RMS / 0.65 dB maximum ideal-equation gates.

## Active files

- `CAB_FENDER_FULL_CASCADE_AC_R0.4.cir` — updated complete ideal-op-amp Twin/Bassman cascade.
- `validate_full_cascade_r04.py` — independent ideal-equation full-band checker.
- `CAB_FENDER_R0.5_TWIN_LF_CLOSURE_BASSMAN_GEOMETRY_DECISION.md` — assumptions, derivations, tables and limitations.

## Explicitly not claimed

- The combined .cir deck has **not** been executed in ngspice in this continuation; ngspice is not installed in the current calculation environment.
- No authenticated TI TLE2074AIN macromodel run has been completed here.
- No real-device +/-12 V headroom, output swing/common-mode, stability, noise, distortion, slew, transient recovery, tolerance or thermal closure is claimed.
- The Bassman rear aperture dimensions remain unmeasured; the declared L_eff model is a reproducible design reference, not a physical measurement.
- Neither PCB nor manufacturing BOM is released.

## Next mandatory gates
1. Execute `CAB_FENDER_FULL_CASCADE_AC_R0.4.cir` in ngspice and compare its vectors against `validate_full_cascade_r04.py`.
2. Run the authenticated TLE2074AIN manufacturer model on +/-12 V; check full-band gain/phase, output load and stability.
3. Close swing/common-mode, slew/transient, noise/distortion, current/thermal and passive/paired-mismatch corners.
4. Produce the final schematic, Poland-available THT BOM and 60 x 90 mm PCB/DRC only after those gates pass.
5. For physical Bassman acoustic verification, obtain/measure the rear panel dimensions of the selected K-CBM reference; do not silently replace the declared nominal model with a vented or sealed-box alignment.
