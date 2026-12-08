# CANONICAL RESTORE POINT — MAINBOARD R0.2 DRC FAILURE
Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Physical-source base commit: `c6e40ac75e4229bfee92c92d1ba3d819c68e0739`

## Current canonical state
This is a documentation/diagnostic checkpoint, not a new physical PCB revision. The authoritative KiCad source still comes from the physical-source base commit above. The latest generated candidate exists as a GitHub Actions artifact and has NOT been committed as a passing board.

## Latest build
- Workflow: MAINBOARD KiCad dual-input R0.2 build
- Run ID: `48112579515`, run number 37
- Conclusion: FAILED
- Artifact ID: `16192051442`
- Artifact download: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48112579515/artifacts/16192051442
- Artifact name: `mainboard-dual-input-r02.zip`
- Freerouting imported 1168 F.Cu tracks; 0 vias; 0 non-F.Cu tracks.
- KiCad DRC: 8 geometry/electrical violations, 11 unconnected items, 0 footprint errors.
- Workflow generated a jumper proposal schedule (10 proposals, one unresolved). These are not approved or installed; they do not satisfy the single-sided routing requirement.

## Preserved diagnostic
`cabinet-simulators/pcb/MAINBOARD_R0.2_DRC_DIAGNOSTIC_2026-12-08.md`
contains the exact crossing/short and unconnected-item report plus jumper proposal list.

## Connector architecture — superseding decision
The user has clarified that every removable external connection must mate directly at a PCB-mounted connector. No loose cable may remain attached when a board is removed.

Required:
- J_INST_IN, J_LINE_IN, J_MODE and J_SEL are plug-and-socket connections at the PCB.
- MAINBOARD 1 ↔ MAINBOARD 2 harnesses must also plug directly into PCB headers at both ends.
- J_PWR/J_PWR_OUT are to be reviewed as removable harness connectors where appropriate.
- THT PCB headers only; no SMD.
- Plug body must be graspable by fingers and removable without tools or prying; avoid tight/hidden tiny latches.
- Do not use direct-solder wire pads for the panel harnesses.
- Do not freeze JST XA.
- Candidate for mechanical fit evaluation: Phoenix Contact COMBICON MC 1,5, 3.81 mm pitch (removable screw-plug + THT header). It has no locking mechanism and manufacturer data gives approx. 4 N withdrawal force per position. This is only a candidate: the nine-position selector plug's total force and finger access must be checked before approval. Do not select it blindly for J_SEL.
- Keep signal and power grounds on their existing distinct nets. Do not alter the 1P8T selector mapping or duplicate any CAB slot outputs.

Detailed connector decision/addendum:
`cabinet-simulators/RESTORE_ADDENDUM_PLUGGABLE_CONNECTORS_2026-12-08.md`

## Exact current pad map to preserve
- J_INST_IN: 1=INST_IN, 2=AGND.
- J_LINE_IN: 1=LINE_HOT, 2=LINE_COLD.
- J_MODE: 1=INST_OUT, 2=MODE_SELECTED, 3=LINE_OUT.
- J_SEL: 1=SLOT1_SIM_A_OUT, 2=SLOT1_SIM_B_OUT, 3=SLOT2_SIM_A_OUT, 4=SLOT2_SIM_B_OUT, 5=SLOT3_SIM_A_OUT, 6=SLOT3_SIM_B_OUT, 7=SLOT4_SIM_A_OUT, 8=SLOT4_SIM_B_OUT, 9=CAB_SELECTED.
- J_MIC_IN: 1=CAB_SELECTED, 2=AGND.
- J_PWR_OUT: 1=+12V, 2=PWR_0V, 3=-12V.
Do not change these nets or pin functions without checking the schematic/netlist and explicit approval.

## Resume instructions
1. Start from commit `c6e40ac75e4229bfee92c92d1ba3d819c68e0739`, then read this restore point, the connector addendum, and the DRC diagnostic.
2. Download/unpack artifact 16192051442 to inspect the generated R0.2 board and report. Do not treat it as a production candidate.
3. Fix all eight crossing/short violations and all eleven opens with actual F.Cu copper routing; no improvised insulated jumpers, no vias, no B.Cu.
4. Redesign connector footprints and placements for direct removable plugs, with exact THT manufacturer footprints and documented pinouts. Check 9-way J_SEL extraction force and finger clearance before locking the BOM.
5. The previous generator currently creates J_MODE/J_SEL wire-solder-pad footprints; change the generator so these become actual plug-in PCB headers. J_INST_IN/J_LINE_IN/J_MIC_IN are currently generic 2.54 mm placeholder headers; these also need exact pluggable connectors.
6. Re-run the workflow, KiCad DRC/ERC, pad-netlist checks and single-sided validation. The workflow must pass; no residual opens, no shorts/crossings, no improvised jumper schedule.
7. Only then commit the native KiCad PCB and create the next physical-source restore point, including source commit SHA, exact footprints/order codes, BOM, connector pinout, plots and reports.

## Constraints
- Four CAB cards, two independent speaker simulations per card: eight total.
- One shared four-slot CAB backplane. Do not invent extra duplicated outputs.
- THT components and one-sided home-transfer PCB.
- No dummy/test parts, no unapproved substitutions, no fabrication-release claim before full validation.
- Keep this separate from the Twin Reverb AB763 project.
