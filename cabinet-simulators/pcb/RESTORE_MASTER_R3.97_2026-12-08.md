# RESTORE MASTER R3.97 — 2026-12-08 — MAINBOARD mounting study

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous restore master: R3.96
Previous checkpoint commit: `1554dc816c0e58ca15fabb63a91f20f156365606`
This checkpoint follows the MAINBOARD chassis mounting study commit `53b6d8949f19add010fcb4dc8976d81904a95468`.

## Binding card orientation — unchanged

- CAB-FENDER daughtercard outline remains **58 × 175 mm**.
- 58 mm is vertical (chassis Z); 175 mm is front-to-back depth (chassis Y).
- Daughtercards stand vertically in the YZ plane, lower 58 mm edge seated in upward-facing sockets on the horizontal MAINBOARD.
- Cards insert downward from above and extract vertically upward after removing the top cover and shared retainer.
- No change to the approved card outline or orientation.

## Preserved PCB baseline

- MAINBOARD R0.3 candidate outline: **140 × 170 mm**, 1.6 mm board thickness.
- Four placeholder 805 slot centres: (24.0,137.0), (50.6,137.0), (77.2,137.0), (103.8,137.0) mm.
- Slot pitch 26.6 mm; nominal 25.0 mm clear gap between 1.6 mm card laminates.
- MAINBOARD electrical R0.3 DRC report: 0 violations, 0 unconnected pads, 0 footprint errors.
- CAB-FENDER R0.7 remains electrically incomplete; previous audit reports 133 unconnected pads.
- No PCB geometry, copper, footprint placement, electrical topology or fabrication exports were changed by the mounting study.

## New mechanical finding — MAINBOARD chassis mounting

Study: `MAINBOARD_CHASSIS_MOUNTING_STUDY_R0.1.md`

- Actual MAINBOARD R0.3 file was inspected. It contains **zero NPTH mounting holes**.
- Its committed NPTH drill export is empty.
- Existing tracks occupy areas that prevent blindly adding four corner holes. A left-edge track corridor is close to X≈7.87 mm over much of Y≈34.3…135.9 mm; the right-middle region has selector/harness constraints.
- A four-point non-collinear support arrangement is proposed for evaluation, but no hole coordinates, drill diameter, fastener or standoff height are frozen.
- The repository does not yet contain a controlled drawing or measured chassis mounting datum. Absolute mounting coordinates must not be guessed.
- No mounting holes were added and no copper was moved.

## Mechanical status

- 58 mm vertical / 175 mm front-to-back card orientation: **CONFIRMED**.
- MAINBOARD outline 140 × 170 mm: **CANDIDATE — preserved**.
- MAINBOARD chassis mounting points: **OPEN — zero NPTH holes present**.
- Chassis datum, support type, fasteners and standoff height: **OPEN — actual chassis/hardware measurements required**.
- HONGQIWEI 805 exact part, body/tails, mounting holes and seating geometry: **OPEN — placeholder only**.
- Full insertion/removal swept-volume check: **OPEN**.
- Top retention bar dimensions and extraction clearance: **OPEN**.
- Front-panel exclusion, rear cable bend radius and 2U stack-up: **OPEN**.
- Fabrication release: **NOT AUTHORIZED**.

## Next actions

1. Obtain or measure the exact 2U chassis and establish floor/front/side datums.
2. Measure the actual 805 connector and verify a 1:1 mating coupon.
3. Position MAINBOARD against the real chassis datums and card seating plane.
4. Define support hardware and mounting points, then add NPTH holes and reroute only with preserved netlist.
5. Check full card insertion/removal, retainer, cover, front panel and cable bend radius.
6. Re-run KiCad DRC and inspect the resulting drill/gerber exports.

This checkpoint records the verified absence of MAINBOARD mounting holes and the required evidence for adding them. It does not claim that the mechanical assembly is complete.
