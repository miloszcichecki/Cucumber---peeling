# RESTORE MASTER R4.25 — MAINBOARD Variant 2 routing feasibility audit
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`

## Previous master
R4.24 remains preserved:
- Commit: `8f7b0a45705341b6860b5e3a543abbea9efe3bd6`
- Home-etch rules: `HOME_ETCH_MANUFACTURING_RULES_R0.1_2026-12-08.md`
- Toner transfer coupon: `TONER_TRANSFER_ETCH_TEST_COUPON_R0.1_2026-12-08.kicad_pcb`

## Current MAINBOARD source candidate
- `cabinet-simulators/pcb/MAINBOARD_VARIANT_2_PAD_CANDIDATE_R0.2_2026-12-08.kicad_pcb`
- Source blob SHA: `115b539b527b44b581537253bba720f32e80fbde`
- 38 footprints, 155 pads, 28 named nets.
- 0 F.Cu segments, 0 vias, 0 zones. This remains an unrouted placement/pad candidate.
- Variant 1 baseline and Variant 2 placement baseline remain untouched.

## New R0.1 routing feasibility artifact
- `cabinet-simulators/pcb/MAINBOARD_VARIANT_2_ROUTING_FEASIBILITY_R0.1_2026-12-08.md`
- Commit: `e740e4890b189f688522e672822825232967ae71`
- The audit identifies a physical A/B row-order reversal between the four card-slot output pads and J_SEL. With current pin assignments, each A/B pair has reversed endpoint order and direct single-layer routes necessarily cross.
- The report proposes the lowest-impact possible remedy: swap A/B net assignments within each adjacent J_SEL pin pair. This changes the external harness pinout and is **not applied**; explicit user approval is required.
- The physical architecture remains one external 1P8T selector, not two selectors.

## Manufacturing constraints retained
- F.Cu only; no B.Cu, vias or wire links without approval.
- >=1.00 mm track width and >=1.00 mm copper-edge clearance absolute minima; 1.20–1.50 mm preferred.
- No neck-downs, hairline copper or routing between pad pairs with <1.00 mm copper-edge gap.
- Preserve robust annular rings.
- PWR_0V and AGND remain separate.
- C5/C6 retain the approved underboard direct-solder F.Cu lands.

## Validation state
Only the PCB source geometry and pad/net coordinates were inspected. No production tracks were added. No KiCad CLI parse, DRC, Gerber/plot review, 3D mechanical check, or physical etch test is claimed. This checkpoint is not a fabrication-ready board.

## Return instructions
Use the R0.2 PCB source as the immutable routing start point. Make every routing experiment in a separate candidate file. Resolve the J_SEL pin-row mapping before routing the eight independent selector feeds. Continue to create Restore Master checkpoints at least every 15 minutes of work.
