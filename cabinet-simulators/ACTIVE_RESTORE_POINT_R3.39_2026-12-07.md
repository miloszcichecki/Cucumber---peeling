# ACTIVE RESTORE POINT R3.39 — HONGQIWEI 805 16P interface

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Previous active checkpoint: R3.38.

## User-selected connector and purchase estimate

User selected HONGQIWEI 805 series, 16P, 3.96 mm pitch, AliExpress. User describes opposing spring contacts gripping both sides of the PCB, like the EDAC card-edge connector construction. User reports six units for approximately 66 PLN delivered and inclusive of charges (~11 PLN each), sufficient for four MAINBOARD slots plus two spares.

A matching public 805-series 16P listing reports 53 × 8.7 × 16.3 mm overall size, 46 mm mounting-hole spacing, 3.96 mm pitch, phosphor-copper contacts and gold-plated spring contacts:
https://www.harfington.com/en-gb/products/p-1311300

**Pin-count interpretation:** working interpretation is eight edge-contact positions on one PCB face plus eight opposing positions on the other face = 16 physical contact fingers total. It is not two parallel 8-contact rows on the same face. This is consistent with the user's description and the listing dimensions, but exact numbering must be checked against the actual 805 drawing/sample.

Read the detailed decision:
- `pcb/HONGQIWEI_805_CONNECTOR_DECISION_R0.1.md`

## PCB design consequences

- Four identical 805 16P socket footprints on MAINBOARD.
- Daughtercard must have matching edge pads on both PCB faces.
- The previous 2×8 physical connector description is clarified as 8 pads per face, opposing each other, 16 physical contact fingers total.
- Do not assume opposing spring contacts are internally connected.
- Define explicit physical pad numbering and mapping of the eight logical nets to 16 contact fingers before routing. Avoid silently duplicating rails/grounds.
- The earlier 2.54 mm generic connector placeholder is superseded.
- Public listing dimensions are provisional only; do not treat them as sufficient for fabrication footprint. Exact mounting hole diameter/location, solder-tail geometry, slot width, card thickness, contact pad length/width and edge datum remain to be verified.

## Scope remains unchanged

Finish the matched pair:
1. Twin + Bassman dual cabinet-simulation daughtercard;
2. four-slot MAINBOARD/backplane with selector and input buffer.

Do not design PSU PCB. Keep the 3-position +12V/PWR_0V/-12V screw-terminal interface as a provisional power-entry requirement only. After the two cabinet boards, continue with microphone and manipulation/control boards before system power integration.

## Verified technical status (unchanged)

- Cabinet-card CSV: 112 rows, reconciled with BOM.
- Existing placement generator has no tracks, incorrect layer setup for single-sided intent, and invalid TLE2074AIN physical pad mapping.
- No verified native KiCad schematic, fully routed PCB, ERC/DRC, drill file or 1:1 mirrored toner-transfer artwork.
- Do not claim fabrication readiness until the exact connector footprint, physical pin map, both-face edge pads and mechanical fit are validated.

## Next steps

1. Freeze actual 805 16P drawing/physical dimensions and contact numbering.
2. Assign eight logical nets to the 16 opposing contact fingers with an explicit pin map.
3. Reconcile single-sided home-etch constraints with the necessary two-face card-edge pads; define a reliable both-face pad finish and edge construction.
4. Correct TLE2074AIN DIP14 physical pad mapping.
5. Route and verify both PCBs as a pair; complete ERC/DRC and mechanical review.
6. Export mirrored 1:1 copper artwork, drill and assembly files only after all checks pass.

## Restore rule

Resume from `ACTIVE_PROJECT_STATE.md` and this R3.39 checkpoint only. Older checkpoints are historical records.
