# ACTIVE RESTORE POINT R3.38 — HONGQIWEI 805 connector family selected

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Authority: user instruction and clarification 2026-12-07.
Previous checkpoint: R3.37.

## Immediate project scope — unchanged

Finish as one matched pair:
1. Fender Twin + Bassman dual cabinet-simulation card PCB;
2. cabinet MAINBOARD/backplane PCB with four card positions, selector and input buffer.

Do not design the PSU PCB. Defer power architecture until the microphone card and manipulation/control boards have been developed. Preserve provisional ±12 V rails and the 3-position screw-terminal power interface only.

## Connector decision updated

The user specifies **HONGQIWEI 805 series, 3.96 mm pitch**, AliExpress, for the daughtercard-to-MAINBOARD sockets. This supersedes all 2.54 mm connector proposals and the generic J1 placeholder as the active mechanical direction.

Read:
- `pcb/HONGQIWEI_805_CONNECTOR_DECISION_R0.1.md`

The family listing indicates multiple contact-count variants (8–72 pins). The exact variant, contact-side arrangement, slot width/accepted PCB thickness, body/tail dimensions, pin numbering and insertion depth are still OPEN. Do not infer the physical geometry from the family name. Do not freeze the footprint, edge-contact artwork or card outline until the exact AliExpress option/drawing is identified.

The active electrical signal budget remains eight conductors: +12V, -12V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT, AGND. The previous “2×8 physical arrangement” must be checked against the actual 805 option; 16P is not automatically 2×8.

## Source of truth

- `ACTIVE_PROJECT_STATE.md`
- `ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`
- `ACTIVE_RESTORE_POINT_R3.37_2026-12-07.md` for prior CAD source audit
- `pcb/HONGQIWEI_805_CONNECTOR_DECISION_R0.1.md`
- `device-validation/CAB_FENDER_FULL_CASCADE_AC_R0.7.cir`
- `device-validation/CAB_FENDER_FULL_CASCADE_TLE2074_TI_R0.4.cir`
- `pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv`
- `pcb/CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md`
- `CAB_FENDER_BOM_PRE_PCB_R0.8.md`
- `CAB_FENDER_2X8_INTERFACE_AND_GROUNDING_R0.1.md`
- `pcb/MAINBOARD_CABINET_BACKPLANE_DESIGN_R0.1.md`
- `pcb/PCB_SOURCE_AUDIT_CABINET_CARD_MAINBOARD_R0.1.md`

## Verified current status

- CSV cabinet-card inventory: 112 rows, reconciled to BOM: 67 filter resistors + R68 ground link, 26 signal caps, 10×100 nF bypass, 2×10 µF bulk, five TLE2074AIN packages, one temporary J1 connector placeholder.
- Existing placement generator is not releasable: no tracks, incorrect two-layer setting for single-sided intent, and invalid channel-local-to-package pad mapping for TLE2074AIN.
- No native KiCad schematic, routed board, verified ERC/DRC, drill file or 1:1 toner-transfer artwork has been verified.
- KiCad CLI/pcbnew unavailable in the current execution environment during previous check.

## Next action

1. Obtain the exact HONGQIWEI 805 AliExpress option chosen by the user or a clear photograph/link showing its pin-count variant.
2. Extract its drawing/mechanical dimensions and establish the real mating card thickness and contact-side arrangement.
3. Correct the card connector electrical/pad mapping and verify physical TLE2074AIN DIP14 pad assignments.
4. Create and route the cabinet card PCB and matching four-slot MAINBOARD with the exact same connector interface.
5. Verify the complete pin map, selector mapping, ground topology, mechanical fit and all copper routes.
6. Run KiCad ERC/DRC in a capable environment and export true-scale, mirrored copper artwork and drill/assembly documentation.
7. Only then mark the two-board pair complete and issue the next restore point.

## Restore rule

Resume only from `ACTIVE_PROJECT_STATE.md` and this active R3.38 checkpoint. Older restore points are historical evidence, not independent active specifications.
