# RESTORE POINT R3.28 — cost-first low-quantity procurement policy

Date: 2026-12-07
Branch: cab-fender-twin-bassman
Previous restore point: RESTORE_POINT_R3.27_2026-12-07.md
Previous restore commit: 0e12542a8a817c68ba65a6aec4a9cf6f8d489a1c
Engineering report commit: 86e40a8c8dd2c5beb6afc4157f30ac350a168f1f

## Completed
- Replaced industrial-MOQ-first sourcing with a low-quantity, landed-cost procurement policy.
- Established default 1% metal-film resistors and 5% capacitors unless measured/simulated sensitivity justifies tighter tolerances.
- Set practical order quantity to design count plus 2 spares / about 20%, not 100 pieces.
- Set provisional screening targets: ordinary 1% axial resistor <= €0.10 target / €0.15 exception; 0.1% precision axial <= €0.30 target unless circuit benefit justifies more.
- Identified practical exact-value Bassman 5.62 kΩ alternatives: Yageo MFR-25FRF52-5K62RES and MFR-25FTE52-5K62RES, 1%, 0.25 W THT, DigiKey Poland listing €0.09 each in cut tape with stock shown.
- No electrical substitution accepted yet; paired simulation and tolerance revalidation are required before baseline changes.
- Full rules and evidence are in COST_FIRST_COMPONENT_PROCUREMENT_POLICY_R0.1.md.

## Scope lock
Only Twin Reverb 2x12 Jensen C12N open/semi-open cabinet response and Tweed Bassman 5F6-A 4x10 Jensen P10R enclosure response. No microphone modelling, room/ambience/reverb or other cabinet families. Shared ±12 V / 0 V; THT passives preferred; no selector/buffer design until both cabinet modules are complete.

## Status
Procurement policy now cost-first and low-quantity. Bassman enclosure LF response remains OPEN / NOT FROZEN. Neither cabinet is complete or production-signed-off. Remaining gates include acoustic enclosure validation, low-cost tolerance revalidation, official TLE2074/device validation, complete priced BOM, final schematics, PCB and hardware testing.
