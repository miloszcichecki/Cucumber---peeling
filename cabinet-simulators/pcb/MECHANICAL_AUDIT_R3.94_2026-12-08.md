# MECHANICAL AUDIT R3.94 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Basis: `RESTORE_MASTER_R3.93_2026-12-08.md`
Status: mechanical review only; NOT a fabrication release.

## User-approved arrangement recovered from prior project discussion

- Four CAB cards stand vertically.
- Card planes are parallel to the enclosure side walls and perpendicular to the enclosure bottom/front panel.
- Cards are inserted and removed vertically from above.
- Slot axes are on a common connector line.
- Adjacent slot-axis pitch: 26.6 mm. With 1.6 mm card laminates this leaves 25.0 mm clear between adjacent card planes.
- MAINBOARD nominal candidate envelope: 140 x 170 mm.
- Slot connector centers in MAINBOARD R0.3: X = 24.0, 50.6, 77.2, 103.8 mm; Y = 137.0 mm.
- Card edge interface: one active 1x8 finger row on F.Cu; the second 805 spring row is electrically unused.
- Mainboard is single-sided F.Cu; no vias or B.Cu tracks/zones.

## Verified current PCB geometry

### MAINBOARD R0.3
- Edge.Cuts rectangle: 140 x 170 mm.
- No NPTH mounting holes are defined in the current export (the checkpoint also records an empty NPTH drill file).
- Four HONGQIWEI 805 16P placeholder footprints are at the slot centers listed above.
- Electrical DRC report: 0 violations, 0 unconnected pads, 0 footprint errors. This does not validate mechanical fit.

### CAB-FENDER card currently present in the branch
File: `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`
- Actual Edge.Cuts rectangle: 58 x 175 mm.
- J1 is located at X=29 mm, Y=175 mm.
- Eight F.Cu fingers are 2.8 x 5.5 mm, pitch 3.96 mm; the pads reach the board edge.
- Thus 5.5 mm is the present exposed contact-pad length in the PCB model. It is not a verified insertion depth or connector spring engagement height.

## Blocking dimensional conflict — do not silently resolve

Prior user-approved hard card envelope recovered from project discussion: 120 x 58 mm, with a 5 mm mounting zone.

The currently committed CAB-FENDER R07 board is 58 x 175 mm. Its component placement extends to approximately Y=151 mm, so simply shortening Edge.Cuts to 120 mm would cut through the existing populated/routed layout. The 58 x 175 mm outline is therefore not interchangeable with the earlier 120 x 58 mm requirement. The R3.93 restore master does not document a user-approved change of that hard envelope.

Mechanical work must use the user-approved 120 x 58 mm envelope unless a later explicit user decision supersedes it. The CAB-FENDER component placement/routing must be reconciled with that envelope before a final card outline, top guide or chassis mounting pattern can be released.

## 805 connector data — provisional external listing only

A currently found 16P 805-series listing states:
- overall size: 53 x 8.7 x 16.3 mm,
- mounting-hole spacing: 46 mm,
- contact pitch: 3.96 mm.

Source: https://www.harfington.com/en-ca/products/p-1311300

This is seller catalogue data, not a manufacturer-controlled drawing for the exact delivered HONGQIWEI 805 part. Treat the 46 mm hole spacing and 16.3 mm height as provisional until checked against the actual connector in hand. Do not drill the carrier/backplane from this listing alone.

## Mechanical checks still required

1. Reconcile CAB-FENDER R07's 58 x 175 mm outline and populated area with the 120 x 58 mm hard card envelope.
2. Model the complete insertion/removal swept volume of each card, not only its final seated position. The path must clear all MAINBOARD components, connector bodies, solder tails, cable plugs and wires along the full card depth.
3. Establish the exact card datum at the connector mouth and measure the actual 805 contact engagement depth. Keep the existing 5.5 mm finger length as a current PCB fact only; do not infer spring engagement from it.
4. Verify the 805 housing height, hole spacing, board seating height and card retention against the delivered connector.
5. Add rack/chassis mounting holes only after the actual enclosure mounting datum and available edge margins are fixed. The present MAINBOARD has no mounting-hole pattern.
6. Verify the 2U vertical stack-up using actual enclosure clear height, base/top plate thickness, standoffs, MAINBOARD thickness, connector height, upper retaining bar and insertion/removal clearance.
7. Verify the upper retaining bar groove width against the measured 1.6 mm laminate and its required sliding clearance; do not assume nominal 2.0 mm is validated.
8. Re-run mechanical clearance checks and KiCad DRC after geometry changes; preserve electrical topology and the validated R0.3 routing.

## Release rule

No chassis-hole coordinates, card tongue height, upper-guide height or final 805 footprint is marked APPROVED in this audit. No guessed mechanical dimensions are to be committed as production geometry. The R3.93 electrical candidate remains preserved unchanged.
