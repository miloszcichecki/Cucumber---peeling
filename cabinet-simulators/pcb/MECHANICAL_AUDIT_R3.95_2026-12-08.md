# MECHANICAL AUDIT R3.95 — 2026-12-08 — coordinated assembly review

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Baseline: corrected RESTORE MASTER R3.94
Scope: mechanical review only. No PCB geometry, copper, footprint placement, electrical topology or manufacturing exports changed.

## Confirmed dimensions and existing CAD geometry

- CAB-FENDER card outline in KiCad: **58 x 175 mm**. This approved outline is retained unchanged.
- CAB-FENDER PCB thickness: 1.6 mm.
- MAINBOARD R0.3 outline: **140 x 170 mm**.
- Four 805 placeholder socket centres: (24.0,137.0), (50.6,137.0), (77.2,137.0), (103.8,137.0) mm.
- Slot centre pitch: 26.6 mm; implied laminate-to-laminate free gap: 25.0 mm.
- MAINBOARD R0.3 contains no NPTH mounting holes; its committed NPTH drill export is empty.
- CAB card J1 has eight active F.Cu edge fingers, 3.96 mm pitch, 2.8 x 5.5 mm nominal pads. The 5.5 mm pad length is not verified connector engagement depth.

## Critical 2U orientation conflict — OPEN / HOLD

The card-bank geometry note describes the daughtercards as vertical, with their lower edge mating to the 805 socket. It also states that the 805 socket's 53 mm long dimension follows the card's lower edge. The CAB card lower edge is the 58 mm side; consequently, under that stated installation orientation, the 175 mm side is the vertical card height.

The project requirements separately specify a standard 2U enclosure (88.9 mm external height) and explicitly require the usable vertical card height to be derived from a stack-up that may leave less than 60 mm for the card after chassis floor, standoffs, MAINBOARD, socket, retainer and cover clearances.

Therefore, if the 175 mm card axis is vertical, it cannot fit in a standard 2U enclosure. The R3.94 outline remains approved and must not be changed to conceal this conflict. Before any mechanical CAD/PCB change, the assembled orientation of the 58 mm and 175 mm axes must be made explicit against chassis X/Y/Z. If 175 mm is intended as chassis depth, the card-bank orientation and socket/card datum documentation must be reconciled to show that orientation unambiguously.

No axis rotation or chassis redesign is assumed by this audit.

## Additional mechanical blockers

1. **MAINBOARD mounting:** no chassis mounting-hole pattern exists. Hole locations require the real chassis datum and clearance study; do not guess coordinates.
2. **805 connector identity and mating:** current footprint is a placeholder. Available seller listing data (53 x 8.7 x 16.3 mm body, 46 mm mounting-hole spacing, 3.96 mm pitch) is not a manufacturer-controlled drawing for the delivered HONGQIWEI part. Exact mounting holes, tail geometry, accepted board thickness, contact-row orientation and insertion depth remain unverified.
3. **Card contact engagement:** verify the physical connector's spring contact wipe, card thickness, finger width/length, finish and seating stop. Do not equate 5.5 mm copper-pad length with proven engagement.
4. **Insertion/removal swept volume:** no coordinated 3D assembly exists proving the complete 58 x 175 mm card clears connector bodies, solder tails, MAINBOARD components, harness plugs and wires throughout vertical insertion/removal.
5. **Top retention:** the common retaining bar is an approved architecture, but its height, groove width, contact land, positive stop, fasteners and clearance to components are not dimensioned.
6. **2U stack-up:** no measured chassis section verifies floor thickness, standoff height, MAINBOARD plane, socket seating datum, card axis orientation, retainer and cover clearance.
7. **Front-panel/rear clearance:** the common front reference F0 and card datum C0 remain conceptual; positive clearance and rear cable bend radius have not been proven.

## Separate PCB readiness warning (not a mechanical pass/fail)

The committed CAB-FENDER DRC report for the current R0.7 placement records 8 copper-to-edge findings at the intentional J1 edge fingers and **133 unconnected pads**. The eight edge findings require a narrowly scoped J1 exception; the 133 unconnected pads mean the CAB card is not an electrically completed/fabrication-ready board. This does not invalidate the approved 58 x 175 mm outline, but it must remain a separate release gate.

MAINBOARD R0.3's report records 0 DRC violations, 0 unconnected pads and 0 footprint errors. This is electrical CAD validation only and does not close its missing chassis holes or mechanical fit checks.

## Required next actions

1. Resolve the 58 mm / 175 mm axis orientation in the actual 2U chassis coordinate system without changing the approved card outline.
2. Obtain and measure the delivered HONGQIWEI 805 connector; replace the placeholder with a verified mechanical footprint and mating datum.
3. Produce a coordinated dimensioned assembly section and full card swept-volume check.
4. Derive MAINBOARD mounting-hole positions from the actual chassis and verify fastener/connector/cable clearances.
5. Dimension the shared top retaining bar and card extraction clearance.
6. Re-run mechanical validation and KiCad DRC after any approved geometry change.

## Release state

- CAB outline 58 x 175 mm: **APPROVED / PRESERVE**.
- MAINBOARD outline 140 x 170 mm: candidate, not mechanically released.
- Four-slot positions and 26.6 mm pitch: retained baseline.
- 2U axis orientation/stack-up: **OPEN — HOLD**.
- 805 exact part and seating geometry: **OPEN — HOLD**.
- MAINBOARD mounting holes: **OPEN**.
- Full insertion swept volume: **OPEN**.
- Top retention bar: **OPEN**.
- CAB electrical completion: **OPEN — 133 unconnected pads in current report**.

No fabricated dimensions, guessed chassis holes or unverified connector dimensions have been adopted.
