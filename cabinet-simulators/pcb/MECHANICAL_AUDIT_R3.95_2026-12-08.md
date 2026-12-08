# MECHANICAL AUDIT R3.96 — 2026-12-08 — corrected 2U coordinate interpretation

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Baseline: RESTORE MASTER R3.95; geometry clarification R0.3.
Scope: mechanical documentation review. No PCB geometry, copper, footprint placement, electrical topology or fabrication exports changed.

## Confirmed dimensions and installed axes

- CAB-FENDER card outline in KiCad: **58 x 175 mm**, preserved unchanged.
- Installed orientation: **58 mm vertical (chassis Z)** and **175 mm front-to-back (chassis Y)**.
- Daughtercards stand vertically in planes parallel to chassis YZ, with the 58 mm lower edge seated in upward-facing 805 sockets on the horizontal MAINBOARD.
- Cards insert downward from above and extract vertically upward after top-cover and shared retainer removal.
- MAINBOARD R0.3 outline: **140 x 170 mm** candidate.
- Four 805 placeholder socket centres: (24.0,137.0), (50.6,137.0), (77.2,137.0), (103.8,137.0) mm.
- Slot centre pitch: 26.6 mm; implied laminate-to-laminate free gap: 25.0 mm.
- MAINBOARD R0.3 contains no NPTH mounting holes; its committed NPTH drill export is empty.
- CAB card J1 has eight active F.Cu edge fingers, 3.96 mm pitch, 2.8 x 5.5 mm nominal pads. The 5.5 mm pad length is not verified connector engagement depth.

## 2U fit — orientation issue CLOSED; dimensional stack-up OPEN

The previous R3.95 concern that 175 mm might be the vertical card height was incorrect and is withdrawn. The approved and binding orientation is 58 mm vertical and 175 mm front-to-back. This is compatible in principle with a 2U enclosure and the project requirement that usable card height be around/below 60 mm.

Do not infer a full mechanical pass from that orientation alone. The real 2U internal vertical stack-up must still be dimensioned:
- chassis floor thickness and floor datum;
- MAINBOARD standoff height and board thickness;
- socket body height and actual card seating datum;
- card insertion depth / exposed vertical card envelope;
- retainer comb height, groove and contact land;
- top-cover inner plane, fasteners and tolerances.

Acceptance requires positive clearance with tolerance and a secure retainer. No guessed stack-up dimensions are introduced.

## Additional mechanical blockers

1. **MAINBOARD mounting:** no chassis mounting-hole pattern exists. Hole locations require actual chassis datum and clearance study; do not guess coordinates.
2. **805 connector identity and mating:** current footprint is a placeholder. Seller listing data (53 x 8.7 x 16.3 mm body, 46 mm mounting-hole spacing, 3.96 mm pitch) is not a manufacturer-controlled drawing for the delivered HONGQIWEI part. Exact mounting holes, tail geometry, accepted board thickness, contact-row orientation and insertion depth remain unverified.
3. **Card contact engagement:** verify physical connector spring contact wipe, card thickness, finger width/length, finish and seating stop. Do not equate 5.5 mm copper-pad length with proven engagement.
4. **Insertion/removal swept volume:** no coordinated 3D assembly proves the complete 58 x 175 mm card clears connector bodies, solder tails, MAINBOARD components, harness plugs and wires throughout vertical insertion/removal.
5. **Top retention:** common retaining bar is approved architecture, but height, groove width, contact land, positive stop, fasteners and component clearance are not dimensioned.
6. **Front-panel/rear clearance:** the binding requirement is that no part of a fully seated card crosses the inner front-panel plane. MAINBOARD rearward offset, card front datum, panel hardware and cable bend radius still need a dimensioned check.
7. **MAINBOARD envelope and placement:** 140 x 170 mm is a candidate outline; its mounting, chassis placement, component keepouts and rear cable/PSU clearances are not yet proven.

## Separate PCB readiness warning (not a mechanical pass/fail)

The committed CAB-FENDER DRC report for current R0.7 placement records 8 copper-to-edge findings at intentional J1 edge fingers and **133 unconnected pads**. The eight edge findings require a narrowly scoped J1 exception; 133 unconnected pads mean the CAB card is not electrically complete/fabrication-ready. This does not invalidate its approved 58 x 175 mm outline.

MAINBOARD R0.3 report records 0 DRC violations, 0 unconnected pads and 0 footprint errors. This is electrical CAD validation only; mechanical release is not implied.

## Next mechanical actions

1. Build a dimensioned 2U vertical stack-up using actual chassis, standoffs, MAINBOARD, connector, card insertion and top-retainer measurements.
2. Obtain and measure the delivered HONGQIWEI 805 connector; replace placeholder footprint with verified mechanical geometry and mating datum.
3. Produce coordinated assembly section and full card insertion/removal swept-volume check.
4. Derive MAINBOARD mounting-hole positions from actual chassis and verify fastener/connector/cable clearances.
5. Dimension shared top retaining bar and extraction clearance.
6. Verify front-panel exclusion and rear cable bend radius with all rearward-projecting hardware included.
7. Re-run mechanical validation and KiCad DRC after any approved geometry change.

## Release state

- CAB outline 58 x 175 mm: **APPROVED / PRESERVE**.
- CAB orientation 58 mm vertical, 175 mm depth: **CONFIRMED**.
- MAINBOARD outline 140 x 170 mm: candidate, not mechanically released.
- Four-slot positions and 26.6 mm pitch: retained baseline.
- 2U vertical stack-up: **OPEN — MEASURE / VERIFY**.
- 805 exact part and seating geometry: **OPEN — HOLD**.
- MAINBOARD mounting holes: **OPEN**.
- Full insertion swept volume: **OPEN**.
- Top retention bar: **OPEN**.
- Front-panel/rear clearance: **OPEN**.
- CAB electrical completion: **OPEN — 133 unconnected pads in current report**.

No fabricated dimensions, guessed chassis holes or unverified connector dimensions have been adopted.
