# TLE2074 archival PARTS 4.03 model — full cabinet AC cross-check R0.1

Date: 2026-12-06
Workflow run: 47715157716 — SUCCESS
Run URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47715157716
Job: 146289593857
Model file: TLE2074_TI_LEGACY_PARTS_R4.03_R0.1.lib
Model source: public archival copy of TLE2074.LIB from https://github.com/chevalierid/alan-setup/blob/cf122ced7b84a18475356bcdca4c6fbbecd24047/fab/kicad/libraries/pspicetilib/TLE2074.LIB
Header inside source: "CREATED USING PARTS RELEASE 4.03 ON 04/05/94 AT 15:13", revision N/A, supplies ±15 V.

## 1. Single-channel smoke test at ±12 V
- 1 kHz follower gain: 0.9999855.
- 10 kHz follower gain: 0.9999855.
- 100 kHz follower gain: 0.9999837.
- Transient output maximum: +0.999982 V.
- Transient output minimum: −0.9999829 V.
- ngspice loads the model and the basic unity-follower test passes.

## 2. Complete Twin/Bassman network cross-check
- Replaced all 20 generic finite-GBW amplifier blocks with the archival single-channel TLE2074 model through a pin-compatible wrapper.
- Compared 28 measured points (14 per cabinet) against the independent ideal VCVS reference.
- All 28 outputs were finite and positive.
- Maximum absolute deviation across both networks: **0.0220 dB**.
- Twin worst deviation: −0.0089 dB at 8 kHz.
- Bassman worst deviation: −0.0220 dB at 4 kHz.
- This is a strong small-signal AC topology cross-check for the archival model.

## 3. Interpretation and limits
- The independent archival PARTS 4.03 model also uses FB coefficient 5.607E6. This independently corroborates the E6 coefficient used in the empirical compatibility model and makes the printed E−6 coefficient in the old Figure 72 transcription look like a likely transcription/printing ambiguity.
- This does NOT prove that the external archived library is byte-identical to TI's SLOJ114.ZIP. The official TI ZIP remains not downloaded/checksum-verified.
- The archival model was created for ±15 V conditions; it passed the present ±12 V small-signal tests, but it is not a guarantee of modern device production spread.
- The full network uses 20 independent single-channel subcircuits. No die-level quad crosstalk, shared thermal effects, package coupling or rail coupling is modelled.
- No nonlinear distortion, slew, overload recovery, output-current limit, capacitive-load stability, noise, PSRR, temperature, PCB parasitics or physical hardware testing is covered.
- Do not call this full device-level sign-off.

## 4. Next device test
Run transient amplitude sweep and loaded-output tests with the archival model, then retain it as an independent model cross-check only. Keep the official SLOJ114 verification item open.
