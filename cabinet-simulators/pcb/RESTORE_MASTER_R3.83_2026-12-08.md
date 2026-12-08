# RESTORE MASTER R3.83 — 2026-12-08 16:15 CET

## Continuation audit — no production release

**Repository:** https://github.com/miloszcichecki/Cucumber---peeling  
**Branch:** `cab-fender-twin-bassman`  
**Branch HEAD at audit:** `e057df696ebc0981aed728b1e32dcf7875db6347`  
**Previous canonical engineering checkpoint:** `RESTORE_MASTER_R3.82_2026-12-08.md`  
**R3.82 engineering HEAD:** `d1eed691dae9b18d4bea9ecdac24c9c8f2511dda`  
**Branch delta after R3.82:** two documentation-only commits; no PCB engineering changes.  
**Status:** MAINBOARD and CAB-FENDER remain NOT production-ready. No manufacturing files released.

## 1. User's mandatory production deliverables

For each board, release only a single frozen, internally consistent manufacturing package containing:
- Native KiCad schematic and PCB source.
- Manufacturing copper/mask/outline plots and Excellon drills where applicable.
- For home etching: true-scale 1:1 mirrored copper PDF, verified page dimensions and print scaling; no fit-to-page.
- Readable component placement/assembly PDF, including polarity, orientation, pin-1 and connector orientation.
- Electrical schematic PDF.
- Complete orderable BOM: designator, exact value, tolerance, voltage/power rating, package/lead pitch, manufacturer part number, quantity and sourcing.
- Mechanical dimensions, mounting holes, edge contacts and insertion orientation.
- KiCad ERC/DRC reports, unconnected count, single-sided validation and assembly checklist.
- One versioned ZIP/release directory generated from the same frozen PCB revision.

Do not provide interim PCB candidates, temporary PDFs, provisional BOMs or jumper suggestions as production deliverables.

## 2. MAINBOARD R0.2 — verified state at audit

Source: `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.2.kicad_pcb`  
Latest successful workflow: [#14, run 48084620368](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48084620368), source commit `d35aa40f77f3bf87077cb2b04222d90f438ed9bd`.  
Generated board: 38 footprints, 483 F.Cu segments, zero vias, zero non-F.Cu copper.  
KiCad DRC: zero ordinary violations, **three unconnected selector nets**. This is not a clean connectivity result and is not production-ready.

Exact remaining opens in `MAINBOARD_4SLOT_PLACEMENT_DRC_R0.2.txt`:
1. `S1_TWIN_OUT`: J_SLOT1 pad 5 to J_SEL pad 1.
2. `S2_BASSMAN_OUT`: J_SLOT2 pad 7 to J_SEL pad 4.
3. `S2_TWIN_OUT`: J_SLOT2 pad 5 to J_SEL pad 3.

`MAINBOARD_WIRE_JUMPER_SCHEDULE_R0.2.csv` proposes loose 30-AWG insulated wires soldered directly between existing pads. These are not integrated PCB links, are not approved production construction, and must not be used to claim completion. Resolve in the native board: first test legal F.Cu routes with measured clearance; if impossible, redesign selector placement or use explicit THT wire-link footprints/pads and include their exact BOM/assembly documentation. Do not silently add an unapproved construction method.

Further MAINBOARD blockers:
- Current outline candidate 140 x 170 mm; chassis holes remain open.
- 805 16P daughtercard connector footprint is still labelled placeholder; confirm exact mating part drawing, pitch, board thickness, insertion depth, contact numbering and retainer geometry.
- J_PWR/J_PWR_OUT terminal blocks and panel harness footprints/order codes are placeholders or not mechanically verified.
- Verify balanced/unbalanced line harness and selector contact tables against actual purchased hardware.
- Verify ±12 V, PWR_0V and AGND pin map, current rating and wire gauge.
- Verify JP_PAD orientation and same-row setting.
- Complete native schematic/netlist agreement and electrical headroom/noise/level verification for +4 dBu and −10 dBV paths.
- Do not create fabrication exports until all above are closed.

Architecture to preserve: independent instrument and balanced/unbalanced line conditioning; mechanical source selector after those paths; U7 channel B buffers selected source to CAB_INPUT; CAB_INPUT fans out to all eight module inputs; 1P8T selector selects processed CAB output only; selected CAB goes to MIC card, whose output returns to system output. Keep AGND separate from PWR_0V as specified.

## 3. CAB-FENDER R0.7 — verified state at audit

Latest workflow [#356, run 48086119838](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48086119838), source commit `d1eed691dae9b18d4bea9ecdac24c9c8f2511dda`, failed.
- 112 footprints, 467 F.Cu tracks, zero vias.
- 9 DRC violations and 97 unconnected items.
- Eight edge-clearance reports concern J1 fingers and require a narrowly scoped, mechanically justified exception; do not globally relax edge clearance.
- One dangling AGND track (about 0.0842 mm) should be removed, not hidden.
- Domain routing diagnostics: SHARED 3 residual connections / 67 router violations; TWIN 44 residual / 158 violations; BASSMAN 50 residual / 188 violations.
- Existing outline 58 x 175 mm is heavily congested. Evaluate measured width/length/placement alternatives against the 2U rack, card bank and retainer constraints before changing dimensions. Do not reduce clearance, track width, or introduce vias/two-sided copper to force completion.

Do not work on CAB-FENDER routing until MAINBOARD reaches the full production gate, except for read-only inspection needed to preserve the evidence.

## 4. Branch and project-location integrity

The repository's root `PROJECT_WORKSPACE_RULE.md` now records the mandatory location and continuation procedure. Current branch HEAD is two commits beyond R3.82:
- R3.82 checkpoint commit `37344f921ddcf151bf717f51b9539bb7f40b7eb3`.
- Workspace rule commit `e057df696ebc0981aed728b1e32dcf7875db6347`.
The two-commit delta is documentation-only; no PCB design progress is implied.

## 5. Next engineering actions

1. Inspect MAINBOARD R0.2 board, its generated DRC, pad-netlist and Freerouting output in the actual Actions artifact.
2. Resolve the three output-selector nets inside the board design, not via a loose-wire CSV proposal.
3. Replace/verify placeholder connector and harness footprints using exact orderable parts and documented dimensions/contact numbering.
4. Close chassis geometry, line-input electrical verification, power/ground mapping, and schematic/PCB consistency.
5. Run KiCad ERC/DRC, connectivity, F.Cu-only/no-via validation, mechanical checks and BOM/orderability audit. Require zero unconnected nets and no unapproved exceptions.
6. Generate all PDFs and manufacturing files from one frozen revision; verify the 1:1 mirrored transfer PDF scale.
7. Only after MAINBOARD release, return to CAB-FENDER and resolve the documented routing congestion.

## 6. Progress reporting and checkpoint cadence

For every meaningful engineering iteration, record the exact commit, Actions run and artifact IDs, DRC/unconnected counts, decisions, blockers and next action in a new canonical restore checkpoint. Do not claim background work continues after the chat ends. Provide the user a concrete status update when an iteration is complete; target a new checkpoint at least every 15 minutes of active work.

**R3.83 is an audit checkpoint, not a production release.**
