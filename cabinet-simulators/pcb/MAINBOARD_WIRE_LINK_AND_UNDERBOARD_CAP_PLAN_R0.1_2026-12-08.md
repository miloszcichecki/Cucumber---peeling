# MAINBOARD Variant 2 — wire-link strategy and C5/C6 mounting plan R0.1
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`

## Scope and governing fabrication rule
This is a home toner-transfer, single-sided board. Production copper is **F.Cu only**. No B.Cu, plated vias, hidden second copper layer or autorouter-generated layer changes are permitted. A small number of insulated through-air wire links is now explicitly allowed by the user where a single-layer crossing cannot be avoided.

Wire links are a controlled exception, not a substitute for routing:
- Design target: no more than six short insulated links on this MAINBOARD revision.
- If the completed routing needs more than six, stop and reconsider placement/topology before adding more.
- Each link must be individually numbered on the assembly drawing and documented with both endpoints.
- Use insulated fine-strand copper wire, nominally AWG 26 (about 0.14 mm²) with durable insulation; keep links short, low, mechanically secured and away from power wiring and the toroidal transformer field.
- Do not use bare wire bridges over unrelated pads/tracks.
- Keep audio links separated from +12 V, -12 V and PWR_0V runs. Do not join PWR_0V and AGND.
- The wire link is an actual insulated conductor above the board, not a B.Cu track. The PCB CAD representation and continuity checklist must make that distinction explicit.

## Candidate wire-link endpoints for the pad-selection network
These are the first six connections to evaluate as wire links because straight F.Cu fanout from the current pad centres runs into adjacent pad fields or other pads. They are **proposed endpoints, not yet approved fabrication routing**; final link lengths, paths and physical clearances still need to be established on the assembled mechanical layout.

| Link | Net | From | To | Purpose |
|---|---|---|---|---|
| WL1 | LINE_HOT_PRO | R4.2 | JP_PAD.1 | PRO hot branch |
| WL2 | LINE_COLD_PRO | R6.2 | JP_PAD.2 | PRO cold branch |
| WL3 | LINE_HOT_CONS | R5.2 | JP_PAD.5 | CONS hot branch |
| WL4 | LINE_COLD_CONS | R7.2 | JP_PAD.6 | CONS cold branch |
| WL5 | LINE_HOT_PAD | R8.1 | U7.3 | Hot selected-pad input |
| WL6 | LINE_COLD_PAD | R8.2 | U7.2 | Cold selected-pad input |

The direct straight-line clearance screen found pad conflicts on these six connections. Therefore they must not be added as straight F.Cu segments. Before committing them as physical wire links, the detailed routing pass must:
1. Check the full wire path against component bodies, leads, connector housings and the CAB-card insertion envelope.
2. Keep the two hot/cold links as a compact, orderly pair where practical, without creating a large loop.
3. Avoid running parallel to power rails for long distances.
4. Confirm each link's endpoint solderability and add strain relief where needed.
5. Update the PCB drawing/assembly note and a point-to-point continuity checklist.

## C5/C6 — underside installation
The existing C5 and C6 footprints remain the approved no-drill underside direct-solder arrangement:
- Component body envelope: 19.6 × 22.0 mm.
- Copper landing pads: 2.4 × 3.0 mm, 20.0 mm centre spacing.
- No drilled holes and no PTH.
- Leads are bent flat and soldered to the F.Cu lands.
- Mount the capacitor body flat against the underside of MAINBOARD, parallel to the PCB surface; do not stand it upright.
- Insulate exposed bent leads so they cannot touch adjacent copper or the CAB card.
- Keep the body inside its documented courtyard and verify the real part dimensions before final assembly.
- The current nominal body-to-Slot1 card-face clearance is only about 1.0 mm in plan view. This is a tight nominal clearance, not a verified mechanical tolerance. A physical fit check with the actual capacitor and card is mandatory; if it fouls, move the capacitor footprint/body or revise the local card edge/keepout rather than forcing assembly.

## Current PCB status
- Working PCB: `MAINBOARD_VARIANT_2_ROUTING_CANDIDATE_R0.2_2026-12-08.kicad_pcb`
- Blob SHA: `71fa335a5bc046d1b3d9305eb411365e09605947`
- 38 footprints, 155 pads, 20 F.Cu segments, zero vias, zero zones.
- Existing routes: INST_IN, INST_OUT, MODE_SELECTED and LINE_OUT.
- This document does not claim the six wire links have been physically laid out, represented as connected in KiCad, or validated.

## Release gate
Do not call the MAINBOARD fabrication-ready until all remaining copper routes and any approved wire links have:
- explicit pad-to-pad connectivity accounting;
- track width >= 1.00 mm (prefer 1.20–1.50 mm);
- copper-edge clearance >= 1.00 mm where routable;
- no route between adjacent pads whose pad-edge gap is below 1.00 mm;
- F.Cu-only review, no B.Cu/vias;
- KiCad parser/DRC and connectivity checks, when available;
- actual connector, capacitor and card insertion mechanical fit checks;
- plotted 1:1 toner-transfer inspection and a test coupon result.
