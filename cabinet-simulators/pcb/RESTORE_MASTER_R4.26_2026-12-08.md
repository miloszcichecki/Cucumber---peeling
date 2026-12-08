# RESTORE MASTER R4.26 — first routing blockers documented
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`

## Previous checkpoint
R4.25 commit: `8089f0fa6e8446a9fc9e409017f561bedd474951`

## Preserved source
- MAINBOARD Variant 2 pad candidate: `cabinet-simulators/pcb/MAINBOARD_VARIANT_2_PAD_CANDIDATE_R0.2_2026-12-08.kicad_pcb`
- Source blob SHA: `115b539b527b44b581537253bba720f32e80fbde`
- This file remains untouched and unrouted (0 segments, 0 vias, 0 zones).

## Updated routing feasibility audit
- `cabinet-simulators/pcb/MAINBOARD_VARIANT_2_ROUTING_FEASIBILITY_R0.1_2026-12-08.md`
- Initial audit commit: `e740e4890b189f688522e672822825232967ae71`
- Latest audit extension commit: `ac5f2e1952afca8f7670f8709fbcf5e7f44e5009`
- Documents the J_SEL A/B row-order reversal: current approved pin assignment forces four pairwise crossings for direct one-layer routes. Lowest-impact A/B pad-pair swap is proposed but NOT applied because it changes the external harness pinout and needs user approval.
- Documents the INST_IN local escape obstruction: R1.2 AGND pad blocks the direct R1.1-to-U6.3 corridor. A 180-degree R1 orientation is proposed for a separate candidate, not applied.

## Rules retained
- F.Cu only; no B.Cu/vias/jumpers without approval.
- >=1.00 mm trace width and >=1.00 mm copper-edge clearance absolute minima; prefer 1.20–1.50 mm.
- Preserve robust pad annular rings; do not route between adjacent pads when their gap is <1.00 mm.
- Keep PWR_0V and AGND separate.
- Keep C5/C6 as approved underboard direct-solder F.Cu lands.

## Validation state
No production copper segments have been added. No KiCad CLI parse, DRC, Gerber/plot review, 3D mechanical validation, or physical etch test is claimed. This is a feasibility checkpoint, not a fabrication-ready MAINBOARD.

## Next
Resolve the J_SEL A/B pin-row assignment before routing the eight selector outputs. Test the R1 180-degree orientation and its connector-pad escape in a separate candidate. Then route one analog block at a time and verify each proposed track against every unrelated pad and existing track before committing it. Keep immutable source baselines and checkpoint at least every 15 minutes.
