# MAINBOARD split selector topology study R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Baseline PCB: `cabinet-simulators/pcb/MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb`
Baseline blob SHA: `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`
Previous restore master: R4.08

## 1. Newly confirmed design freedom

The user confirmed that the order of the eight independent output connections at the external selector is unrestricted. The user also accepts splitting the interface into two groups of four connectors placed in different locations.

Therefore, the PCB-side pin order may be assigned to minimize routing. The eight nets must nevertheless remain electrically independent:
- SLOT1_SIM_A_OUT
- SLOT1_SIM_B_OUT
- SLOT2_SIM_A_OUT
- SLOT2_SIM_B_OUT
- SLOT3_SIM_A_OUT
- SLOT3_SIM_B_OUT
- SLOT4_SIM_A_OUT
- SLOT4_SIM_B_OUT

No outputs may be combined on MAINBOARD 1. The external 1P8T selector remains the only selection point. Its common output still leaves MAINBOARD 1 toward MAINBOARD 2; no audio return is introduced.

## 2. Important geometric constraint: the card planes

The four card center planes are X=24.0, 50.6, 77.2 and 103.8 mm. Their depth envelope is Y=37…237 mm.

The active output pads in the existing 805 footprints are on the +X side of each card plane:
- Slot 1: X=26.52 mm
- Slot 2: X=53.12 mm
- Slot 3: X=79.72 mm
- Slot 4: X=106.32 mm

The SIM_A/SIM_B source pad rows are Y=138.98 and 146.90 mm.

This means the four output pairs do not all emerge into one shared inter-card corridor. Each pair initially emerges on the right-hand side of its own card plane. In particular:
- Slot 1 pair emerges into the slot-1/slot-2 gap.
- Slot 2 pair emerges into the slot-2/slot-3 gap.
- Slot 3 pair emerges into the slot-3/slot-4 gap.
- Slot 4 pair emerges outside the slot-4 plane.

Consequently, a route that simply draws all eight outputs toward a selector at the right side, or groups adjacent slots in one inter-card gap, must cross intervening vertical card planes. Such crossings must go around a card end; they cannot be assumed to pass through the card substrate.

The CAB card rear edge is Y=237 mm. A rear crossover corridor therefore requires the MAINBOARD outline to extend beyond Y=237 mm. The existing 140×170 mm board and the 140×200 mm exploratory outline do not provide a rear crossover corridor.

## 3. Candidate A — two four-way output connectors in separate card gaps

Study placement:
- Connector group A: centered approximately at X=37.3 mm, Y=238 mm, in the slot-1/slot-2 gap.
- Connector group B: centered approximately at X=90.5 mm, Y=238 mm, in the slot-3/slot-4 gap.
- Each connector is a 2×2 arrangement of four isolated THT signal pads, with a provisional 5.08 mm pad pitch in both axes and nominal 2.2 mm pad diameter/width.
- This is a geometric pad-field proposal, not a selected commercial connector or approved footprint.
- A 5.08 mm pitch with 2.2 mm pads leaves 2.88 mm copper edge-to-edge, exceeding the 1.00 mm copper clearance requirement.
- Each group carries two slots × SIM_A/SIM_B. The exact pin order within each group can be chosen to match the cleanest routing.

Routing topology:
- Group A collects Slot 1 directly in the slot-1/slot-2 gap and Slot 2 after its two output traces pass around the rear end of card 2 (Y>237 mm).
- Group B collects Slot 3 directly in the slot-3/slot-4 gap and Slot 4 after its two output traces pass around the rear end of card 4 (Y>237 mm).
- Each group therefore needs a four-trace corridor, not an eight-trace corridor.
- Theoretical corridor width for four 1.00 mm traces with 1.00 mm edge gaps is 7.00 mm, excluding side margins and fanout.
- Both 2×2 pad fields fit geometrically within the 25.0 mm bare-card gap, subject to the final connector body, component-height and CAB-card component/solder-envelope checks.

Approximate endpoint Manhattan lower bound, using connector centers X=37.3/90.5 and Y=238 mm:
- Horizontal sum for all eight output nets: 86.08 mm.
- Direct vertical sum to the two pad rows (Y=235.46/240.54): 760.48 mm.
- Raw sum: 846.56 mm.
- Slot 2 and Slot 4 each need to cross their card plane around the rear edge. With a provisional crossover line at Y=239 mm, the two SIM_A routes in those slots add approximately 10.62 mm per affected slot, for an adjusted geometric lower bound of approximately **867.80 mm**.

This remains a lower bound, not a completed route. It excludes pad fanout, bend geometry, track-to-pad clearance, neighboring nets, power/ground buses, connector body dimensions, card tolerances and cable access.

Mechanical outline implication:
- The PCB must extend beyond Y=237 mm. A provisional 140×250 mm outline (Y=0…250) gives a 13 mm rear extension beyond the card envelope.
- The connector centers at Y≈238 mm leave only about 7 mm from the connector's approximate 10 mm-long body envelope to the rear board edge. This is a tight but plausible study envelope; actual body and cable exit dimensions must be checked.
- The 140×250 mm outline is not approved. The rack's internal usable depth, rear wall, mounting holes, cable bend/access and front/rear service clearance must be checked before adopting it.

## 4. Candidate B — one eight-way connector

A single connector must be placed outside the card bank or in a rear/front perimeter region. A connector placed in an inter-card gap cannot accommodate eight independent outputs without overlapping card planes or their occupied envelopes.

The eight outputs need a theoretical 15.00 mm routing corridor (eight 1.00 mm traces plus seven 1.00 mm gaps), before side margins and fanouts.

The existing 2×4 FCI candidate is not suitable unchanged for the newly confirmed copper spacing:
- Existing pad pitch: 2.54 mm.
- Existing pad size: 1.70 mm.
- Copper edge gap: 0.84 mm.
- This is below the project's 1.00 mm copper-to-copper minimum. It must not be carried forward unchanged into a new toner-transfer candidate.

A new 8-way pad field with larger pitch could be considered, but its perimeter placement and card-plane crossover geometry need a separate detailed study.

## 5. Candidate C — front-edge crossover

The 140×200 mm outline has a front free band Y=0…37 mm before the CAB card depth begins. It is possible in principle to route around the front ends of the cards and regroup the outputs in this band.

However, the source pads are around Y=139…147 mm. A front-edge crossover creates long detours (approximately 100 mm to the card ends, before the final route to the connector). A preliminary endpoint estimate for two four-way groups near Y=20 mm is approximately 1,070 mm, excluding fanout and obstacles.

This is longer than the rear two-group candidate and competes for the front band with input, power and mounting hardware. It is retained as a fallback if the rack cannot accept a longer MAINBOARD.

## 6. Comparison

| Option | Preliminary route lower bound | Trace corridor | Outline implication | Assessment |
|---|---:|---:|---|---|
| Two 4-way groups at rear, one in each selected gap | ~867.8 mm | 7 mm per group | About 140×250 mm | Best current candidate |
| One 8-way connector at rear/perimeter | Not yet fully routed; 8 lines must cross card planes | 15 mm | Rear extension required | More congested |
| Two 4-way groups at front | ~1,070 mm | 7 mm per group | 140×200 mm may suffice | Longer fallback |

All figures are geometric lower bounds or preliminary endpoint estimates, not routed lengths and not proof of 1.00/1.00 mm feasibility.

## 7. Mandatory next calculations before any PCB edit

1. Reconstruct the exact source pad and track geometry for all eight output nets from the baseline PCB.
2. Draw explicit route corridors from each output pad to the two rear connector groups, including the Slot 2 and Slot 4 rear-end crossovers.
3. Include all existing +12V, -12V, PWR_0V, AGND and CAB_INPUT copper as obstacles; keep PWR_0V and AGND separate.
4. Apply 1.00 mm minimum track width and 1.00 mm copper-edge clearance throughout. Do not thread traces between adjacent 805 pads where the fixed pad geometry cannot support the clearance.
5. Check whether each four-trace bundle can pass through its 25 mm card gap without conflict with the actual card component bodies, leads and solder joints. The bare card planes are only a first-stage envelope.
6. Recalculate the MAINBOARD outline, mounting-hole positions and rack-depth stack-up for 140×250 mm. Do not move mounting holes or other components without a documented reason.
7. Only after the route sketch passes should a new PCB candidate be created. Preserve R0.4 and all prior restore points.

## 8. Current decision

- User has approved unrestricted selector pin order and has accepted investigating two groups of four.
- The preferred topology for further study is **two four-way THT output groups**, one in the slot-1/slot-2 gap and one in the slot-3/slot-4 gap, with the Slot 2 and Slot 4 output pairs routed around their rear card ends.
- This is a study recommendation only. No PCB footprint, track, netlist, connector assignment or board outline has been modified.
- No KiCad DRC, 3D Viewer or physical fit check was run.
