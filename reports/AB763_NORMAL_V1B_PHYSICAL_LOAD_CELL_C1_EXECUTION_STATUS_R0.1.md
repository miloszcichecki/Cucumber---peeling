# Physical Normal V1B load-equivalent cell C1 — execution status R0.1

**Date:** 2026-12-03  
**Branch:** `main`  
**Current disposition:** CORRECTED PHYSICAL DECK COMMITTED; VALIDATION RUN STILL REQUIRED

## Reference target

Accepted M-030 reference-only load target:
- DC current PN2 → KA: 1.324642 mA.
- Incremental plate-to-cathode resistance at 1 kHz: 58.194 kΩ.
- Shared KA network: physical 820 Ω / 25 µF.
- Original reference equivalent retains the tube-model interelectrode capacitances. Its behavioural current source and AC shunt are reference-analysis devices, not production components.

## What the previous successful artifact actually tested

Workflow runs 47143207993 and 47143217080 completed successfully, but their artifact is **not valid evidence for the corrected physical topology**. The second artifact (15744978743) reports:
- V(KA) = 2.17328 V;
- V(PN2) = 14.31819 V;
- current through the 1 kΩ emitter path = 1.12981 mA;
- DC current through the 62 kΩ shunt = 0.19589 mA;
- summed current = 1.32569 mA;
- impedance = 56.751 kΩ at 1 kHz and 49.683 kΩ at 10 kHz.

The nonzero 0.19589 mA shunt current proves that artifact came from the **earlier DC-connected 62 kΩ topology**. It predates the correction that inserts a physical 100 µF capacitor in series with the shunt. Therefore its operating point and impedance values must not be assigned to the corrected cell or used for acceptance.

## Corrected physical topology now committed

- Central Semiconductor 2N5088 with the official vendor model.
- Physical bias network: 247 kΩ / 100 kΩ divider and 10 kΩ base series resistor.
- Physical 1 kΩ emitter resistor referenced to shared KA.
- Physical 100 µF coupling capacitor in series with the 62 kΩ PN2-to-KA AC shunt, so the shunt carries no DC current.
- Physical shared KA network: 820 Ω / 25 µF.
- External DC current sources and 1 A AC injection are measurement instruments in the separate fixture only; none is part of the PCB cell.

Two corrections were committed:
1. Replaced the literal escaped newline in the SPICE deck with a real line break between C_RP_AC and R_RP. The previous text was not a trustworthy executable deck.
2. Removed `continue-on-error` from the workflow's measurement check. It now requires ngspice completion and all three impedance measurements plus the DC-current measurement to be present.

## Current execution state

- Deck commit: `e62bac93788f23872ecad57b157866bb5f25f277`.
- Strict workflow commit: `a1a573d8ed297375f27b066e522cd83ffc15594d`.
- No Actions run is currently returned for the corrected workflow commit. The old successful artifact is stale as explained above.
- **No physical-cell PASS is claimed.** The corrected deck must execute before its DC current and complex impedance can be assessed.

## Minimal decision test

One corrected official-model run is sufficient for the next decision. Use its already-generated AC sweep and inspect only:
- DC current through Q_LOAD against 1.324642 mA;
- `|Z|` and phase at 100 Hz, 1 kHz and 10 kHz against the M-030 reference load;
- the full existing sweep only if one of those points indicates a frequency-dependent mismatch.

Do not repeat the original M-030 reference measurements, and do not create another V1B topology candidate before this corrected result is available.
