# MAINBOARD — card insertion corridor and 14 mm height target R0.2

Date: 2026-12-08  
Repository: `miloszcichecki/Cucumber---peeling`  
Branch: `cab-fender-twin-bassman`

## Purpose
Apply the user's clarified goal to the current MAINBOARD candidate: keep the insertion-axis components at or below 14 mm above the MAINBOARD component-side surface, and move only taller components outside the card insertion corridor. Any taller components outside the corridor must also clear the components mounted on both faces of the CAB card.

This supersedes the earlier R0.1 interpretation where the 14 mm rule was described without enough distinction between card-plane height and the complete 3D card/component envelopes.

## Mechanical target
- Target maximum height for MAINBOARD component assemblies intersecting a CAB-card insertion corridor: **14.0 mm above the MAINBOARD top surface**.
- This is not a blanket 14 mm limit for the entire MAINBOARD.
- Do not move low-profile parts solely because their 2D footprints project under a card plane. Their actual Z height and the card's seated lower-edge datum govern the vertical collision.
- Components taller than 14 mm must be moved out of the card insertion corridor. Their new locations must be checked against the complete CAB-card component envelope on both faces, not just against the bare laminate centre plane.
- Corridor width must be derived from the actual connector/card swept volume, card thickness, socket housing, movement, tolerances, solder joints and lead protrusions. Do not invent a generic lateral offset.

## Slot reference axes
The current MAINBOARD slot centres are:
- Slot 1: X=24.0 mm, Y=137.0 mm
- Slot 2: X=50.6 mm, Y=137.0 mm
- Slot 3: X=77.2 mm, Y=137.0 mm
- Slot 4: X=103.8 mm, Y=137.0 mm
- Pitch: 26.6 mm
- MAINBOARD outline: 140 × 170 mm; nominal PCB thickness 1.6 mm.

The slot-centre coordinates are reference axes, not a complete swept-volume definition.

## Card and stack references already recorded in the repository
- Approved card outline in the current card-bank design record: 58 × 175 mm.
- Current card-bank convention: card is vertical; its 58 mm dimension is the vertical chassis dimension and 175 mm runs front-to-back.
- The 2U stack-up study uses a provisional 16.0 mm 805 socket projection/insertion datum plus 2.0 mm tongue overtravel, giving a provisional card lower-edge datum at Z=18.0 mm above MAINBOARD.
- The 805 connector projection and actual delivered connector orientation remain unverified. Therefore Z=18.0 mm is a working stack assumption, not a measured physical datum.
- At a provisional Z=18.0 mm card lower-edge datum, a 14.0 mm maximum MAINBOARD component height leaves 4.0 mm nominal vertical separation. This margin must be rechecked against real socket projection, card seating depth, tolerance and insertion motion.

## C5/C6 in current MAINBOARD R0.3
- C5 and C6 are represented as top-side THT laydown capacitors.
- Part: SR PASSIVES MPEM-4U7R20/100.
- Body dimensions: 22 × 11.5 × 19.6 mm; lead pitch 20 mm; lead diameter 0.8 mm.
- Laydown orientation uses the 11.5 mm body dimension as nominal height above MAINBOARD.
- Candidate body plan envelope is approximately 19.6 × 22 mm.
- C5 centre (35.6,64.0) mm; C6 centre (35.6,92.0) mm.
- Current nominal body X range: 25.8…45.4 mm.
- The 11.5 mm nominal height is below the 14 mm target. Thus, based on height alone, these parts do not require underside mounting or automatic relocation out of the insertion axis.
- The body-to-bare-card face clearance is tight in the current slot-1/slot-2 gap. The facing CAB-card components, lead/solder protrusions, actual card sweep and tolerances must still be overlaid before mechanical clearance is approved.

## Other MAINBOARD component-height screening
Known footprint/source descriptions:
- DIN0207 axial resistors: nominal body diameter 2.5 mm when horizontal.
- C3/C4 radial electrolytics: nominal body height 7 mm.
- C1/C2/C7/C8 disc capacitors: footprint description gives 3.0 × 1.6 mm body dimensions; exact mounted height must be checked.
- U6/U7 DIP packages: exact socket-plus-package height must be checked against the fitted socket model.
- JP_PAD and J_SEL: actual header and mating-harness envelopes must be checked; the J_SEL IDC cable exit should be directed away from all card insertion corridors.
- J_SLOT1…4: the real 805 socket's own body and seating datum are part of the insertion mechanism, not ordinary obstructions; verify the delivered part and installed orientation.

No component is to be moved solely because an old 2D plane-intersection audit flagged it. The current question is whether its full assembly height exceeds 14 mm inside the true insertion corridor, or whether a taller body outside that corridor intersects a CAB-card component on either face.

## CAB-card component-envelope limitation
The repository contains `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`, but its accompanying report states a 160 × 78 mm placement and explicitly says it is nonconforming to the 58 × 175 mm mechanical envelope. It is not a valid final 58 × 175 mm assembly model and must not be used to certify MAINBOARD-to-CAB-card clearances.

The card source mapping and R07 placement report are useful for circuit/component inventory, but not a final 3D mechanical overlay. A corrected 58 × 175 mm CAB card placement with both-face component body envelopes is required before approving taller MAINBOARD components in the inter-card gaps.

## Required next checks
1. Keep the four slot axes and 26.6 mm pitch fixed.
2. Model the true insertion corridor using the actual 805 socket and final 58 × 175 mm CAB card datum.
3. Check all MAINBOARD components at their actual mounted height; enforce <=14.0 mm only inside the swept insertion corridor.
4. For every taller component placed outside a corridor, overlay the complete component body/lead/solder envelope on both CAB-card faces.
5. Check C5/C6 in their current top-side laydown arrangement first; do not assume underside mounting is required.
6. If top-side C5/C6 body-to-card component clearance fails, investigate shifting/rotating the capacitors and rerouting their four nets before underside mounting.
7. Only if the top-side option cannot be made to fit, evaluate underside installation using a measured complete stack from copper face to card/socket, including leads, insulation, solder, body and tolerance.
8. Route around the resulting mechanical corridors without reducing the home-etch rules: F.Cu only, no B.Cu/vias, tracks >=1.00 mm (prefer 1.20–1.50 mm), copper-edge spacing >=1.00 mm wherever practical.
9. Wire links remain a last resort after placement and F.Cu alternatives are exhausted. Aim for zero; six is an emergency ceiling, not a target.

## Current candidate and release status
- MAINBOARD: `MAINBOARD_VARIANT_2_TOPSIDE_CAP_CANDIDATE_R0.3_2026-12-08.kicad_pcb`
- PCB blob SHA: `9983284ebdcfcbdf30cfb34b6891d6157768b923`
- 38 footprints, 155 pads, 20 F.Cu segments, 0 vias, 0 zones.
- C5/C6 are top-side laydown THT candidates; no new routing or wire links are added by this audit.
- This is not a completed 3D clearance pass. The final CAB card 58 × 175 mm two-face component placement and actual 805 mating assembly are not yet available as a verified mechanical model.
- No KiCad parser/DRC, full 3D assembly check, Gerber/plot review or physical insertion test is claimed.
- Not a fabrication release.
