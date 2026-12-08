# RESTORE MASTER R4.16 — 2026-12-08 — wide-copper toner-transfer routing policy

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Parent checkpoint: `ddf37f8e0d045c5a90f04ffc3912eb4b880da49c` (R4.15)
Policy commit: `dabd5eb64a46cc1851628856cd32fa73f2b14418`

## User-confirmed priority

- 1.00 mm F.Cu width is an absolute minimum, not a target.
- 1.00 mm copper-edge clearance is an absolute minimum, not a target.
- Use wider tracks and larger gaps wherever practical, prioritizing resistance to toner-transfer defects and etch undercut.
- Do not shrink geometry to preserve inherited placement; re-place blocks or revise outline within mechanical constraints.
- No B.Cu, vias or wire jumpers without approval.

## Preserved baseline

- Variant 1 `MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb` remains untouched.
- Variant 2 placement base remains `MAINBOARD_VARIANT_2_PLACEMENT_BASE_R0.1_2026-12-08.kicad_pcb`, previously verified at blob SHA `46391ba5484c29ecc7fdf943ab8dc8d28357e915`.
- R4.15 remains the prior restore checkpoint.
- No claim is made that Variant 2 has routing, DRC clearance, 3D assembly or fabrication validation.

## New engineering record

`VARIANT_2_WIDE_COPPER_TONER_TRANSFER_POLICY_R0.1_2026-12-08.md`

This records the user's width/spacing priority, routing hierarchy, geometry rules, validation requirements and implementation order.

## Findings carried forward

- The R4.15 Variant 2 board is still 38 footprints, 0 track segments, 0 vias.
- The eight selector-feed nets exist in the inherited electrical baseline, but the currently documented legacy placement/netlist uses one 2x4 connector. The approved architecture is two separate 4-signal sockets feeding one external physical 1P8T selector. Correct the Variant 2 placement and pad-level netlist before treating selector wiring as complete.
- Existing R0.3 routing scripts target a different older board, include sub-1.00 mm local tracks and are not directly reusable for Variant 2.
- The next actual PCB work is architecture/netlist reconciliation, component block re-placement for broad copper corridors, and then new F.Cu routing.

## Fabrication status

**NOT FABRICATION READY.** No new copper was added in this checkpoint. No KiCad CLI parse, DRC, 3D check, physical fit test or etch coupon validation was performed. This checkpoint is a restore point for the updated routing policy and findings only.
