# ACTIVE RESTORE POINT R3.37 — PCB source audit and corrected continuation

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Parent checkpoint: R3.36
Authority: `ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`

## User's controlling scope

Finish the two boards as a matched, printable/fabricable pair:
1. Fender Twin + Bassman dual cabinet-simulation card;
2. cabinet MAINBOARD/backplane and selector/input-buffer interface.

Do not design the PSU PCB now. Defer power-source selection until at least one microphone card and the manipulation/control boards have been designed. Preserve provisional ±12 V rails and the 3-pin screw terminal interface only.

## Active repository source of truth

- Scope: `ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`
- This restore point: `ACTIVE_RESTORE_POINT_R3.37_2026-12-07.md`
- Circuit: `device-validation/CAB_FENDER_FULL_CASCADE_AC_R0.7.cir`
- Device deck: `device-validation/CAB_FENDER_FULL_CASCADE_TLE2074_TI_R0.4.cir`
- Cabinet card manifest: `pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv`
- Cabinet card placement/ground constraints: `pcb/CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md`
- Preliminary MAINBOARD functional definition: `pcb/MAINBOARD_CABINET_BACKPLANE_DESIGN_R0.1.md`
- BOM: `CAB_FENDER_BOM_PRE_PCB_R0.8.md`
- Detailed CAD preflight: `pcb/PCB_SOURCE_AUDIT_CABINET_CARD_MAINBOARD_R0.1.md`
- Prior electrical checkpoint: `RESTORE_POINT_R3.35_2026-12-07.md`

## Verified findings in this work package

- CSV inventory: 112 rows = 67 filter resistors + R68 ground link, 26 signal capacitors + 10 bypass capacitors + 2 bulk capacitors, five TLE2074AIN packages, one temporary J1 2×8 placeholder. This agrees with the cabinet-card portion of BOM R0.8.
- U6 TLE2071AIP, 1 MΩ input resistor, and its local bypass/bulk parts belong to MAINBOARD and are not in the cabinet-card manifest.
- The existing automatic placement script is not releasable: it produces no tracks, selects two copper layers despite single-sided intent, and its IC parser confuses channel-local pin labels with physical DIP14 pad numbers. Its J1 footprint is only a generic 2×8 socket placeholder, not a verified mating card-edge contact.
- Current environment has no `pcbnew` or `kicad-cli`; no KiCad board generation or ERC/DRC result is claimed.
- No native KiCad schematic, fully routed PCB, 1:1 artwork, drill file or fabrication-ready package has been verified in the repository at this checkpoint.

## Status

| Item | Status |
|---|---|
| R0.7 Twin/Bassman nominal analytical response | PASS per R3.35 |
| Practical LF tolerance screen | PASS within the practical tolerance policy, Bassman spread disclosed |
| Full cascade ngspice/finite-device release validation | OPEN per R3.35 |
| Cabinet card net/component inventory | SOURCE MANIFEST EXISTS; count reconciled |
| Cabinet card schematic | NOT YET CREATED |
| Cabinet card routed PCB | NOT YET CREATED |
| MAINBOARD schematic | NOT YET CREATED |
| MAINBOARD routed PCB | NOT YET CREATED |
| Connector physical selection/pinout | OPEN |
| ERC/DRC | NOT RUN |
| Print/drill/etch outputs | NOT CREATED |
| PSU PCB | DEFERRED, OUT OF CURRENT SCOPE |
| Microphone/manipulator boards | FUTURE PHASE |

## Mandatory next work — no restart

1. Correct the physical TLE2074AIN DIP14 mapping and build a machine-checkable source netlist for all 20 amplifier sections.
2. Reconcile all passive connections and values directly against R0.7 deck; flag any differences before drawing.
3. Freeze a buildable card connector arrangement from a real TME-sourced connector drawing, or explicitly design a THT socket/header interface that is mechanically reproducible. Do not leave a placeholder in a fabrication package.
4. Create cabinet card schematic and route the cabinet card PCB.
5. Create MAINBOARD schematic and route its four-slot backplane, selector and input buffer PCB to match the card pinout.
6. Verify all cross-board nets, grounding, switch mapping, mechanical fit, mounting and service access.
7. Run ERC/DRC in a KiCad-capable environment; resolve all relevant errors.
8. Export 1:1 copper artwork, mirrored toner-transfer PDFs/SVGs, drill data, assembly drawing and BOM.
9. Only when both boards are complete, verified and their file manifest is checked, issue the next restore point marking the matched pair complete.

## Restore procedure

Every future conversation must begin from `ACTIVE_PROJECT_STATE.md`, then read this restore point and the exact authoritative sources above. Do not combine old R0.x/R1.x restore specifications with this current checkpoint unless specifically cited here.
