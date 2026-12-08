# RESTORE MASTER R4.02 — 2026-12-08 — card orientation corrected

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous restore master: R4.01
Previous commit: `1a94d578369ed9d31c9ffeffcdde64e4f9f779ea`

## 1. User-confirmed card orientation (authoritative)

- Daughtercard is **58 mm high × 175 mm deep**.
- 58 mm is vertical.
- 175 mm is front-to-back depth.
- Edge fingers are on the **175 mm-long lower edge**.
- Card inserts vertically downward into an upward-facing MAINBOARD socket.
- Do not interpret 175 mm as card height.

## 2. Current PCB mismatch discovered

In `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`:
- Board outline is X=0…58 mm, Y=0…175 mm.
- J1 is placed at (29,175), rotation 0°.
- Eight contacts are distributed along local X.
- This puts J1 on the 58 mm short edge, contrary to the intended long 175 mm lower edge.

## 3. Corrected J1 placement proposal

For the existing 1×8, 3.96 mm-pitch placeholder geometry, with X=0 as the lower insertion edge and positive X into the card:
- J1 origin proposal: (0.0,87.5) mm.
- Rotation proposal: 90°.
- Pads then run along Y, centred at 87.5 mm.
- Pad centres along Y: 73.64…101.36 mm at 3.96 mm pitch.
- Current pad size rotated gives X extent 0…5.5 mm, meeting the lower card edge.

See `CAB_FENDER_EDGE_FINGER_ORIENTATION_CORRECTION_R0.1.md` for coordinate derivation.

This is a proposed placement only. The PCB file was not edited because moving J1 without rerouting its eight nets would create a broken electrical board. A controlled KiCad edit and DRC are required.

## 4. Full vertical stack equation

`Hreq = Cs + 1.6 + Hc - Di + 58 + 3 + 5`

- Cs: floor-to-lowest-solder clearance below MAINBOARD.
- 1.6 mm: MAINBOARD thickness.
- Hc: connector height from MAINBOARD top to card seating datum.
- Di: card insertion depth.
- 58 mm: card vertical height.
- 3 mm: retainer comb thickness.
- 5 mm: clearance above comb to top cover.

At nominal 86.5 mm clear internal height:
`Cs + (Hc - Di) <= 18.9 mm`, before final tolerance allowance.

The connector height and insertion depth must be measured from the actual connector drawing or sample. Solder protrusion, fillets, insulation, fasteners and assembly tolerances must fit inside the bottom clearance.

## 5. Files
- `CAB_FENDER_EDGE_FINGER_ORIENTATION_CORRECTION_R0.1.md`: source PCB mismatch and corrected J1 coordinate proposal.
- `MECHANICAL_STACKUP_AND_CARD_ORIENTATION_CONFLICT_R4.01_2026-12-08.md`: historical analysis; its A/B orientation question is superseded by this master.
- `NOTCHED_RETAINER_4SLOT_INTERFACE_GAUGE_R0.1.scad`: historical coupon, not needed for retainer design.

## 6. Status
- Correct card orientation: **CONFIRMED**.
- J1 long-edge placement: **DEFINED, NOT APPLIED**.
- Eight net routes: **NOT REPAIRED**.
- DRC after corrected placement: **NOT RUN**.
- Connector seating height/insertion depth: **OPEN**.
- Full 2U mechanical fit: **NOT PASSED**.
- No PCB files or copper modified in this checkpoint.
- Fabrication release: **NOT AUTHORIZED**.
