# RESTORE POINT R3.22 — WIMA FKP2 2.5% Bassman cap candidate validated

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Previous checkpoint: RESTORE_POINT_R3.21_2026-12-06.md
Workflow run: 47714613345 — SUCCESS
Workflow commit: afcfb1845b0dcc61dda10291074aa27e09bb25c7

## Completed
- Tested five Bassman upper-band 10 nF capacitors at a practical THT polypropylene film/foil grade ±2.5%.
- Candidate: WIMA FKP2D021001I00HSSD, 10 nF, 100 VDC/63 VAC, 5 mm lead spacing, THT radial.
- Positions: C_B1_OUT, C_B2_INV, C_B2_OUT, C_B3_OUT, C_B4_OUT.
- 512-sample Monte Carlo and candidate-map OAT passed.
- Run 47714613345 completed SUCCESS.

## Results
Bassman:
- 2.5% candidate full response envelope: −0.651 to +0.657 dB.
- 1 kHz gain range: −0.290 to +0.315 dB.
- Compared with 1% cap candidate: −0.651 to +0.636 dB full envelope and −0.279 to +0.302 dB at 1 kHz.
- Difference in worst positive sample tail: only +0.021 dB.

Twin unchanged:
- Full response envelope −0.640 to +0.633 dB.
- 1 kHz gain −0.155 to +0.189 dB.

## Procurement evidence
- Mouser Europe reports 1,464 pcs in stock and €0.815 each at qty 1 / €0.551 each at qty 10.
- Reichelt reports €0.31 gross each, "ab Lager".
- These are price/stock snapshots; refresh before purchase.
- The 1% Vishay MKP1837 option found in research is marked "Not for New Designs", so it is not preferred for the production BOM.

## Decision
Provisionally select WIMA FKP2D021001I00HSSD ±2.5% for the five Bassman upper-band 10 nF positions. This gives nearly the same sampled envelope as ±1% while avoiding the obsolete precision-capacitor option. Verify final footprint/clearance and refresh supplier stock/pricing before BOM lock.

## Detailed report
BASSMAN_UPPER_BAND_TOLERANCE_REFINEMENT_R1.3.md

## Scope lock
Only Twin Reverb 2x12 Jensen C12N open/semi-open cabinet response and Tweed Bassman 5F6-A 4x10 Jensen P10R enclosure response. No microphone modelling; microphones remain a separate future card. No room/ambience/reverb or other cabinet families. Shared ±12 V / 0 V; THT passives preferred; no selector/buffer design until both cabinet modules are complete.

## Status
Tolerance and provisional procurement refinement is progressing. Neither cabinet is complete or production-signed-off. TLE2074 model authentication, device-level validation, physical speaker/cabinet response validation, final schematic, full priced BOM, PCB and hardware testing remain open.
