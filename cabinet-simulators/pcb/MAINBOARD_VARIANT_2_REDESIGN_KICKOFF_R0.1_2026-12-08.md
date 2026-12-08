# MAINBOARD VARIANT 2 REDESIGN KICKOFF R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Untouched Variant 1 source: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. User decision recorded

- Preserve the existing MAINBOARD R0.4 exactly as **Variant 1**.
- Do not delete, overwrite, re-route, or otherwise modify the R0.4 source file.
- Develop a separate **Variant 2** as a new PCB candidate derived from the same electrical baseline, but with a fresh placement/routing plan.
- Variant 2 must target home toner-transfer construction: F.Cu only, minimum 1.00 mm track width and minimum 1.00 mm track-to-track copper edge clearance. Prefer larger dimensions where practical.
- No vias, B.Cu tracks, wire jumpers, topology changes, or unapproved connector/pinout substitutions.
- C5/C6 mounted on the underside of MAINBOARD, lying flat, is an allowed option to evaluate; it is not yet selected.

## 2. Baseline audit carried forward

The untouched R0.4 source contains 38 footprints, 114 active pad/net assignments across 27 nets, and 763 F.Cu track segments. Its width distribution is 755 × 0.20 mm, 7 × 0.45 mm and 1 × 0.15 mm. It is not compliant with the new fabrication rules and cannot be made compliant by global width inflation.

The 114 active pad/net assignments previously matched the companion pad/netlist CSV 114/114. Keep the existing electrical connectivity and net identities as the reference unless the user approves a deliberate circuit change.

## 3. Variant 2 design approach

Variant 2 is a board-wide redesign, not a local patch of C5/C6.

Required order:
1. Preserve and parse the complete R0.4 connectivity, pad geometry, mounting holes, card-slot coordinates and board outline.
2. Build a placement/block plan for power distribution, PWR_0V, AGND, CAB_INPUT, four 805 card interfaces and the eight independent simulation outputs.
3. Retain four card-slot center planes at X=24.0, 50.6, 77.2 and 103.8 mm, Y=137 mm unless a later mechanical study proves a change necessary.
4. Keep exactly one external physical 1P8T selector. Use two physically separate four-signal cable sockets on MAINBOARD, each serving two adjacent card slots. These are cable interfaces to the one selector, not two selectors.
5. The currently studied real connector candidate is Amphenol FCI 75869-130LF with mating receptacle 71600-104LF. It remains provisional pending exact footprint, mating plug/cable exit and 3D clearance checks.
6. Re-plan the power/return trunks before detailed signal routing. Route AGND separately from PWR_0V.
7. Route the eight output nets independently to the two four-signal sockets. Do not merge any outputs on the PCB.
8. Route all remaining nets on F.Cu and perform a full copper-edge geometry audit before calling the candidate routed.

The previous studies identify a promising rotated 2×2 socket location in each inter-slot corridor (centers approximately (37.82,145.00) and (91.02,145.00) mm), but the Slot 2/4 outputs still require rear bypass routes around the 805 bodies. This is a candidate geometry only, not a selected or routed placement.

## 4. C5/C6 underside option — evaluation gate

The underside lying-flat option may solve the top-side 16 mm card-edge height conflict, but it creates a separate bottom Z-envelope. Before selecting it, establish:
- MAINBOARD underside-to-enclosure-floor distance at the capacitor locations;
- standoff height and mounting hardware positions;
- capacitor body height in the chosen lying orientation;
- THT lead protrusion and solder-fillet height below the PCB;
- clearance to wiring, chassis features and any adjacent PCB;
- hand-soldering access and future serviceability.

Mounting components on the underside does not permit B.Cu routing. Copper remains F.Cu only. Do not create the underside placement in the PCB until the Z-stack is grounded in the enclosure/mechanical model.

The top-side lying-flat trial at C5 (35.6,64.0), C6 (35.6,92.0), both 90°, remains an alternative only. It has a nominal 1.0 mm bare-card-face clearance on the Slot 1 side and is not accepted for final assembly without CAB-card component/lead envelopes.

## 5. Hard release gates

A Variant 2 PCB must not be described as fabrication-ready until all of the following are true:
- every required net is fully connected;
- F.Cu only; no unapproved vias/jumpers;
- every routed track is at least 1.00 mm wide;
- every separate track-to-track copper edge gap is at least 1.00 mm;
- fixed THT pad clearances are measured and any unavoidable fixed-pad exceptions are explicitly listed;
- no obsolete/orphaned track stubs or unintended shorts;
- card-edge paths meet the local 16.0 mm maximum physical-height envelope, including bodies, leads, solder, plugs and tolerance;
- the CAB-card component/lead envelopes are checked on both facing sides;
- KiCad DRC is actually run with matching rules and its report is retained;
- KiCad 3D assembly/collision review is actually run;
- toner-transfer artwork and a test coupon are produced only after the above checks pass.

## 6. Current status

- Variant 1 R0.4 is preserved unchanged.
- Variant 2 has been authorized as a separate redesign direction.
- No new PCB routing is claimed by this kickoff record.
- No C5/C6 underside mounting is selected.
- No KiCad DRC, 3D Viewer or physical fit/etch test is claimed.
- The next engineering artifact must be a separate Variant 2 PCB candidate and its block/placement plan; do not overwrite R0.4.
