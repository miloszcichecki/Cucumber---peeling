# MAINBOARD SPLIT SOCKET CONNECTOR AND FANOUT REVIEW R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Electrical/mechanical source PCB: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Source PCB blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. Architecture locked from user clarification

- One physical external 1P8T selector.
- Two separate four-signal sockets on MAINBOARD feed that one selector.
- Socket A carries Slot 1 SIM_A/SIM_B and Slot 2 SIM_A/SIM_B.
- Socket B carries Slot 3 SIM_A/SIM_B and Slot 4 SIM_A/SIM_B.
- Selector terminal order is unrestricted.
- Eight outputs remain separate until the external selector.
- No second selector and no duplicated simulation outputs.

## 2. Real connector family identified

A real 2×2, 2.54 mm THT connector family matching the previously considered 2×4 Amphenol FCI Quickie connector is available:

- PCB header: **Amphenol FCI 75869-130LF**, 4 positions, 2 rows, 2.54 mm pitch, vertical, shrouded, THT.
- Cable receptacle: **Amphenol FCI 71600-104LF**, 4 positions, 2 rows, 2.54 mm pitch, IDC cable-mount receptacle.
- The 4-position receptacle is specified without strain relief. This must be considered when designing the harness and cable restraint.
- Manufacturer-listed header dimensions: approx. 12.29 mm × 9.55 mm body footprint, 9.57 mm housing height.
- Receptacle housing height: approx. 10.60 mm.
- Exact connector drawings/3D models must be used before final footprint and mating-envelope approval.

Manufacturer/product references:
- Amphenol header 75869-130LF: https://www.amphenol-cs.com/product/75869130lf.html
- Amphenol receptacle 71600-104LF: https://www.amphenol-cs.com/product/71600104lf.html
- TME listing for 71600-104LF: https://www.tme.eu/en/details/71600-104lf/idc-connectors/amphenol-communications-solutions/

The connector family is a better-defined candidate than the generic 2×2 footprint model in R0.2. No connector footprint has yet been added to the PCB.

## 3. Physical corridor dimensions from the source board

The 805 footprint body envelope is approximately 53.0 mm × 8.7 mm, rotated 90° in the source PCB. For adjacent slots:
- Slot 1 body X envelope: approximately 19.65…28.35 mm.
- Slot 2 body X envelope: approximately 46.25…54.95 mm.
- Clear X gap between these two body envelopes: approximately **17.90 mm**.
- Slot 3/4 have the same geometry, shifted +53.2 mm.

A 75869-130LF header rotated 90° in the board plane has its 9.55 mm dimension across X and 12.29 mm dimension along Y:
- Center X=37.82 mm gives body X envelope approximately 33.045…42.595 mm.
- This leaves approximately 4.695 mm to the Slot 1 805 body and 3.655 mm to the Slot 2 805 body.
- Symmetric candidate for Socket B: center X=91.02 mm, between Slots 3 and 4.

This is a substantially better body-width fit than placing the 12.29 mm dimension across X at center X=39.82, which leaves only about 0.285 mm to the Slot 2 805 body.

Candidate Y positions:
- Y=150 mm: rotated header body Y envelope approx. 143.855…156.145 mm.
- Y=175 mm: rotated header body Y envelope approx. 168.855…181.145 mm.
- On a 140×185 mm board, Y=175 leaves only about 3.855 mm rear-edge margin in the rotated orientation.
- On a 140×200 mm board, Y=175 leaves about 18.855 mm rear-edge margin.
- The Y=150 option fits the existing 170 mm outline, but the header body overlaps the 805 connector bodies in Y; it relies on the lateral X gap between their bodies and therefore needs exact 3D/mating-plug verification.

## 4. Pad-row escape obstruction found

Actual 805 active output pad coordinates:
- Slot 1 active row X=26.52 mm.
- Slot 2 active row X=53.12 mm.
- Slot 3 active row X=79.72 mm.
- Slot 4 active row X=106.32 mm.

The opposite row of unconnected THT pads is also physically present:
- Slot 1 opposite row X=21.48 mm.
- Slot 2 opposite row X=48.08 mm.
- Slot 3 opposite row X=74.68 mm.
- Slot 4 opposite row X=101.28 mm.

The opposite-row pads are not empty routing space. They are fixed copper pads and drilled holes and must be cleared like other copper/physical obstacles.

For the inter-slot socket candidate at X=39.82, Y=175, a direct straight route from Slot 2 SIM_A source (53.12,138.98) to the left-column socket pad (41.09,173.73) passes within approximately **0.876 mm center-to-center** of the opposite-row pad at (48.08,150.86). This is a definite collision/clearance failure, not a marginal 1.00 mm violation.

The same mirrored obstruction applies to Slot 4 when its outputs are routed leftward toward the inter-slot socket. A direct route from Slot 2/4 to the socket cannot simply cross the opposite row of 805 pads. It must go around the 805 connector body (e.g. around its rear end) or the connector/pin architecture must be deliberately revised and approved.

Slot 1/3 output traces moving toward the right-hand inter-slot socket do not have this same opposite-row obstruction, but still need full pad-to-track checks.

## 5. Output-pair spacing check

For a 2×2 socket with 2.54 mm pitch, the four pad centers form a 2.54 mm square. With 1.00 mm traces, adjacent parallel tracks need at least 2.00 mm centerline spacing.

For direct straight-line routes from both slot output pads to a rear socket at Y=175, the minimum centerline distance between the SIM_A and SIM_B traces is only about **0.963 mm**. That is not acceptable: 1.00 mm tracks would overlap.

A lower socket position improves the direct endpoint geometry:
- At Y=155, the direct pair minimum centerline distance is about 2.004 mm — effectively no design margin.
- At Y=150, the direct pair minimum centerline distance is about 2.387 mm — nominal track-to-track edge gap about 1.387 mm.

However, Y=150 does not automatically solve the layout:
- the header body overlaps the 805 connector body envelope in Y and requires exact 3D fit review;
- Slot 2/4 traces still encounter the opposite-row pad obstacle if routed directly left;
- shared power/ground/CAB_INPUT routing is not yet incorporated.

Therefore none of these direct-line sketches is accepted as a finished route.

## 6. Mechanical interpretation

The 17.90 mm body-to-body X corridor between adjacent 805 connectors is large enough to investigate a rotated 75869-130LF header. With a 9.55 mm body width, the remaining nominal lateral space is about 8.35 mm total.

This does not yet include:
- the mated 71600-104LF receptacle envelope;
- IDC cable exit direction and bend radius;
- the cable restraint requirement (the 4-position receptacle has no strain relief);
- 805 card insertion/removal sweep;
- CAB-card component bodies and solder tails;
- hand-soldering access and assembly tolerance.

Do not approve the Y=150 rotated placement until these are checked.

## 7. Required routing direction

The current preferred topology remains two four-signal sockets for the one external selector, grouped by adjacent card pairs (Slots 1+2 and Slots 3+4).

The next routing study must:
1. Route Slot 1/3 outputs toward the local inter-slot socket without crossing the opposite-row 805 pads.
2. Route Slot 2/4 outputs around the far/rear end of their 805 connector body before returning to the same local socket.
3. Preserve at least 1.00 mm track width and 1.00 mm track-to-track edge clearance throughout.
4. Check track-to-pad clearances against all active and unconnected 805 pads, not only the active row.
5. Route +12V, -12V, PWR_0V, CAB_INPUT and AGND around the same output corridors; keep PWR_0V and AGND separate.
6. Compare rotated header positions Y=150 and Y=175 using the real mating connector envelope.
7. Only then decide whether 140×170, 140×185 or 140×200 is the best board outline.

## 8. Verification status

- Actual R0.4 source pad coordinates and connector body envelopes were used.
- Real 4-position header and mating receptacle part numbers were identified from manufacturer data.
- Direct output fanout was checked for trace-to-trace spacing and opposite-row pad obstruction.
- No PCB footprint, track, net assignment, outline or mounting hole was changed.
- No complete 1.00/1.00 mm route has been demonstrated.
- No KiCad DRC, 3D Viewer, connector mating-envelope test or physical toner-transfer test was run.
