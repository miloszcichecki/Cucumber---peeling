# Mechanical stack-up and daughtercard orientation conflict — R4.01

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Date: 2026-12-08
Status: **mechanical hold — do not release chassis or card mounting geometry**

## 1. User's corrected vertical stack requirements

The 2U enclosure must accommodate the complete assembly from the inside floor to the inside of the top cover:

1. clearance below MAINBOARD for THT solder joints and lead protrusions;
2. MAINBOARD support clearance / installed height (this is the same physical gap if the board is supported directly above the floor; do not double-count it);
3. MAINBOARD laminate thickness: 1.6 mm;
4. connector body height from MAINBOARD top surface to card seating/opening datum;
5. card height above the seated edge, accounting for how far the card tongue enters the connector;
6. retainer comb thickness: **3 mm**;
7. clearance from comb top to inside top cover: **5 mm**.

The comb is user-defined. No further comb design is required here.

## 2. Confirmed PCB geometry from the current KiCad source

File: `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`

- Edge.Cuts rectangle: X = 0…58 mm, Y = 0…175 mm.
- PCB thickness: 1.6 mm.
- Edge-finger footprint J1 origin: (29, 175) mm.
- J1 is located on the Y=175 mm edge.
- The edge-finger footprint spans approximately 27.72 mm across X (pad centres from -13.86 to +13.86 mm relative to footprint origin).
- The agreed 805 socket family is approximately 53 mm long, which is consistent with mating along the 58 mm short edge.

Therefore, the actual card-edge mating edge in the current PCB file is the **58 mm edge**. If that edge is the lower edge inserted into an upward-facing MAINBOARD socket, the card extends away from that edge along the **175 mm dimension**. In that installation, the vertical daughtercard height is 175 mm, not 58 mm.

This conflicts with the earlier mechanical assumption that the card is 58 mm vertical and 175 mm front-to-back.

## 3. Why this is a blocking conflict for a 2U enclosure

Standard 2U external height is 88.9 mm. With assumed 1.2 mm top and bottom sheet, estimated clear internal height is 86.5 mm (sensitivity 85.9–86.9 mm).

If the card is inserted by its current J1 edge and therefore stands 175 mm tall, it cannot fit in a 2U vertical envelope. This is not a small stack-up tolerance issue; the card height alone exceeds the available internal height.

If the intended installed vertical card dimension really is 58 mm, then the mating edge must be the 175 mm edge, or the PCB / connector orientation must be changed. The present PCB places J1 on the 58 mm edge, so the current file does not describe that intended arrangement.

## 4. Correct stack-up equation once card orientation is resolved

Let:
- (H_i) = measured internal chassis height;
- (C_s) = required free space below MAINBOARD for solder joints and lead protrusions;
- (T_m) = MAINBOARD thickness = 1.6 mm;
- (H_c) = connector height from MAINBOARD top surface to the card seating/opening datum;
- (D_i) = card insertion depth below that seating datum;
- (H_k) = vertical card dimension from its inserted edge to its top edge;
- (T_r) = retainer comb thickness = 3.0 mm;
- (C_t) = clearance above comb to top cover = 5.0 mm.

Required internal height:

[
H_{req}=C_s+T_m+H_c-D_i+H_k+T_r+C_t
]

Fit condition:

[
H_{req}leq H_i
]

Use nominal (H_i=86.5) mm only for preliminary budgeting; final fit must use measured clear internal height and tolerances.

### Conditional budget if the intended card height is 58 mm

With (H_k=58), (T_r=3), (C_t=5), and (T_m=1.6):

[
C_s+(H_c-D_i)leq86.5-58-3-5-1.6=18.9	ext{ mm}
]

Illustrative allocation only:
- If (C_s=3) mm, connector effective height (H_c-D_i) may be at most 15.9 mm.
- If (C_s=4) mm, it may be at most 14.9 mm.
- If (C_s=5) mm, it may be at most 13.9 mm.

These are ceilings before additional manufacturing/tolerance allowance. They do not prove that the 805 connector fits.

### If the current J1 edge is the inserted edge

Then (H_k=175) mm and the card alone exceeds the 86.5 mm nominal internal height. The assembly fails the 2U envelope before adding the connector, MAINBOARD, solder clearance or retainer.

## 5. Connector data limitation

The current 805 footprint is explicitly a placeholder. Seller-level dimensions (approximately 53 × 8.7 × 16.3 mm) do not define:
- vertical projection from MAINBOARD top surface to card seating datum;
- card insertion depth;
- socket seating datum;
- actual connector orientation or tail projection.

Do not substitute one of the overall dimensions for (H_c) without a manufacturer drawing or a physical sample measurement.

## 6. Bottom-side solder clearance

The required (C_s) is the distance from the inside chassis floor to the lowest solder joint / lead protrusion under MAINBOARD, including:
- lead protrusion below solder fillet;
- solder fillet height;
- safety clearance to chassis;
- insulation or support hardware if used;
- manufacturing and assembly tolerance.

Do not count the standoff height again if it is simply the physical means of creating this same floor-to-board gap. Keep metal solder joints and clipped leads clear of the chassis; no assumption of chassis insulation is made.

## 7. Mechanical disposition

- User-defined retainer: 3 mm thick, approximately 30 mm wide; 2 mm notches; 5 mm cover clearance.
- Retainer design work: **not required** beyond including its 3 mm vertical thickness in stack-up.
- MAINBOARD: 1.6 mm thickness confirmed.
- Daughtercard outline: 58 × 175 mm confirmed from Edge.Cuts.
- J1 edge-finger location: Y=175 mm edge confirmed.
- Actual installed card vertical orientation: **CONFLICT / NOT RESOLVED**.
- 805 connector vertical projection and insertion depth: **NOT VERIFIED**.
- Solder clearance below MAINBOARD: **not yet allocated**.
- Full 2U vertical stack: **NOT PASSED**.
- Do not add MAINBOARD mounting holes or issue fabrication release until the card-orientation conflict is resolved.

## 8. Required decision before proceeding

Resolve which of these is intended:
- **A:** the 58 mm edge is inserted into the upward-facing socket; card then stands 175 mm tall. This is incompatible with a 2U-high enclosure.
- **B:** the card stands 58 mm tall and 175 mm is front-to-back; then the mating edge must be along the 175 mm side, which is not where J1 is placed in the current KiCad file.
- **C:** another explicit orientation/connector arrangement is intended; it must be represented by a dimensioned assembly datum before the chassis stack can be finalized.
