# MAINBOARD Variant 2 — routing feasibility R0.1
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source PCB: `MAINBOARD_VARIANT_2_PAD_CANDIDATE_R0.2_2026-12-08.kicad_pcb`
Source PCB blob: `115b539b527b44b581537253bba720f32e80fbde`
Rules: `HOME_ETCH_MANUFACTURING_RULES_R0.1_2026-12-08.md`

## Scope and status
This is a coordinate/topology feasibility audit of the unrouted Variant 2 placement candidate. It is not a routed PCB.
- 38 footprints, 155 pads, 28 named nets.
- 0 F.Cu segments, 0 vias, 0 copper zones.
- Board outline: 140 x 170 mm.
- All existing pad/net assignments and component placements are preserved.
- No production track geometry is committed by this audit.

## Hard manufacturing envelope
For production copper: F.Cu only; no vias, B.Cu or wire links unless approved. Track width >=1.00 mm and copper-edge clearance >=1.00 mm are absolute minima, with 1.20–1.50 mm preferred wherever practical. Do not route between adjacent pads when their copper-edge gap is <1.00 mm. Keep robust THT annular rings. Do not narrow pads to make routing appear possible.

## Confirmed routing topology issue — J_SEL
The current J_SEL 2x4 footprint is at (120.0, 86.5), rotation 0 degrees. Its physical pad rows are:
- Pad 1/3/5/7 (row at Y=87.77): SLOT1/2/3/4_SIM_A_OUT, X=116.19/118.73/121.27/123.81.
- Pad 2/4/6/8 (row at Y=85.23): SLOT1/2/3/4_SIM_B_OUT, same X coordinates.

At the four 805 card connectors, the corresponding output source pads are:
- SIM_A: X=25.98/52.58/79.18/105.78, Y=139.00.
- SIM_B: X=33.90/60.50/87.10/113.70, Y=146.92.

This creates a row-order reversal for each A/B pair: SIM_A starts on the upper source row but is assigned to the lower J_SEL row; SIM_B starts on the lower source row but is assigned to the upper J_SEL row. Direct monotonic one-layer routes for each pair therefore cross. This is a topological crossing, not something that can be solved by increasing track width or moving a bend. A one-sided board cannot implement all eight direct routes in the current physical pin mapping without a boundary detour, a pin-map change, a connector relocation/reorientation, or another approved architectural measure.

### Lowest-impact candidate for user approval (not applied)
Keep J_SEL in its current location and preserve left-to-right slot order, but swap the A/B net assignments within each adjacent physical pad pair:
- pad 1 <- SLOT1_SIM_B_OUT; pad 2 <- SLOT1_SIM_A_OUT
- pad 3 <- SLOT2_SIM_B_OUT; pad 4 <- SLOT2_SIM_A_OUT
- pad 5 <- SLOT3_SIM_B_OUT; pad 6 <- SLOT3_SIM_A_OUT
- pad 7 <- SLOT4_SIM_B_OUT; pad 8 <- SLOT4_SIM_A_OUT

This makes the physical row order agree with the source-pad row order and removes the four unavoidable pairwise crossings. It changes the 8-way cable pinout and therefore must not be applied without explicit user approval and a matching update to the selector harness/pinout documentation. The external selector remains one physical 1P8T selector; this proposal does not introduce a second selector.

## Other high-fanout / long-run nets
- +12V: 12 pads, including four 805 card slots, U6/U7, J_PWR/J_PWR_OUT, bypass capacitors and TP1.
- -12V: 12 pads, including four 805 card slots, U6/U7, J_PWR/J_PWR_OUT, bypass capacitors and TP3.
- PWR_0V: 13 pads, including four 805 card slots, input power, bypass capacitors, J_PWR_OUT and TP2.
- AGND: 13 pads, including the four card slots, U7, input return, bias resistors and TP4.
- CAB_INPUT: 11 pads, including two input contacts per CAB slot, U7 output/sense and TP5.
These are multi-terminal distribution nets. They require a deliberate trunk/branch plan and cannot be treated as isolated point-to-point airwires. PWR_0V and AGND remain distinct nets; do not merge them in copper.

## Local analog blocks to route after topology decisions
1. Instrument input/buffer: J_INST_IN, R1, U6, J_MODE.
2. Balanced line input/coupling and bias: J_LINE_IN, C5/C6, R2/R3.
3. Pad selection network: R4–R8, JP_PAD, U7 input pins.
4. Output/mode buffer: U7, J_MODE, J_SEL.
5. Four card slots: shared CAB_INPUT, power rails, AGND, and eight independent SIM output nets.

C5/C6 remain the approved underboard direct-solder lands on F.Cu; do not add holes or B.Cu.

## Validation limits
The source file was fetched from the stated branch and its footprint/pad/net geometry was inspected. No KiCad CLI/pcbnew parser or DRC was available in the working environment at the time of this audit. No routing, DRC, Gerber/plot review, 3D mechanical check, or physical etch test is claimed. This audit must not be used as fabrication approval.

## Next action
Resolve the J_SEL A/B row mapping before routing the eight selector feeds. In parallel, prepare separate local routing candidates for the analog blocks and power/ground distribution without modifying the source baseline. Preserve this document and the source candidate as return points.

## Additional local escape finding — INST_IN / R1 / U6
The INST_IN net has three pads: J_INST_IN.1 (10.095,32.0), R1.1 (12.92,40.0) and U6.3 (26.195,39.27). A direct R1.1-to-U6.3 segment is blocked by the adjacent R1.2 AGND pad at (23.08,40.0): the proposed straight centerline passes far inside the required pad-to-track clearance envelope. This cannot be solved by a wider trace.

A placement-only candidate worth testing in a separate PCB copy is to rotate R1 by 180 degrees, placing its INST_IN pad at approximately (23.08,40.0) and its AGND pad at (12.92,40.0). This would make the R1-to-U6.3 connection short and locally direct, but the J_INST_IN-to-R1 escape still needs a routed clearance check from the adjacent input connector pads. This rotation is a proposal only and has not been applied.

This confirms that local component orientation, not only global trace width, must be part of the routing process. Do not start production routing of this block until the R1 escape and U6 pin fanout have been checked with actual copper geometry.

## Decision and implementation update — user approved
The user approved arbitrary harness pin order and the A/B swap within each adjacent J_SEL pin pair. The remap is now implemented in the separate routing candidate (not in the immutable R0.2 source):
- odd pins 1/3/5/7 = Slot 1/2/3/4 SIM_B;
- even pins 2/4/6/8 = Slot 1/2/3/4 SIM_A.
The connector remains one 2x4 connector feeding one physical external 1P8T selector. Full pinout and harness labelling instructions are in `J_SEL_EXTERNAL_1P8T_SELECTOR_PINOUT_R0.4_2026-12-08.md`. The old R0.3 netlist remains unchanged; use `MAINBOARD_PAD_NETLIST_R0.4_SELECTOR_REMAP.csv` for the remapped candidate.

## First partial route completed
A separate candidate was created:
`MAINBOARD_VARIANT_2_ROUTING_CANDIDATE_R0.1_2026-12-08.kicad_pcb`
It contains 10 F.Cu segments at 1.20 mm width:
- 4 segments for INST_IN (J_INST_IN.1 → R1.1 → U6.3);
- 6 segments for INST_OUT (U6.2 and U6.6 → J_MODE.1).
R1 was repositioned and rotated in that candidate so R1.1 is at (23.08,40.00) and R1.2 at (12.92,40.00).

A static geometry screening script found no pad-clearance violations against unrelated pads at the 1.00 mm threshold and no cross-net track-spacing violations among the 10 segments. This is not KiCad DRC and does not establish fabrication readiness. The candidate still has most nets unrouted.
