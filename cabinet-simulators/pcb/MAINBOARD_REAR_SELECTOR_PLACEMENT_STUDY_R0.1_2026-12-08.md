# MAINBOARD REAR SELECTOR PLACEMENT STUDY R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB R0.4 blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`

## 1. Objective

Test whether moving the 2×4 IDC selector harness header J_SEL from the current upper-right location to a rear strip of an enlarged MAINBOARD reduces the eight independent output-route burden while preserving:
- four card slots at X=24.00, 50.60, 77.20, 103.80 mm;
- two independent simulation outputs per slot;
- one external 1P8T selector;
- one-sided F.Cu routing;
- minimum 1.00 mm track width and 1.00 mm edge gap.

No PCB changes are made in this study.

## 2. Current selector and output terminal coordinates

Current J_SEL center: (120.00, 86.50) mm, orientation 0°.
Current selector pads:
- Slot 1: x=116.19, SIM_A y=87.77; SIM_B y=85.23.
- Slot 2: x=118.73, SIM_A y=87.77; SIM_B y=85.23.
- Slot 3: x=121.27, SIM_A y=87.77; SIM_B y=85.23.
- Slot 4: x=123.81, SIM_A y=87.77; SIM_B y=85.23.

Card output pads:
- Slot 1: x=26.52; SIM_A y=138.98; SIM_B y=146.90.
- Slot 2: x=53.12; same two y coordinates.
- Slot 3: x=79.72; same two y coordinates.
- Slot 4: x=106.32; same two y coordinates.

The current output route lengths sum to approximately **890.6 mm** across eight nets. The sum of their Manhattan lower bounds using current endpoints is **880.2 mm**. This confirms that the present routing is already close to the geometric Manhattan lower bound; the opportunity is primarily endpoint/placement geometry, not simply eliminating arbitrary detours.

## 3. Rear J_SEL candidate: rotate 180° and reverse slot-pair pin assignment

Candidate orientation: 180°.
Candidate positions:
- 140 × 185 mm board: J_SEL center (120.00, 175.00) mm.
- 140 × 200 mm board: J_SEL center (120.00, 180.00) mm.

With 180° rotation, the physical A/B row order becomes:
- SIM_A row: pins 1,3,5,7 at the smaller Y coordinate.
- SIM_B row: pins 2,4,6,8 at the larger Y coordinate.

This matches the source card-pad order (SIM_A y=138.98 is above SIM_B y=146.90) and avoids the pair-order reversal present in the current 0° orientation.

To preserve monotonic, non-crossing slot order from left to right, the candidate pin assignment must reverse the slot pairs across the connector:
- Slot 1 SIM_A/B → pins 7/8 (leftmost physical pair after rotation).
- Slot 2 SIM_A/B → pins 5/6.
- Slot 3 SIM_A/B → pins 3/4.
- Slot 4 SIM_A/B → pins 1/2 (rightmost physical pair).

This preserves the independent eight-output topology and keeps SIM_A/SIM_B on separate physical IDC rows, but it changes the current pin-to-slot sequence documented in the existing selector net map. It is therefore a **routing study option only**, not an approved pinout change. The PCB, netlist and harness documentation must not be changed until the user approves this mapping.

## 4. Manhattan lower-bound comparison

For the 140×185 mm option, J_SEL center Y=175 mm:
- pad row SIM_A at Y=173.73 mm;
- pad row SIM_B at Y=176.27 mm;
- footprint nominal envelope about 10 mm deep, leaving about 5 mm from its rear edge to the Y=185 board edge.

For the 140×200 mm option, J_SEL center Y=180 mm:
- SIM_A at Y=178.73 mm;
- SIM_B at Y=181.27 mm;
- same nominal footprint depth, leaving about 15 mm from its rear edge to Y=200.

| Slot | 185 mm board: A+B Manhattan (mm) | 200 mm board: A+B Manhattan (mm) |
|---|---:|---:|
| 1 | 243.46 | 253.46 |
| 2 | 195.34 | 205.34 |
| 3 | 147.22 | 157.22 |
| 4 | 99.10 | 109.10 |
| **Total** | **685.12** | **725.12** |

Compared with the current endpoint lower bound of 880.2 mm:
- 185 mm rear placement reduces the eight-route Manhattan lower bound by approximately **195.1 mm (22.2%)**.
- 200 mm rear placement reduces it by approximately **155.1 mm (17.6%)**.

These are endpoint lower bounds, not predicted routed lengths or proof of route feasibility. They exclude pad fanout, track clearance, obstacles, bends and shared-bus conflicts.

## 5. Rear-edge and mechanical trade-off

- 185 mm board with J_SEL centered at Y=175 gives only about 5 mm nominal rear-edge margin to the footprint envelope. This is compact, but cable/receptacle access and edge clearance need checking.
- 200 mm board with J_SEL centered at Y=180 gives about 15 mm nominal rear-edge margin. It offers more room for connector access, mounting and routing, at the cost of 15 mm additional board depth over the 185 mm option.
- Both candidate positions remain within the CAB card depth envelope Y=37…237 mm. J_SEL at X≈120 mm is to the right of the four card planes, not directly in a card plane.
- H4 is currently at (117,145). Candidate J_SEL centers are 30–35 mm away in Y; hole-to-connector body, cable and fastener clearance still needs exact mechanical-envelope review.
- Do not infer the mating plug/cable bend envelope from the PCB header footprint alone.

## 6. Preliminary route topology

A plausible no-crossing ordering exists if:
1. Each slot's two output pads escape laterally from the active pad row into the open inter-slot corridor.
2. The two traces remain ordered SIM_A then SIM_B while traveling toward the rear.
3. The four slot pairs remain ordered Slot 1, 2, 3, 4 from left to right.
4. The rear J_SEL is oriented 180° and uses the reversed slot-pair pin assignment above.

Each source pair has 7.92 mm Y separation; the rear connector row spacing is 2.54 mm. A pair therefore needs controlled convergence in the rear routing region. At the exact 1.00/1.00 mm rule, two parallel tracks require a 3.00 mm corridor; the four pairs can be kept as separate groups while approaching the rear header.

Critical unresolved interaction: the +12V, -12V, PWR_0V, CAB_INPUT and AGND distributions also need to reach all four sockets. Their branches/trunks may occupy or cross the same inter-slot escape corridors. The no-crossing observation for the eight outputs is not a complete-board route solution.

## 7. Findings

- Rear placement of J_SEL is geometrically promising and materially improves the endpoint lower bound.
- The 185 mm outline is the more compact routing candidate, but has only about 5 mm nominal rear-edge margin for the header footprint.
- The 200 mm outline gives more mechanical and routing margin, but the output lower bound is 40 mm longer if the header is placed at Y=180.
- The 180° header orientation plus reversed slot-pair pin assignment is the key candidate to avoid A/B pair inversion and maintain slot ordering.
- The pin mapping change is not approved and must not be silently applied.

## 8. Status

- Coordinate calculations completed from actual R0.4 pad coordinates.
- No PCB footprint, track, net assignment, outline or mounting hole changed.
- No complete 1.00/1.00 mm route has been demonstrated.
- No KiCad DRC, 3D Viewer, connector mating-envelope check or physical test was run.
- Next: compare this rear-selector arrangement with a fixed-pinout alternative, then lay out shared rail/CAB_INPUT/AGND trunks and check all escape corridors together.
