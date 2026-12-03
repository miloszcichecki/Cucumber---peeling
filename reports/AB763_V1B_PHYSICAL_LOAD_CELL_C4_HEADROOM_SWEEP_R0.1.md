# AB763 V1B physical load-cell C4 — headroom sweep plan R0.1

**Date:** 2026-12-03  
**Status:** DIAGNOSTIC SWEEP — no candidate accepted  
**Parent:** `fb063c50448fb3471cbf1ab43f652ea1b76edc85`  
**Official models:** Central Semiconductor 2N5088 NPN and 2N5087 PNP

## Why this sweep exists

C3's integrated load-cell operating point had:
- KA = 2.178987 V;
- PN1 = 3.605087 V;
- NLOAD emitter = 3.503238 V;
- NLOAD base = 4.131927 V;
- NLOAD collector current = 1.319063 mA;
- PLOAD current = 1.307668 mA;
- NLOAD VCE = 0.101849 V.

The sink current is close to target, but the NPN is too close to saturation. The differential KA impedance fixture consequently reports only 1.681 kΩ at 1 kHz, not the 58.194 kΩ M-030 incremental target. Do not tune the AC shunt from this invalid operating region.

## Diagnostic change

C4 isolates the existing physical C3 load-cell network from the V2B gain stages. The test-only KA source holds the already measured 2.1726 V operating point; the differential AC source is oriented KA → PN1 so the reported port impedance has the expected positive phase for a passive resistance. No fixture source is a production component.

The sweep changes only:
- NLOAD base-divider top resistor: 270 kΩ, 280 kΩ, 290 kΩ, 300 kΩ, 310 kΩ;
- NLOAD emitter resistor: 470 Ω, 510 Ω, 560 Ω.

The existing PNP source network, 1 MΩ PN1 pull-up, base-bypass capacitor and 61.7 kΩ/100 µF AC shunt are held fixed. This is a diagnostic grid, not a component selection.

## Screening criteria

A candidate is only a provisional operating-point/impedance screen if all are true:
- NLOAD current within ±1% of 1.32478 mA;
- NLOAD VCE at least 0.5 V (headroom screen, not a device SOA qualification);
- differential impedance magnitude within ±1% of 58.1939 kΩ at 1 kHz.

The sweep also records 100 Hz and 10 kHz impedance and phase. A provisional screen is not a production PASS: full M-030/M-034 connected comparison, component tolerance corners, startup, maximum signal swing, transistor SOA/thermal checks and BOM/PCB review remain open.

## No design values frozen

No values are promoted to production BOM by this sweep. The ±15 V product topology is distinct from the original factory's 409 V plate supply. The old 15 V/100 kH V1B characterization fixture is not a production circuit.
