# MAINBOARD card-bank geometry R0.2

Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Status: corrected placement geometry candidate; not a fabrication release.

## Binding card arrangement

All four daughtercards stand vertically and are inserted downward from above. Their PCB planes are perpendicular to the enclosure floor and front panel, and parallel to the enclosure side walls. Viewed from the front, the narrow card edges are visible.

The 805 socket's 53 mm long dimension follows the lower edge of each card. On MAINBOARD this is the board Y axis. The four card planes are separated across board X. The 805 footprint is therefore rotated 90 degrees relative to the old R0.1 placement.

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

## Candidate outline

- Width: 140.0 mm.
- Height: 170.0 mm.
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

## Release status

This R0.2 geometry corrects the former 64 mm pitch and wrong connector orientation. It does not by itself establish electrical completion, full routing, mechanical fit, ERC/DRC closure or fabrication readiness.
