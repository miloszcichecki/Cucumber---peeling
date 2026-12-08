# MAINBOARD — CAB insertion envelope and 14 mm height target R0.1

Date: 2026-12-08  
Repository: `miloszcichecki/Cucumber---peeling`  
Branch: `cab-fender-twin-bassman`

## Purpose
Translate the latest mechanical direction into a checkable placement/routing rule. The target is to route and place MAINBOARD so the card insertion corridors remain unobstructed, while allowing taller parts outside those corridors only where the complete CAB-card component envelope is also clear.

## Governing mechanical target
- In each actual CAB-card insertion corridor, keep the full component/assembly height at or below **14.0 mm above the MAINBOARD component-side surface**.
- This is a target for the insertion corridor, not a blanket 14 mm limit for the entire MAINBOARD.
- The corridor must include the card's real thickness, connector/mating geometry, insertion and extraction movement, tolerances, solder joints, bent leads, and any component overhang on the CAB card.
- Outside the corridor, taller components are allowed only after checking clearance against components mounted on both faces of the CAB card. Distance from the nominal card centre plane alone is not sufficient.
- Do not define an arbitrary lateral keepout width until the CAB-card outline, component envelopes, edge-connector mating geometry and insertion path are overlaid.

## MAINBOARD slot reference geometry
Four card centre planes:
- Slot 1: X = 24.0 mm
- Slot 2: X = 50.6 mm
- Slot 3: X = 77.2 mm
- Slot 4: X = 103.8 mm

Pitch: 26.6 mm.  
MAINBOARD board outline: 140 × 170 mm.  
MAINBOARD nominal PCB thickness: 1.6 mm.

The centre-plane coordinates are reference axes, not by themselves a complete keepout boundary.

## Candidate component observations
Current candidate: `MAINBOARD_VARIANT_2_TOPSIDE_CAP_CANDIDATE_R0.3_2026-12-08.kicad_pcb`  
PCB blob SHA: `9983284ebdcfcbdf30cfb34b6891d6157768b923`

- C5 and C6 are now top-side THT laydown candidates, not underside direct-solder parts.
- Each capacitor body envelope is 19.6 × 22.0 mm in plan; nominal body height in the laydown orientation is 11.5 mm above the PCB.
- C5 centre: (35.6, 64.0) mm; C6 centre: (35.6, 92.0) mm.
- Their current body X envelope is approximately 25.8…45.4 mm. Relative to Slot 1 centre plane X=24.0, the nearest nominal body edge is 1.8 mm away in plan view. This is only a planar coordinate comparison, not a proof of clearance: the actual CAB-card component envelope and insertion sweep must be overlaid.
- C3/C4 are described in the PCB footprint as 10 uF radial electrolytics, 5 mm diameter and 7 mm body height.
- C1/C2/C7/C8 are 100 nF radial disc capacitors; the footprint descriptions specify 3.0 × 1.6 mm body dimensions but do not establish full mounted height.
- Axial resistor footprints describe a 6.3 × 2.5 mm body.
- U6/U7, J_SLOT1…4, J_SEL and the terminal connectors require their exact delivered-part/assembly envelopes before they can be certified against the 14 mm limit.

## Required mechanical checks before release
1. Obtain/confirm the actual CAB card PCB outline and thickness, including the approved card height/width and connector contact geometry.
2. Import the actual CAB-card components on both faces with body, lead and solder envelopes; do not model only copper/footprints.
3. Model the edge connector and mating socket/housing at the actual installed position, including insertion/extraction movement.
4. Create four swept insertion corridors around the slot axes. The corridor width must be derived from the real card and connector geometry plus manufacturing/assembly tolerance, not guessed.
5. Check every MAINBOARD component body, lead, solder fillet, connector housing and wire against those swept volumes.
6. Apply the 14.0 mm maximum only to components/assemblies intersecting the swept insertion corridors.
7. For taller components outside the corridors, check both CAB-card faces and any protruding component bodies. Move components far enough that their complete 3D envelopes do not overlap.
8. Check C5/C6 first in the top-side laydown arrangement. Their 11.5 mm nominal height is below the 14 mm target, but their proximity to Slot 1 and adjacent card-face components remains unverified.
9. Only if the top-side capacitor arrangement cannot be made mechanically clear, evaluate underside mounting by measuring the complete stack from copper face to card/socket, including leads, insulation, solder, body and tolerance.

## Routing implications
- Route signal and power nets around the card insertion corridors; do not use the 14 mm target as permission to place a connector/body inside the card's lateral swept volume.
- First change placement, rotation, endpoint fanout or routing topology to preserve wide single-layer tracks.
- F.Cu only; no B.Cu, vias or hidden copper.
- Keep tracks >=1.00 mm, preferably 1.20–1.50 mm or wider; copper-edge spacing >=1.00 mm wherever practical.
- Wire links remain a last resort after feasible F.Cu and placement options are exhausted. Aim for zero; six is an emergency ceiling, not a target.
- Keep PWR_0V and AGND separate.

## Current status / limits
This is a geometry/routing requirement and audit plan based on the present MAINBOARD footprint coordinates. It is not a completed 3D collision check. The CAB-card two-face component model and the real mating connector assembly envelope have not yet been overlaid; therefore no card-clearance pass is claimed.

The current MAINBOARD candidate remains a partial routing board with 20 F.Cu segments, 0 vias and 0 zones. It is not fabrication-ready.
