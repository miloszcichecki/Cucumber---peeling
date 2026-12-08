# MAINBOARD Variant 2 — top-side capacitor candidate R0.3

Date: 2026-12-08  
Repository: `miloszcichecki/Cucumber---peeling`  
Branch: `cab-fender-twin-bassman`

## Candidate file
- `MAINBOARD_VARIANT_2_TOPSIDE_CAP_CANDIDATE_R0.3_2026-12-08.kicad_pcb`
- Blob SHA: `9983284ebdcfcbdf30cfb34b6891d6157768b923`
- Derived from immutable partial routing R0.2, blob `71fa335a5bc046d1b3d9305eb411365e09605947`.
- 38 footprints, 155 pads, 20 F.Cu segments, 0 vias, 0 zones.
- Existing R0.2 tracks retained unchanged; no additional signal routing is claimed.

## C5/C6 mounting correction
C5 and C6 are now represented as **top-side, through-hole, horizontal/laydown candidates**:
- Part: SR PASSIVES `MPEM-4U7R20/100`.
- TME-listed body dimensions: 22 × 11.5 × 19.6 mm.
- Lead pitch: 20 mm; lead diameter: 0.8 mm; minimum lead length: 25 mm.
- PCB body envelope: 19.6 × 22.0 mm, with 11.5 mm nominal height above the board when laid down.
- Pads: 2.2 mm diameter, 1.0 mm drill, 20 mm pitch.
- Copper and mask layers: F.Cu/F.Mask only. No B.Cu copper is introduced.
- The previous underside-only direct-solder lands are not used in this candidate.

Source for component dimensions: TME product listing and SR PASSIVES MPEM dimension table:
- https://www.tme.eu/pl/details/mpem-4u7r20_100/kondensatory-foliowe-tht/sr-passives/
- https://panda-bg.com/datasheet/3066-120945-Polyester-Film-Capacitor-MPEM-SR-PASSIVES.pdf

## Placement observations requiring mechanical review
- C5 centre remains (35.6, 64.0) mm; C6 centre remains (35.6, 92.0) mm.
- Body envelope per capacitor: X=25.8…45.4 mm; C5 Y=53…75 mm; C6 Y=81…103 mm.
- Slot1 facing plane is X=24.8 mm, leaving 1.0 mm nominal plan-view clearance from the capacitor body. This is a geometric observation, **not** a verified insertion tolerance.
- C5/C6 body-to-neighbour clearances, solder-lead forming, the actual CAB-card insertion sweep, connector mating envelope, and rack stack height still require a physical/3D check. In particular, the capacitor body sits close to R4/R5 pad regions; do not treat the candidate as mechanically released.
- The 11.5 mm body height is the nominal component-side projection, not a measured assembly height including lead forming, tolerances or any restraint.

## Routing and fabrication status
- R0.2 partial signal routing is retained: INST_IN, INST_OUT, MODE_SELECTED and LINE_OUT.
- Pad-selection network, CAB_INPUT fanout, eight selector feeds, power distribution and remaining analog connections are still unrouted.
- No wire links have been added. They remain an emergency exception only after practical F.Cu routing options and placement changes are exhausted; six is not a target or a planned count.
- F.Cu only; no B.Cu, vias or zones.
- No KiCad parser/DRC, connectivity/airwire validation, Gerber/plot review, 3D assembly check or toner-transfer test is claimed.
- This is a **mechanical/electrical placement candidate**, not a fabrication-ready MAINBOARD.
