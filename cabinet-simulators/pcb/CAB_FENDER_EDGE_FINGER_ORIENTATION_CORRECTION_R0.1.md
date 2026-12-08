# CAB-FENDER edge-finger orientation correction R0.1

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Date: 2026-12-08
Status: **placement correction defined; PCB routing not yet changed**

## 1. Correct physical orientation (user-confirmed)

- Daughtercard size: 58 mm high × 175 mm front-to-back.
- The 175 mm dimension is depth, not height.
- The edge-finger contact row must be on the **175 mm-long lower edge**.
- Daughtercard is vertical and plugs downward into the upward-facing MAINBOARD socket.
- The vertical stack uses the 58 mm card height.

## 2. Current KiCad source is inconsistent with this orientation

File: `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`

- Edge.Cuts: X=0…58 mm, Y=0…175 mm.
- J1 is currently at (29,175), rotation 0°.
- Its eight pads are distributed along local X, with centre coordinates from -13.86 to +13.86 mm.
- Thus the contact row currently lies on the 58 mm short edge at Y=175, not on the 175 mm-long edge.
- This is a genuine PCB placement/orientation mismatch with the user's mechanical definition.

## 3. Corrected placement target for review

Use the long lower edge X=0 as the insertion edge, with the board extending into positive X and the 58 mm height in X. Y is the 175 mm front-to-back direction.

For the existing 1×8, 3.96 mm-pitch placeholder footprint, a geometrically consistent initial placement is:

- J1 origin: **(0.0, 87.5) mm**
- J1 rotation: **90°**
- The local pad row then runs parallel to Y, centred at Y=87.5 mm.
- Local pad Y=-2.75 mm becomes global X=+2.75 mm; with the current 5.5 mm pad dimension rotated into X, the finger pads span X=0…5.5 mm and meet the X=0 card edge.
- Pad centre positions along Y become 73.64, 77.60, 81.56, 85.52, 89.48, 93.44, 97.40 and 101.36 mm.
- The pad row occupies approximately Y=72.24…102.76 mm (including 2.8 mm pad width).

This is a coordinate proposal based on the existing placeholder pad geometry, not a released footprint. Verify KiCad rotation convention and edge-finger dimensions in the actual board editor before fabrication.

## 4. Electrical routing impact — do not just move J1

Moving and rotating J1 changes all eight pad locations. Existing tracks and vias connected to the old pad coordinates cannot be assumed to remain connected.

Required PCB correction sequence:
1. Move/rotate J1 to the long lower edge using the proposed datum.
2. Reconnect all eight nets to the new pad locations without changing net assignments.
3. Preserve the approved one-sided routing constraints and clearances.
4. Re-run KiCad DRC and explicitly check zero unconnected pads.
5. Check edge-finger copper/mask geometry and connector insertion direction.
6. Re-check the physical fit against the actual 805 socket orientation and card thickness.
7. Update the card placement report and mechanical stack datum.

No PCB geometry, copper, tracks, pads or footprint coordinates have been changed by this note.

## 5. Corrected mechanical stack definition

The vertical card dimension is **58 mm**. The 175 mm dimension runs front-to-back.

For the user-defined retainer:
- 3 mm comb thickness;
- approximately 30 mm width;
- approximately 2 mm notches;
- 5 mm clearance from comb top to inside top cover.

The complete vertical budget must be calculated from the inside floor:
`Hreq = Cs + 1.6 + Hc - Di + 58 + 3 + 5`
where:
- Cs = floor-to-lowest-solder clearance below MAINBOARD;
- 1.6 = MAINBOARD laminate thickness;
- Hc = connector height from MAINBOARD top to card seating datum;
- Di = insertion depth of the card into the socket;
- 58 = card vertical dimension;
- 3 = comb thickness;
- 5 = comb-to-cover clearance.

At nominal internal height 86.5 mm:
`Cs + (Hc - Di) <= 18.9 mm`
before manufacturing/tolerance allowance.

Do not double-count the support/standoff height separately if it is the same floor-to-board gap represented by Cs. Include solder protrusion, solder fillet, insulation, fastener and assembly tolerance in the bottom clearance assessment.

## 6. Status

- User's intended card orientation: **CONFIRMED**.
- Current J1 location: **INCORRECT FOR INTENDED ORIENTATION**.
- Corrected J1 target: **DEFINED FOR REVIEW**.
- J1 tracks/routing: **NOT YET REPAIRED**.
- KiCad DRC after correction: **NOT RUN**.
- 805 socket vertical projection / insertion depth: **NOT VERIFIED**.
- Complete 2U stack: **NOT PASSED**.
- Fabrication release: **NOT AUTHORIZED**.
