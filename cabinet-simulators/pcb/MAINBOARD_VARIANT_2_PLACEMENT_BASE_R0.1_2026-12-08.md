# MAINBOARD VARIANT 2 PLACEMENT BASE R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source Variant 1 PCB: `MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. New KiCad board file

`MAINBOARD_VARIANT_2_PLACEMENT_BASE_R0.1_2026-12-08.kicad_pcb`

This is a separate Variant 2 placement base created from the preserved R0.4 board. It does not overwrite or modify Variant 1.

## 2. Changes from Variant 1

- Preserved all 38 footprints and the existing electrical net definitions.
- Preserved the existing board outline, mounting-hole candidates, card-slot locations and the other component placements as a starting placement baseline.
- Replaced C5/C6 THT footprints with the new no-drill SMD-style copper-face direct-solder lands.
- C5 center: (35.6,64.0) mm; pad 1 LINE_HOT at (35.6,54.0), pad 2 LINE_HOT_AC at (35.6,74.0).
- C6 center: (35.6,92.0) mm; pad 1 LINE_COLD at (35.6,82.0), pad 2 LINE_COLD_AC at (35.6,102.0).
- Each capacitor has two 2.4 × 3.0 mm F.Cu surface lands on 20.0 mm pitch. No drilled holes are defined for the capacitor leads.
- Removed all inherited routing: 763 track segments removed; source contained no vias. This is deliberate because the old 0.15–0.20 mm routing cannot be reused or globally widened under the 1.00/1.00 mm fabrication rules.

## 3. What this file is — and is not

This file is a **placement base for the Variant 2 routing redesign**. It is not a routed PCB and is not suitable for printing, etching, assembly or electrical testing.

Current state:
- 38 footprints retained.
- 0 F.Cu track segments.
- 0 vias.
- Existing nets/pad assignments retained, including the four C5/C6 nets.
- All electrical connections are intentionally unrouted and must be completed from scratch.

The candidate's unchanged footprint placements are only a starting point. The full redesign still needs block redistribution and a legal single-sided routing plan. If the existing component placement cannot support 1.00 mm track width and 1.00 mm track-to-track edge clearance, components and/or the board outline must be deliberately revised.

## 4. Locked design constraints

- F.Cu only.
- Minimum track width 1.00 mm.
- Minimum track-to-track copper edge gap 1.00 mm.
- No B.Cu, vias or wire jumpers.
- Exactly one external physical 1P8T selector. Preferred feed connector: one 2×4 connector (two rows of four pins). Fallback 1: two separate four-pin connectors. Fallback 2: four separate two-pin connectors. Keep eight signals independent.
- Eight selector feeds remain electrically independent.
- PWR_0V and AGND remain separate.
- CAB-card local insertion path height limit remains 16.0 mm, checked against complete physical envelopes.

## 5. Immediate next engineering tasks

1. Confirm the direct-solder lead bend/landing geometry against the actual MPEM capacitor lead diameter.
2. Check C5/C6 body and solder-land clearances against all nearby copper, footprints and the Slot 1/2 CAB-card insertion envelopes.
3. Re-plan the board blocks, especially power entry/distribution, balanced line conditioning, CAB_INPUT fanout and the preferred single 2×4 selector connector.
4. Route +12V, -12V, PWR_0V, AGND and CAB_INPUT with widths based on verified current/voltage-drop needs.
5. Route all eight independent selector feeds to the preferred single 2×4 connector; only move to two 4-pin or four 2-pin connectors if mechanical/electrical checks prove the preferred connector unsuitable.
6. Route LINE_HOT, LINE_HOT_AC, LINE_COLD and LINE_COLD_AC to/from the C5/C6 lands, maintaining hot/cold symmetry.
7. Complete all remaining nets on F.Cu.
8. Run static copper-edge checks, KiCad DRC, 3D assembly review and card-edge clearance checks.

No routing completion, DRC pass, 3D collision-free result or fabrication readiness is claimed by this placement base.
