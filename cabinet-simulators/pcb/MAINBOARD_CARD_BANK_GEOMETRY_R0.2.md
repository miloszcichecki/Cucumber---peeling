# MAINBOARD card-bank geometry R0.3 — axis orientation corrected

Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Status: binding orientation clarification; board/connector manufacturing details remain provisional.

## Coordinate convention and installed orientation

- Chassis X: across the rack width, parallel to the front-panel width.
- Chassis Y: front-to-back, along the enclosure depth.
- Chassis Z: vertical, from chassis floor toward the top cover.
- MAINBOARD/backplane lies horizontally, approximately in the chassis XY plane.
- Each daughtercard stands vertically in an XZ? No: its broad PCB plane is vertical and parallel to the chassis YZ plane; its 175 mm long axis follows chassis Y (front-to-back), while its 58 mm short axis follows chassis Z (vertical).
- The 58 mm lower card edge mates with the upward-facing 805 card-edge socket. Cards are inserted downward from above and extracted vertically upward after removing the top cover and shared aluminium comb retainer.
- Viewed from the front, the narrow 58 mm card edge is visible; the 175 mm card dimension runs into the enclosure depth.
- The 805 socket's approximately 53 mm long dimension follows the 58 mm card-edge width. On MAINBOARD this is the socket's long axis; the four card planes are separated across chassis X.

This is the intended and binding interpretation of the approved 58 x 175 mm CAB-FENDER card in the 2U rack. The 175 mm dimension is NOT the vertical height.

## Pitch calculation

- Required free clearance between facing laminate surfaces: 25.0 mm.
- Daughtercard thickness: 1.6 mm.
- Half-thickness on each side of the centreline: 0.8 mm.
- Socket/card centreline pitch: 25.0 + 0.8 + 0.8 = **26.6 mm**.
- First-to-fourth centreline span: 3 × 26.6 = **79.8 mm**.

The 53 mm connector length is not added to the 26.6 mm pitch. Connector body width is used only for local footprint and routing clearances.

## R0.2 candidate coordinates

| Slot | Socket centre X | Socket centre Y | Rotation |
|---|---:|---:|---:|
| J_SLOT1 | 24.0 mm | 137.0 mm | 90° |
| J_SLOT2 | 50.6 mm | 137.0 mm | 90° |
| J_SLOT3 | 77.2 mm | 137.0 mm | 90° |
| J_SLOT4 | 103.8 mm | 137.0 mm | 90° |

All four sockets share one straight mating datum and identical orientation.

## Candidate MAINBOARD outline

- Width: 140.0 mm.
- Depth: 170.0 mm.
- This is within the user's preferred maximum envelope, not yet proven to be the smallest possible board.
- Do not enlarge or split the board without reporting the exact constraint and asking the user to decide.

## Routing and verification requirements

- F.Cu only; no B.Cu tracks/zones and no plated vias.
- Any unavoidable crossover must be an insulated THT wire jumper with a reference, length, endpoints and assembly note.
- Preserve the existing electrical pad/net manifest. Do not assign new connector pin numbers from the placeholder alone.
- Recheck every fixed route against the rotated connector bodies and pads; old hard-coded routes are not presumed valid merely because they remain inside the new outline.
- Run KiCad 9 DRC after placement/routing. Report geometric violations separately from unconnected slot/selector nets.
- The current HONGQIWEI 805 footprint is still a placeholder. Actual pin numbering, selected contact face, tail geometry, hole positions, accepted card thickness, insertion depth, edge-pad geometry and bevel remain unverified against the delivered part.
- The common front-panel plane F0, card-front datum C0, top retaining bar and chassis mounting holes remain open mechanical checks.
- Verify that the 58 mm vertical card envelope fits between MAINBOARD/socket seating datum and top-retainer/cover keepout in the real 2U chassis stack-up. Include chassis floor, standoffs, MAINBOARD thickness, socket body, card seating depth, retainer and cover tolerances.

## Release status

This revision clarifies the already intended axes: 58 mm vertical, 175 mm front-to-back. It does not alter PCB geometry or claim final 2U clearance. It does not by itself establish electrical completion, full routing, mechanical fit, ERC/DRC closure or fabrication readiness.
