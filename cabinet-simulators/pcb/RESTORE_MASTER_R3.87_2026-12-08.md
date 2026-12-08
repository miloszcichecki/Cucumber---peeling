# RESTORE MASTER R3.87 — 2026-12-08 — selector and inter-board correction

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Source base for MAINBOARD R0.3: `c6e40ac75e4229bfee92c92d1ba3d819c68e0739`
Latest source/documentation commit at checkpoint: `74b6a03db02a42fb533e9c5b1b10e393276f7dc2`
Workflow: MAINBOARD R0.3 build #45, run ID `48117802637`, head `74b6a03db02a42fb533e9c5b1b10e393276f7dc2`
Status at capture: workflow in progress; no R0.3 routed PCB or DRC result confirmed. NOT a fabrication release.

## 1. Latest user correction — binding

This checkpoint supersedes earlier MAINBOARD maps that placed CAB_SELECTED on MAINBOARD 1:
- MAINBOARD 1 has no ninth CAB_SELECTED selector contact.
- The external 1P8T selector has exactly eight throws, one for each of the eight independent CAB simulations.
- The selector common CAB_SELECTED goes directly from the external selector to MAINBOARD 2.
- MAINBOARD 1 → MAINBOARD 2 inter-board harness carries exactly four conductors: +12V, PWR_0V, -12V, AGND.
- AGND remains separate from PWR_0V.
- MAINBOARD 1 has no audio return from MAINBOARD 2, no MIC_OUT, no system OUTPUT, and no duplicated simulation outputs.
- MAINBOARD 2 owns microphones, selection/position/axis manipulation, final output driver and system OUTPUT.

## 2. MAINBOARD R0.3 architecture and pad map

The eight selector throws are provisionally divided into two 4-position connectors:
- J_SEL_A: 1=SLOT1_SIM_A_OUT, 2=SLOT1_SIM_B_OUT, 3=SLOT2_SIM_A_OUT, 4=SLOT2_SIM_B_OUT.
- J_SEL_B: 1=SLOT3_SIM_A_OUT, 2=SLOT3_SIM_B_OUT, 3=SLOT4_SIM_A_OUT, 4=SLOT4_SIM_B_OUT.

This is a mechanical proposal only; it does not change the selector truth table. Connector family/order codes remain subject to finger-access, extraction-force, mating and sourcing verification.

J_PWR_OUT has exactly four contacts:
1=+12V, 2=PWR_0V, 3=-12V, 4=AGND.

CAB_SELECTED is not present in the MAINBOARD 1 netlist. MAINBOARD 2 receives the external selector common directly on its own input connector; the AGND reference arrives over the four-conductor power/reference harness.

Removed from MAINBOARD 1 R0.3:
- all old J_SEL pad rows including pad 9;
- J_MIC_IN;
- TP6 CAB_SELECTED.
No CAB_SELECTED net remains in the R0.3 manifest.

## 3. R0.3 source files

- `cabinet-simulators/pcb/MAINBOARD_PAD_NETLIST_R0.3.csv`
- `cabinet-simulators/pcb/generate_mainboard_placement_r03.py`
- `cabinet-simulators/pcb/route_mainboard_known_nets_r03.py`
- `cabinet-simulators/pcb/route_mainboard_slot_distribution_r03.py`
- `cabinet-simulators/pcb/route_mainboard_freerouting_r03.py`
- `cabinet-simulators/pcb/validate_mainboard_pad_netlist_r03.py`
- `cabinet-simulators/pcb/validate_mainboard_drc_r03.py`
- `cabinet-simulators/pcb/validate_card_edge_mating_r03.py`
- Candidate MC 1,5 3.81 mm THT footprint files for 2P/3P/4P connectors.
- `cabinet-simulators/pcb/MAINBOARD_SELECTOR_AND_INTERBOARD_ARCHITECTURE_R0.4_2026-12-08.md`
- `cabinet-simulators/pcb/MAINBOARD_1_TO_MAINBOARD_2_INTERFACE_R0.2.md`

The 2P/3P/4P connector footprints are marked CANDIDATE. Their drill/pitch geometry is provisional and must be checked against exact manufacturer drawings and delivered mating parts before any manufacturing claim. The 2×4 selector connector split is not a frozen procurement decision.

## 4. CI and validation

The MAINBOARD workflow has been updated to R0.3:
- compile the R0.3 generator/router/validator scripts;
- validate the R0.3 pad-level netlist;
- generate a fresh native KiCad board;
- add only defined local F.Cu copper links;
- route remaining nets with F.Cu-only Freerouting and no vias;
- run single-sided validation;
- run KiCad DRC and strict zero-unconnected gate;
- run card-edge mating validation;
- no loose-wire jumper schedule is accepted or generated.

Run #45 is in progress at capture. Inspect its final result and artifact before making any claim about routing or DRC. If it fails, inspect the exact DRC and routing diagnostics and repair the source; do not commit a failing board as production-ready. Generated PCB commit is expected only if the workflow strict gate passes.

## 5. Preserved constraints

- Four HONGQIWEI 805 16P card slots; retain 3.96 mm contact pitch and 5.04 mm row-spacing model.
- Two independent simulations per card, eight outputs total.
- ±12V rails; AGND separate from PWR_0V.
- THT components and socketed DIP ICs only.
- Single-sided F.Cu copper, no vias, no B.Cu tracks/zones.
- Do not change CAB filter circuits, reference levels, or approved electrical values.
- Keep MAINBOARD as small as practical within the 140 × 170 mm target; any increase requires user notice/approval.
- No intermediate PCB, PDF or BOM is a manufacturing release. Complete package must be internally consistent and pass all mechanical/electrical/DRC/connectivity checks.

## 6. Next actions

1. Inspect workflow run #45 and download its artifact once available.
2. Confirm R0.3 generator and netlist validate, then inspect DRC crossings/shorts and all open nets.
3. If any routing errors remain, fix the generator/routing source and rerun; never add improvised loose-wire jumpers.
4. Verify MC 1,5 2P/3P/4P mating parts, body envelope, pin geometry, extraction force and finger access before locking connector BOM.
5. Define matching MAINBOARD 2 connectors: four-pin power/reference harness and direct selector-common audio input.
6. Only after zero DRC violations and zero unconnected pads, create the next physical-source restore point and continue complete manufacturing documentation.
