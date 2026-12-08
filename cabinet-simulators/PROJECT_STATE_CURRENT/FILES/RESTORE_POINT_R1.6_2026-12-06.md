# CAB FENDER — restore point R1.6 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Parent engineering state:** R1.5 mechanical selector checkpoint plus upper-band SPICE validation work  
**Current HEAD at checkpoint creation:** 9cfdec4e0573cab4b4d857bd0d6383a369252981  
**Scope:** only the first dual-simulator card: Twin Reverb 2×12 and Tweed Bassman 5F6-A 4×10.

## 1. User scope retained

Complete the two independent cabinet-only simulators on one card before designing buffers, selector implementation, microphone board, future cards or other cabinet families. No microphone, room, placement, axis or proximity modelling belongs in either cabinet path.

## 2. New upper-band circuit validation

Added:
- `CAB_FENDER_PEQ_PARALLEL_AC_TEST_R0.3.cir`: complete two-channel ideal-VCVS SPICE deck, with both preserved LF networks and both independent parallel-MFB PEQ / summer / LP2 upper-band chains.
- `validate_peq_spice_r03.py`: compares the full LF × upper-band response from ngspice against the independently calculated combined ideal equations at 15 checkpoints from 40 Hz to 10 kHz.
- Updated `.github/workflows/cab-fender-ngspice.yml` to execute the R0.3 deck and checker in CI.

## 3. Verified CI result

GitHub Actions run **47707955437** completed with **SUCCESS**:
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47707955437

Measured maximum magnitude difference between complete ngspice ideal-VCVS circuits and the combined ideal equations:
- Twin: **0.1818 dB**
- Bassman: **0.0420 dB**

The 0.20 dB full-chain comparison gate deliberately accommodates the documented rounded Twin LF component realization difference. The independent LF target gate remains separately enforced and passed:
- Twin R0.4 dense ideal-network maximum error: **0.1869 dB** at 58.30 Hz.
- Bassman R0.4 dense ideal-network maximum error: **0.0396 dB** at 143.09 Hz.
- Both driver-array impedance checks passed.
- Both LF ngspice response checks passed, including 1 kHz channel-level matching (difference 0.149 dB).

## 4. Important interpretation — NOT a completed hardware simulator

R0.3 confirms the ideal-VCVS circuit topology and numerical implementation. It does **not** validate a real op amp, finite GBW, phase margin, slew/clipping, noise, distortion, real supply rails, component tolerances, output load, thermal behaviour or PCB implementation.

The OPA1679IDR remains a candidate only. Its TI model has not yet been imported and validated in ngspice. Do not mark either simulator complete or fabrication-ready.

## 5. Known model limitations still open

- Twin open-back LF target is a provisional generic dipole approximation; exact cabinet rear opening/baffle geometry is not frozen.
- Bassman vented-box target still assumes provisional 75.4 L net volume, Fb=80 Hz and QL=7; physical port geometry, velocity and excursion are not validated.
- Upper-band speaker curves remain hand-fitted from chart-derived data with approximately ±2 dB uncertainty.
- The full-band target is a documented design approximation, not a measured physical cabinet response.

## 6. Next engineering work — stay on the two modules

1. Download and inspect the official TI OPA167x PSpice/TINA model, identify the exact subcircuit and pin order, and determine ngspice compatibility.
2. Run standalone OPA1679 supply, follower, inverter and closed-loop AC/transient tests on ±12 V rails.
3. Replace ideal VCVS op amps in a separate R0.4/R0.5 test deck (never overwrite preserved R0.3) and rerun both complete channels.
4. Check loop stability / phase margin for MFB, summer and Sallen-Key stages; check output swing, common-mode range, slew, load and clipping recovery.
5. Run resistor/capacitor tolerance corners and noise/distortion/transient tests.
6. Only after both modules pass, freeze the detailed schematic, BOM and 60 × 90 mm PCB.

No buffer selection, selector part selection, microphone board, future cabinet family, final BOM or fabrication release is authorized by this checkpoint.
