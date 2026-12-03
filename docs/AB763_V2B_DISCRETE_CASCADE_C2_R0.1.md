# AB763 V2B discrete cascade C2 — gain-redistributed iteration R0.1

**Date:** 2026-12-03  
**Status:** SIMULATION CANDIDATE — NOT ACCEPTED  
**Parent:** C1 first-run evidence, GitHub Actions run [47161024065](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47161024065)  
**Supply:** common ±15 V  
**Topology:** unchanged C1 physical 2N5088 cascade; only V2B2 collector resistance reduced from 18 kΩ to 10 kΩ.

## Why C2 exists

C1's official-model ngspice run completed successfully. Its measured 1 kHz gain was 493.558 V/V against the reused factory target 271.9 V/V. Its 100 mVpk and 250 mVpk guitar-equivalent output fundamentals were 1.91887 Vpk and 4.78342 Vpk against targets 1.05772 Vpk and 2.63916 Vpk. The ratio is approximately 1.81 at both levels, with low measured H2–H10 distortion (0.0438% and 0.1198%). C2 therefore reduces the second gain cell's collector resistor to 10 kΩ as a first-order gain redistribution; the expected gain is near the target, but only the new run can confirm it.

C1 input impedance at 1 kHz was 824.662 kΩ / −33.654°, compared with the reused factory target 824.629 kΩ / −32.94°. This is a strong first match; C2 must preserve it.

## Measurement correction

C1's output-impedance fixture returned exactly 0 Ω at 100 Hz, 1 kHz and 10 kHz. This is invalid and is not evidence that the physical output impedance is zero. The first C2 correction still failed because the generator inserted the test source into the downstream-load text block and then deleted that entire block. The corrected generator now removes the downstream load first and inserts a 1 V AC reverse-drive source directly at PV2; Zout is calculated from the inverse measured source current. The analyzer now rejects missing or near-zero Zout values instead of silently reporting them. The workflow also exposes ngspice operating-point and measurement log lines.

## Frozen boundaries and scope

- Reuse the already accepted C2 V2A/TMB drive levels: 3.8882 mVpk and 9.6977 mVpk.
- Preserve the original 20 nF C_VIB_DRY and existing dry/reverb input branches.
- Preserve the physical shared KA network and the Normal V1B load-cell candidate.
- Keep one common ±15 V rail pair.
- This remains a local V2B screening fixture, not a fully connected C2/TMB-to-output PASS.
- No original tube-reference acoustic, interaction, or transfer measurements are repeated.

## C2 run gates

Review DC operating regions and current balance first; then compare gain, phase, Zin, corrected Zout, transient output amplitudes, H2–H10 distortion and KA movement against the existing factory targets. A green CI run means the decks and analyzer completed; it does not by itself mean the circuit is accepted.

**No candidate PASS is claimed in this design note.**
