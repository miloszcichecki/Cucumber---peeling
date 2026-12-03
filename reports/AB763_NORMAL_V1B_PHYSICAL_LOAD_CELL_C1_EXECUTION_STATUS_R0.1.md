# Physical Normal V1B load-equivalent cell C1 — execution status R0.2

**Date:** 2026-12-03  
**Branch:** `main`  
**Current disposition:** CORRECTED DIFFERENTIAL MEASUREMENT DECK COMMITTED; EXECUTION PENDING

## Reference target

Accepted M-030 reference-only load target:
- DC current PN2 → KA: 1.324642 mA.
- Incremental plate-to-cathode resistance at 1 kHz: 58.194 kΩ.
- Shared KA network: physical 820 Ω / 25 µF.
- Original reference equivalent retains the tube-model interelectrode capacitances. Its behavioural current source and AC shunt are reference-analysis devices, not production components.

## Physical candidate currently under test

- Central Semiconductor 2N5088 with the official vendor model.
- Physical bias network: 247 kΩ / 100 kΩ divider and 10 kΩ base series resistor.
- Physical 1 kΩ emitter resistor referenced to shared KA.
- Physical 100 µF coupling capacitor in series with the 62 kΩ PN2-to-KA AC shunt, so the shunt carries no DC current.
- Physical shared KA network: 820 Ω / 25 µF.
- External DC current sources, plate feed and AC injection are measurement-fixture instruments only, never production PCB components.

## Corrected-deck execution history

The strict workflow completed successfully on run [47144728925](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47144728925), commit `a1a573d8ed297375f27b066e522cd83ffc15594d`. However, inspection of its artifact found a second measurement-fixture defect:

- The deck injected 1 A AC from ground into PN2 and measured `V(PN2)`, although the required quantity is the differential PN2-to-KA port impedance.
- `I_TOTAL` was calculated from the emitter resistor, so it measured emitter current rather than the specified collector current PN2 → KA.
- The recorded operating point had `V(PN2,Q_E)=0.18997 V`; this is a low collector-emitter headroom condition and must be reassessed with the corrected measurement.

The previous artifact's 4.075 kΩ at 1 kHz and 1.327402 mA emitter-current result are **not accepted as the V1B differential impedance/current measurements**. The workflow's earlier green status checked only that output strings existed; it did not establish electrical acceptance.

## Latest measurement-fixture correction

Commit: `1df77b0eeed127585bf1baa4b8fbe41951531c4f`

The deck now:
1. Injects 1 A AC directly between KA and PN2 (`I_TEST KA PN2`).
2. Measures differential impedance as `V(PN2,KA)`.
3. Adds a 1 Ω collector sense resistor in the separate test fixture and measures collector current from its voltage drop.
4. Reports emitter current separately and prints collector-emitter voltage for headroom review.

This is a measurement-fixture correction, not a new production topology. The updated deck has not yet produced a verified Actions artifact.

## Acceptance gate

Do not claim PASS until one run of the latest deck is inspected and all of the following are satisfied:
- Collector current PN2 → KA is compared with 1.324642 mA (not emitter current).
- Differential `|Z(PN2,KA)|` and phase are compared with the M-030 reference at 100 Hz, 1 kHz and 10 kHz.
- The transistor has adequate collector-emitter headroom and is not operating in saturation.
- The full sweep is inspected only if one of those points indicates a frequency-dependent mismatch.

Do not repeat the original M-030 reference measurements, and do not build another V1B candidate or proceed to the analogous V1A cell before this corrected result is available.

## Historical artifact disposition

Runs 47143207993 / 47143217080 are stale for the corrected AC-only shunt topology: their artifact includes 0.1959 mA DC through the old DC-connected 62 kΩ shunt. Run 47144728925 uses the corrected physical capacitor/shunt topology but has the measurement-fixture defects documented above. Neither artifact is acceptance evidence.
