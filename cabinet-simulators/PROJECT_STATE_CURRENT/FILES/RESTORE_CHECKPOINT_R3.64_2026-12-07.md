# RESTORE CHECKPOINT R3.64 — 2026-12-07

**Checkpoint created:** 2026-12-07 16:33 UTC (17:33 CET)  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `cab-fender-twin-bassman`  
**Branch HEAD at checkpoint:** `848ca2cdc358c8fe0d07c0268dd5a85b8eeea5ca`  
**Previous durable checkpoint:** `RESTORE_CHECKPOINT_R3.63_2026-12-07.md`  
**User-confirmed execution priority:** finish MAINBOARD; correct CAB-FENDER; continue and close SM57 in parallel. All three remain active.

## 1. MAINBOARD — current state and next work

Native board: `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`

Latest generated report: `pcb/MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt`  
Latest DRC diagnostic: `pcb/MAINBOARD_4SLOT_PLACEMENT_DRC_R0.1.txt`

- Provisional outline 100 × 140 mm; not mechanically frozen.
- 21 footprints; 41 F.Cu track segments; 0 vias; no B.Cu tracks/zones.
- Latest DRC: **0 geometric violations, 41 unconnected pads, 0 footprint errors**.
- The 41 unconnected pads include the four 805 slot power/ground interfaces and selector throw connections, which are intentionally not to be shorted together. The 805-facing connector geometry is still provisional and must not receive connector-facing copper until the physical mating connector/tail map, PCB thickness, edge geometry and insertion orientation are verified.
- Existing local routes include U6.2–U6.6 BUFFER_OUT feedback, local ±12 V bypass links, PWR_0V bypass return, J_INPUT.2–J_OUTPUT.2 AGND, selector commons/test-point spurs and J_INPUT.1–JP1.1–U6.3 input trunk.
- R1.1–JP1.1 is an intentional 25 mm insulated THT wire jumper; document and retain it.
- Continue closing safe, verified non-805 local nets (power-entry, AGND, test points and accessible external I/O) without fan-out of BUFFER_OUT to all slot inputs and without bridging isolated selector throws.
- Do not claim MAINBOARD complete until its permitted connectivity is closed and mechanically verified connector interfaces are resolved.

## 2. CAB-FENDER — current state and mandatory correction

Native board: `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`  
Controlled physical netlist: `pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`  
New partition validator: `pcb/validate_cab_fender_module_partition.py`

Hard topology:
- Twin is one complete independent module: `TWIN_IN → complete Twin processing → TWIN_OUT`.
- Bassman is another complete independent module: `BASSMAN_IN → complete Bassman processing → BASSMAN_OUT`.
- The selector chooses one complete module. No common signal input, output, summing node, shared signal stage or interleaved path.
- Shared nets only: +12V, -12V, PWR_0V and AGND.
- U3 is one physical DIP14 quad package with separate amplifier sections assigned to Twin and Bassman; it is a boundary package, not a common signal stage.
- J1 is a common physical interface footprint with separate input/output contacts for the two modules; connector mechanics remain provisional.
- Board outline remains **58 × 120 mm**, with **5 mm top retention keepout**. Never restore the rejected 160 × 78 mm envelope.
- Single-sided F.Cu, no vias/B.Cu copper; THT passives/DIP sockets; F.SilkS blank. Do not fabricate.

Latest successful workflow: [47867666173](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47867666173), commit `1870a4d37e12cbea1210263276b2b68528f4859f`, completed SUCCESS. It passed:
- controlled 112-row manifest validation;
- independent Twin/Bassman partition test;
- MAINBOARD selector/pad isolation test;
- native KiCad generation for both boards;
- F.Cu-only/no-via contract check;
- diagnostic KiCad DRC and artifact upload.

**Important interpretation:** the workflow passing does NOT mean CAB-FENDER placement is fixed. It generated the existing placement from the current generator. CAB-FENDER DRC diagnostic still reports 0 geometric violations, 223 unconnected pads, 0 footprint errors; only three local F.Cu links are present. The old placement report still shows U1–U5 lined horizontally and components globally packed; functional-zone labels do not enforce physical module grouping. The earlier audit `pcb/CAB_FENDER_ROUTING_READINESS_AUDIT_R0.1_2026-12-07.md` documents the global MaxRects packing bug.

Next CAB-FENDER tasks:
1. Preserve all existing schematic/netlist/validated electrical results and current board as reference; do not restart electrical design.
2. Correct generator and functional map so every reference is assigned exactly once to TWIN, BASSMAN, SHARED_POWER_GROUND, physical boundary package U3, or interface J1.
3. Build separate, coherent physical regions with sequential signal flow inside each complete module; do not interleave Twin/Bassman components. Keep common supply/AGND routing controlled to limit crosstalk.
4. Generate candidate boards separately, score placement by same-net distance, feedback-loop compactness, bypass distances and crossover demand; verify 58 × 120 mm and top keepout.
5. Run KiCad geometry/DRC; only after selecting a valid placement begin verified routing. Keep J1 placeholder and no edge copper until actual mating part/drawing is verified.
6. If both independent complete modules cannot fit within the fixed envelope, report the real constraint; do not silently enlarge or merge the paths.

## 3. SM57 — current state and remaining gates

Preferred prototype op-amp remains TI TLE2074AIN PDIP-14 in THT socket for serviceability/package commonality, not because it has lower noise. OPA1656 remains the comparison candidate.

Previously completed evidence to preserve:
- source-level sweep and analytical loading regression PASS;
- on-axis transfer fit approximately 0.4615 dB RMS;
- XSPICE behavioral transfer and physical MFB candidate PASS;
- TLE2074AIN vs OPA1656 physical-model A/B: max AC delta 0.0137 dB at 15 kHz; transient extrema deltas approximately 2.061% / 2.081%, within 0.15 dB / 5% limits;
- 140 dB SPL-equivalent internal headroom screen: worst SUM2 1.0795 Vpk at 5.36 kHz, below 9.5 Vpk guard;
- pulse late-tail 0.057 mV p-p for 0, 100 pF, 470 pF and 1 nF loads;
- macro-model noise 20 Hz–20 kHz: TLE2074AIN 20.8045 µVrms output / 18.4464 µVrms input-referred; OPA1656 13.2349 / 12.0798 µVrms. TLE is ~3.93 dB noisier in this model; retained for THT package commonality/serviceability, not noise.
- Shared-rail crosstalk workflow [47862460217](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47862460217) passed XSPICE ngspice 47 two-way diagnostic at 0.10 Ω and 0.50 Ω. These are rail-mediated coupling only, not internal package/physical PCB crosstalk.
- 1.00 Ω feed stress case timed out in workflow 47860868319; it remains DEFERRED, NOT PASS.

Still OPEN:
- full loop-gain/phase-margin proof;
- true quad-package internal crosstalk and physical shared-rail/PCB parasitic coupling;
- full passive tolerance corners;
- hardware noise/listening checks;
- freeze source/load boundary;
- separate investigation of 1 Ω stress case.

Do not production-freeze SM57 until the open gates have real evidence.

## 4. Work order on resume

All three streams are active as explicitly requested by the user:
1. Finish MAINBOARD permitted, verified connections; maintain selector and 805 isolation constraints.
2. Correct CAB-FENDER generator and produce a logically ordered, physically separate Twin/Bassman placement; validate before routing.
3. Continue SM57 stability/crosstalk/tolerance/hardware closure in parallel.

Preserve prior stable files and baselines. Do not redo completed simulations or audits without a specific failure requiring it. Do not report fabrication readiness from placement-only DRC. Create the next restore point after another meaningful validated stage.
