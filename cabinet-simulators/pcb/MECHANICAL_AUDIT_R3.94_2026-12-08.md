# MECHANICAL AUDIT R3.94 — CORRECTED — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Authoritative baseline: `RESTORE_MASTER_R3.93_2026-12-08.md`
Status: mechanical review; not yet a fabrication release.

## Correction

The approved CAB card envelope is **58 x 175 mm**. This is the current approved dimension and matches the committed CAB-FENDER PCB outline. The 120 x 58 mm dimension previously inserted into the first R3.94 audit was stale and incorrect. It is withdrawn and must not be used in any further design work.

The CAB-FENDER 58 x 175 mm outline is not a conflict and must not be shortened or rotated to satisfy that obsolete dimension.

## Verified baseline geometry

### CAB-FENDER card
File: `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`
- Edge.Cuts: 58 x 175 mm.
- J1 datum: X=29 mm, Y=175 mm.
- Eight F.Cu card fingers: 2.8 x 5.5 mm, 3.96 mm pitch, reaching the board edge.
- 5.5 mm is the existing copper-pad length, not yet a verified spring engagement depth.

### MAINBOARD R0.3
File: `MAINBOARD_4SLOT_PLACEMENT_R0.3.kicad_pcb`
- Edge.Cuts: 140 x 170 mm.
- Four HONGQIWEI 805 16P slot footprints at X=24.0, 50.6, 77.2, 103.8 mm; Y=137.0 mm.
- Adjacent slot pitch: 26.6 mm.
- Card laminate thickness: 1.6 mm; nominal free space between adjacent card planes: 25.0 mm.
- No NPTH chassis mounting holes are currently defined in the MAINBOARD export.
- Electrical DRC at R3.93: 0 violations, 0 unconnected pads, 0 footprint errors. This does not certify mechanical clearance.

## Mechanical tasks to complete without changing the approved card envelope

1. **MAINBOARD chassis mounting:** establish and add mounting holes to MAINBOARD R0.3, keeping clear of all components, tracks, connector bodies and cable access. Hole coordinates must be derived from the actual rack/chassis mounting datum, not guessed.
2. **Card finger / 805 engagement:** verify the actual delivered HONGQIWEI 805 connector geometry and determine the correct card seating datum, contact engagement length, finger exposed height and stop position. Do not equate the current 5.5 mm copper-pad length with proven engagement.
3. **Full card insertion swept volume:** check the entire 58 x 175 mm card during insertion/removal against all MAINBOARD components, connector housings, solder tails, cable plugs and wires. Check all four slot positions, not just the final seated pose.
4. **Upper card retention:** define the retaining bar/guide position and groove height/width for the 1.6 mm laminate, including sliding clearance and positive retention. Preserve vertical insertion/removal from above.
5. **2U stack-up:** verify actual usable enclosure height, panel/base thickness, standoffs, MAINBOARD position, connector height, card top edge and retaining-bar clearance.
6. Re-run mechanical checks and KiCad DRC after edits. Preserve the R3.93 electrical topology, single-sided F.Cu routing and approved card outline.

## 805 connector data — provisional only

A seller listing for a 16P 805-series part states 53 x 8.7 x 16.3 mm overall size, 46 mm mounting-hole spacing and 3.96 mm contact pitch:
https://www.harfington.com/en-ca/products/p-1311300

This is not a manufacturer-controlled drawing for the exact delivered HONGQIWEI connector. Treat dimensions other than the confirmed 3.96 mm contact pitch as provisional until checked against the actual part. Do not finalize mounting holes from this listing alone.

## Release state

- CAB card outline: **APPROVED — 58 x 175 mm**.
- Vertical insertion/removal from above: **APPROVED**.
- Four slot positions and 26.6 mm pitch: **baseline preserved**.
- MAINBOARD chassis mounting holes: OPEN.
- Exact 805 seating/engagement and finger exposure: OPEN.
- Full insertion-path clearance: OPEN.
- Upper retaining bar/guide dimensions: OPEN.
- 2U stack-up: OPEN.

No obsolete 120 x 58 mm requirement is applicable. Do not alter the CAB card outline to match it.
