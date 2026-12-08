# MAINBOARD Variant 2 — pad geometry candidate R0.2
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source placement baseline: `cabinet-simulators/pcb/MAINBOARD_VARIANT_2_PLACEMENT_BASE_R0.1_2026-12-08.kicad_pcb`
Source blob: `46391ba5484c29ecc7fdf943ab8dc8d28357e915`

## What changed in this candidate copy
This is a separate PCB file. The original Variant 2 placement baseline and Variant 1 remain untouched.

| Footprint | Pad geometry | Drill | Nominal annular ring | Pitch / nominal edge gap |
|---|---:|---:|---:|---:|
| U6 DIP-8 | 1.50 × 1.50 mm | 0.80 mm | 0.35 mm radial | 2.54 mm / 1.04 mm |
| U7 DIP-14 | 1.50 × 1.50 mm | 0.80 mm | 0.35 mm radial | 2.54 mm / 1.04 mm |
| JP_PAD | 1.50 × 1.50 mm | 1.00 mm | 0.25 mm radial | 2.54 mm / 1.04 mm |
| J_SEL | 1.50 × 1.50 mm | 1.02 mm | 0.24 mm radial | 2.54 mm / 1.04 mm |
| J_SLOT1…4 (805 placeholder) | oval 2.10 × 2.60 mm | 1.50 mm | 0.30 mm minimum radial | 3.96 mm × 5.04 mm grid; 1.86 mm / 2.44 mm nominal edge gaps |

The 805 footprint's local pad X axis is the 3.96 mm contact pitch and local Y is the 5.04 mm row spacing. Its oval's narrow 2.10 mm axis is aligned with the 3.96 mm direction; the 2.60 mm long axis follows the 5.04 mm direction. The footprint is rotated 90° on the board, so this orientation is transformed with the footprint.

## Important correction to earlier clearance assumption
The actual 805 placeholder in the PCB has 3.96 mm contact pitch and 5.04 mm row spacing, not a 2.54 mm grid. With the original 2.20 mm square pads, nominal gaps are 1.76 mm along the 3.96 mm pitch and 2.84 mm along the 5.04 mm row spacing. In this candidate, 2.10 × 2.60 mm oval lands produce 1.86 mm and 2.44 mm respectively. The 805 pads are therefore not the tightest pad-clearance location; reducing their size is primarily an annular-land shape/solderability exploration, not a major routing-clearance fix.

## Manufacturing interpretation
- DIP and JP_PAD reductions implement the user's latest accepted direction.
- J_SEL is kept as one 2×4 connector and all eight nets remain independent. The 1.50 mm circular land candidate leaves 1.04 mm nominal pad-edge gap on the 2.54 mm grid. The 1.02 mm drill is retained from the current FCI candidate geometry; actual header pin fit and soldering tolerance still need a final check against the delivered component/drawing.
- The 805 holes remain Ø1.50 mm. The oval retains at least 0.30 mm nominal copper ring around that hole. It is not safe to narrow the oval to 1.50 mm while retaining a 1.50 mm hole.
- A one-sided/open copper land that does not surround a through-hole pin is **not** used in this candidate. On this single-sided, non-plated-through-hole fabrication route, such a shape would compromise dependable solder fillet and mechanical retention under card insertion/extraction loads. It can be evaluated only as a separate mechanical experiment after confirming how the connector pin is retained and soldered.
- The exact Hongqiwei 805 SKU and pin cross-section/recommended hole are still not independently confirmed. The PCB footprint remains explicitly a placeholder; do not fabricate the 805 interface from this candidate alone.

## Clearance arithmetic
At 2.54 mm pitch:
- 1.50 mm pad → 1.04 mm nominal pad-edge gap.
At the 805 grid:
- 2.10 mm pad axis at 3.96 mm pitch → 1.86 mm gap.
- 2.60 mm pad axis at 5.04 mm row spacing → 2.44 mm gap.

These are pad-to-pad distances only. They do not prove trace escape. No trace may be routed between adjacent pads when actual pad-edge gap is below 1.00 mm. The candidate still requires routing with ≥1.00 mm track width and ≥1.00 mm copper-edge clearance, with wider spacing preferred.

## Status / validation
- Separate candidate file created from the 38-footprint / 155-pad Variant 2 placement base.
- This candidate changes only pad dimensions/shapes for U6, U7, JP_PAD, J_SEL and J_SLOT1…4.
- No tracks, vias or zones have been added.
- No KiCad CLI parse, DRC, routing proof, connector fit check or 3D assembly validation has been run.
- Not fabrication-ready.
