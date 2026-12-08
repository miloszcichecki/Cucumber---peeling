# RESTORE MASTER R4.23 — 2026-12-08 — pad candidate R0.2

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Starting Restore Master: R4.22 at `e67c1f18db706e192f71e10b2c917e55397f7371`

## New candidate artifacts
- PCB: `cabinet-simulators/pcb/MAINBOARD_VARIANT_2_PAD_CANDIDATE_R0.2_2026-12-08.kicad_pcb`
- Audit: `cabinet-simulators/pcb/MAINBOARD_PAD_GEOMETRY_AUDIT_R0.2_2026-12-08.md`

## Candidate pad changes
- U6 DIP-8 and U7 DIP-14: 1.50 × 1.50 mm pads, Ø0.80 mm drill.
- JP_PAD: 1.50 × 1.50 mm pads, Ø1.00 mm drill.
- J_SEL: 1.50 × 1.50 mm pads, Ø1.02 mm drill; retain one 2×4 connector and eight independent feeds.
- J_SLOT1…J_SLOT4: oval 2.10 × 2.60 mm lands, Ø1.50 mm drill. Narrow axis follows 3.96 mm pitch, long axis follows 5.04 mm row spacing.

## Critical geometry correction
The 805 placeholder uses a 3.96 mm × 5.04 mm pin grid, not 2.54 mm. Its existing 2.20 mm square pads already have nominal edge gaps of 1.76 mm and 2.84 mm. The candidate ovals preserve a minimum 0.30 mm nominal annular ring around the current Ø1.50 mm drill. Exact connector pin dimensions and recommended hole are still unverified.

## Preserve / do not overwrite
- Original Variant 1 mounting candidate remains untouched.
- Original Variant 2 placement base remains untouched.
- Candidate PCB is a separate file and contains no tracks/vias/zones.

## Validation state
- 38 footprints and 155 pads inherited from baseline; pad shape/size updates only.
- No KiCad CLI parse/DRC, actual routing, physical mating test or 3D fit validation run.
- Candidate is not fabrication-ready.
- User's idea of a one-sided/open land is recorded but not implemented because it may weaken solder fillet and mechanical retention in a single-sided non-plated board.

R4.23 is the new restore point for the pad geometry candidate.