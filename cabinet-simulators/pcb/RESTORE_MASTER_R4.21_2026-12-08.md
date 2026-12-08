# RESTORE MASTER R4.21 — 2026-12-08 — static copper/pad geometry audit

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Parent checkpoint: `66e75660e4fe58197aaeaff1920e845f281dcf9f`
Audit commit: `36fa48ff56ef6ad14ad498a635761c31b84f71c0`

## New audit artifact
`cabinet-simulators/pcb/MAINBOARD_VARIANT_2_STATIC_PAD_GEOMETRY_AUDIT_R0.1_2026-12-08.md`

## Verified current Variant 2 board state
PCB: `cabinet-simulators/pcb/MAINBOARD_VARIANT_2_PLACEMENT_BASE_R0.1_2026-12-08.kicad_pcb`
Blob SHA: `46391ba5484c29ecc7fdf943ab8dc8d28357e915`

- 38 footprints.
- 155 pads.
- 0 F.Cu track segments.
- 0 vias.
- 0 copper zones.
- Therefore there are no existing track widths, track-to-track clearances or track-to-pad clearances to measure. This board is an unrouted placement base, not a routed PCB.

## Fixed-pitch pad gap calculations
- J_SLOT1…J_SLOT4 805 placeholders: 2.20 mm pad at 2.54 mm pitch → nominal 0.34 mm adjacent pad-edge gap.
- J_SEL FCI 2×4 candidate: 1.70 mm pad at 2.54 mm pitch → nominal 0.84 mm gap.
- JP_PAD 2×3: 1.80 mm pad at 2.54 mm pitch → nominal 0.74 mm gap.
- U6 DIP-8 / U7 DIP-14: 1.60 mm pad at 2.54 mm pitch → nominal 0.94 mm gap.
- Typical axial resistor pads: 1.60 mm pad at 10.16 mm pitch → nominal 8.56 mm gap.

These are fixed pad-geometry exceptions only. Do not route traces between adjacent pads in any sub-1.00 mm pair. Do not reduce pad dimensions simply to force a nominal clearance pass.

## Design rules unchanged
- F.Cu only.
- Track width ≥1.00 mm absolute minimum; wider preferred.
- Copper edge clearance ≥1.00 mm absolute minimum; larger preferred.
- No B.Cu, vias or jumpers without explicit approval.
- Keep PWR_0V separate from AGND.
- C5/C6 remain the approved underside direct-solder, no-drill lands.
- Preserve one external physical 1P8T selector and eight independent feeds.
- Connector hierarchy unchanged: one 2×4 first; two 4-pin only if needed; four 2-pin only as last resort.
- Do not change J_SEL footprint/hierarchy without a routing feasibility result.

## Next work
1. Build a realistic routing-corridor/escape study around the four 805 card interfaces.
2. Check +12V, -12V, PWR_0V and AGND distribution corridors, with rail widths based on verified current and voltage-drop needs.
3. Check C5/C6 direct-solder land escapes and matched LINE_HOT/COLD routing.
4. Check audio input/output blocks and DIP pad escapes.
5. Check whether all eight J_SEL signals can escape laterally and route without violating 1.00/1.00 mm minima.
6. Only after the feasibility study, decide whether to move components, revise the outline or test connector fallbacks.

## Validation / release state
- Static pad geometry audit committed.
- No track routing added or changed.
- No footprints or electrical nets changed.
- No KiCad CLI parse/DRC run.
- No 3D mechanical validation.
- Not fabrication-ready.

**R4.21 preserves the existing PCB placement base and records the first measured pad-geometry constraints before routing.**
