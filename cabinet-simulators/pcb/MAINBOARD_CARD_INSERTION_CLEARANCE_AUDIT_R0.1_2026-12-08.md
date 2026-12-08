# MAINBOARD card insertion clearance audit R0.1

Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. Geometry used

- Four 805 slot centres: X = 24.0, 50.6, 77.2, 103.8 mm; Y = 137.0 mm.
- Slot footprints are rotated 90 degrees; their long axis and contact-pad row run along global Y.
- Working daughtercard size: 50 mm vertical height × 200 mm depth.
- For the insertion-clearance check, the 200 mm card edge is centred on the slot datum Y=137 mm, giving Y=37…237 mm.
- MAINBOARD outline: X=0…140 mm, Y=0…170 mm.
- Therefore the portion of the upright card plane overlapping MAINBOARD is Y=37…170 mm.
- Each card occupies a vertical plane at its slot X coordinate; PCB thickness is assumed 1.6 mm. This is a geometric screening of the present footprint layout, not a physical fit certification.

## 2. Result — current MAINBOARD is not clear for card insertion

The existing top-side component placement contains multiple definite footprint-body intersections with the card planes. These are not merely small clearance concerns: the current card would hit the components before seating fully.

| Slot | Component(s) intersecting card plane | Evidence from F.Fab body bounds (mm) |
|---|---|---|
| J_SLOT1, X=24.0 | C5, C6 | C5 X=19…41, Y=62.25…73.75; C6 X=19…41, Y=83.25…94.75 |
| J_SLOT2, X=50.6 | R4, R5 | R4 X=48.85…55.15, Y=66.75…69.25; R5 X=48.85…55.15, Y=87.75…90.25 |
| J_SLOT3, X=77.2 | JP_PAD | X=73.5…82.5, Y=76.2…80.8 |
| J_SLOT4, X=103.8 | C7 | X=100.5…103.5, Y=104.2…105.8; only 0.3 mm body gap to nominal card plane, before card thickness |

## 3. Additional close-clearance locations

These are not all confirmed body intersections, but are too close to approve without checking actual component bodies, leads, sockets and tolerances:

- J_SLOT1: R1 body ends 2.85 mm from card plane; its nearest through-hole pad centre is X=23.08 mm. U6 (TLE2071AIP DIP-8) and its pad row are close to the same plane. C2 is also relatively close.
- J_SLOT2: R2 and R3 body edges are 4.25 mm from the plane, but their nearest pad edges are only about 1.52 mm away.
- J_SLOT3: R8 body edge is about 2.05 mm away; C8 body edge about 1.70 mm away. R8 pad lies on the nominal plane coordinate.
- J_SLOT4: C7 pad is on the nominal plane coordinate, in addition to the body nearly touching it.

The pad distances are measured from the footprint pad outline, not from a real solder fillet or bent lead. Allowance for solder, component lead forming, socket body, card thickness and assembly tolerance has not yet been applied.

## 4. Interpretation

- **Do not release the current MAINBOARD placement for mechanical assembly with four inserted cards.**
- The existing PCB must be treated as having insertion-envelope conflicts.
- This audit does not move components, tracks, slots, mounting holes or card footprints.
- The conflicts must be resolved by a controlled placement/routing revision after the mechanical card plane and keep-out corridor are frozen.
- Do not assume that a nominally 200 mm card edge only occupies the 53 mm length of the connector body. The inserted daughtercard continues along its full 200 mm depth and must have a clear vertical plane over the complete board-overlap region.

## 5. Limitations

- Footprint geometry is read from the KiCad board file (F.Fab/F.CrtYd/pads); this is not a KiCad 3D collision simulation.
- Some footprints do not contain complete F.Fab body outlines, and actual socket/connector bodies are placeholders.
- Component height above MAINBOARD and exact 805 connector geometry are not controlled yet.
- No KiCad DRC, 3D Viewer collision test or physical mock-up was run.
- The card depth datum was taken as centred on the slot centre Y=137 mm. If the mechanical card datum is offset, the exact Y interval must be updated, but all listed definite conflicts lie within Y=62…106 mm and therefore are not sensitive to a modest datum shift.

## 6. Status

**Mechanical insertion clearance: FAIL — component placement conflicts found.**

No PCB geometry or electrical routing was modified in this audit.
