# MAINBOARD chassis mounting study R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
PCB inspected: `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.3.kicad_pcb`
PCB blob at inspection: `7fd00ce3453a27b8488d4e502498e14d263bb23a`
Status: mechanical investigation; **mounting holes not yet released**.

## 1. Confirmed facts from the actual PCB and exports

- MAINBOARD R0.3 Edge.Cuts is a rectangular **140.0 × 170.0 mm** outline, from (0,0) to (140,170).
- PCB thickness is **1.6 mm**.
- The board contains **zero NPTH mounting holes**.
- The committed NPTH drill export is empty (no drill hits).
- Existing electrical DRC reports 0 violations, 0 unconnected pads and 0 footprint errors. This is not a mechanical mounting pass.
- Four 805 placeholder sockets are at X=24.0, 50.6, 77.2 and 103.8 mm; Y=137.0 mm. Their physical hole pattern is not verified against the delivered connector.

## 2. Mounting requirement

MAINBOARD is horizontal in the chassis XY plane. It must be supported above the chassis floor on standoffs; it must not rest directly on the sheet metal. The mounting system must:

1. Hold the board without flex under insertion/removal forces from the vertical daughtercards.
2. Keep screw heads, washers, standoffs and brackets clear of copper, pads, component bodies, connector housings and wire access.
3. Preserve the vertical daughtercard insertion path and the 58 mm vertical / 175 mm front-to-back card orientation.
4. Keep all four socket seating datums coplanar and prevent board twist.
5. Permit access to the board and card bank after removing the top cover, without requiring removal of the front panel.
6. Provide chassis bonding/insulation only as an explicitly designed electrical decision; do not assume that mounting hardware may connect AGND, PWR_0V or chassis.

A **four-point, non-collinear support arrangement** is the baseline to evaluate for this 140 × 170 mm board. This is a layout strategy, not an approved hole count or coordinate release. The final support count and hardware must be checked against board stiffness, chassis construction and service loads.

## 3. Copper-space observations from R0.3

A first-pass inspection of the existing F.Cu track geometry shows that mounting points cannot safely be added by simply placing holes near all four PCB corners:

- A routed vertical track corridor lies close to the left board edge, approximately X=7.87 mm over a substantial part of Y=34.3…135.9 mm. A conventional left-edge mounting strip would collide with this copper unless routing is deliberately changed.
- The right side has more apparent copper clearance in some regions, but the selector connector J_SEL and its harness access occupy the right-middle region.
- The four slot connectors and their tails occupy the upper/rear portion of the board. The 805 placeholder dimensions and mounting-hole positions are not manufacturer-verified.
- These are copper-only observations. They do **not** prove component-body, solder-tail, washer, tool-access or chassis-bracket clearance.

Therefore no hole coordinates are declared safe in this study. No holes have been added to the PCB and no existing tracks have been moved.

## 4. Missing chassis datum — required before coordinates can be frozen

The repository state inspected for this study contains no controlled drawing or measured sample of the actual 2U chassis mounting geometry. The following inputs are still required:

- Exact chassis make/model or measured internal width, depth and usable height.
- Chassis floor thickness, folded lips/reinforcements and any existing threaded holes or rail positions.
- Chassis coordinate datum: front-panel inner plane, left/right side datum and floor plane.
- Whether MAINBOARD is to mount directly to floor standoffs or to side brackets/rails.
- Chosen fastener family and actual standoff height; hole diameter, head/washer envelope and tool-access envelope must follow those parts.
- Required insulation or chassis-bonding arrangement.
- Rear/front harness exit directions and minimum cable bend radii.
- Actual 805 connector sample/drawing, including body and tail envelopes, mounting holes and fully seated card datum.

Without these data, assigning absolute hole coordinates would be guesswork and could produce a PCB that cannot be installed in the enclosure.

## 5. Next CAD/PCB actions after chassis data is available

1. Establish chassis X/Y/Z datums and locate the front-panel inner plane.
2. Place the 140 × 170 mm MAINBOARD in the chassis using the real socket seating datum and card orientation.
3. Select four support points on chassis-supported lands, initially near the board perimeter but outside all connector, component, copper and harness keepouts.
4. Add explicit NPTH mounting footprints with the selected hardware's actual drill and head/washer clearances.
5. Reroute F.Cu only where necessary, preserving the approved netlist and single-sided construction; document any wire links if unavoidable.
6. Run KiCad DRC and inspect the NPTH drill, Edge.Cuts, 1:1 print and assembly section.
7. Check the full card insertion/removal swept volume, top retainer, cover, front-panel clearance and rear cable bend radius with all four slots populated.
8. Freeze the hole pattern only after the actual chassis and connector are measured.

## 6. Release disposition

- MAINBOARD outline 140 × 170 mm: candidate geometry preserved.
- Electrical R0.3 baseline: preserved; this study makes no electrical changes.
- Chassis mounting points: **OPEN — no holes in PCB**.
- Hole coordinates / drill diameter / fastener / standoff height: **OPEN — require actual chassis and hardware datums**.
- Four-point support concept: **PROPOSED FOR EVALUATION, NOT FROZEN**.
- Fabrication release: **NOT AUTHORIZED by this study**.

No PCB geometry, copper, footprint placement, electrical topology or fabrication exports were changed.
