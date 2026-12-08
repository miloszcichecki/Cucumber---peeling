# RESTORE ADDENDUM — PLUGGABLE PANEL AND INTER-BOARD CONNECTORS
Date: 2026-12-08
Applies to source checkpoint: `c6e40ac75e4229bfee92c92d1ba3d819c68e0739`
Branch: `cab-fender-twin-bassman`

This addendum supersedes the earlier panel-harness connector paragraph in RESTORE_POINT_MAINBOARD_C6E40AC_2026-12-08.md.

## User-approved architecture
All external panel-switch wiring must disconnect directly at the PCB. Removing a board must leave no loose/hanging cable attached to that board.

- LINE/INSTRUMENT panel switch: removable cable plug mates directly with a THT PCB header.
- 1P8T cabinet selector: separate removable cable plug mates directly with a THT PCB header.
- MAINBOARD 1 ↔ MAINBOARD 2: removable cable harnesses with plugs mating directly to headers on both PCBs.
- CAB/MIC cards/backplane continue to use their separately specified card-edge/backplane connector system; do not conflate these interfaces.

## Mechanical connector preference
- Easy finger insertion and removal; no tool, prying, or access to a tiny latch required.
- The connector must remain secure during rack vibration and normal handling; do not choose a loose friction fit with accidental-disconnect risk.
- Prefer a plug body that can be grasped by fingers, with a clear extraction direction and enough clearance around it.
- THT PCB headers only. No SMD.
- Candidate family for evaluation: Phoenix Contact COMBICON MC 1,5, 3.81 mm pitch, with MC 1,5/..-ST removable screw-plug and matching MC 1,5/..-G THT PCB header. Manufacturer data shows no locking mechanism; insertion/withdrawal force is approx. 6 N/4 N per position. This is promising for easy unplugging but the force scales with position count, so do not freeze it for the 9-way selector until physical extraction force and finger access are checked.
- The nine-way selector may need a different connector family, split connector arrangement, or a more ergonomic plug body if the total withdrawal force is excessive. Preserve all nine nets and exact pin order; do not split the selector electrical function or change its 1P8T truth table.
- Do not use JST XA by default; user rejected a tight, hard-to-release latch in the dense rack.
- Do not silently use generic 2.54 mm pin headers as a finished connector solution.

## Current MAINBOARD placeholder references and net mapping to preserve
- J_INST_IN: 2 positions — INST_IN, AGND.
- J_LINE_IN: 2 positions — LINE_HOT, LINE_COLD.
- J_MODE: 3 positions — INST_OUT, MODE_SELECTED, LINE_OUT.
- J_SEL: 9 positions — S1_TWIN_OUT, S1_BASSMAN_OUT, S2_TWIN_OUT, S2_BASSMAN_OUT, S3_TWIN_OUT, S3_BASSMAN_OUT, S4_TWIN_OUT, S4_BASSMAN_OUT, CAB_SELECTED.
These are the current board pad nets, not a declaration that all four connector locations are final. Confirm the full circuit/switch wiring and physical placement before replacing footprints. In particular, do not remove or duplicate nets, alter pad numbering, or alter the selector's established mapping.

## Engineering sequence
1. Inspect physical access and free board area around J_INST_IN, J_LINE_IN, J_MODE and J_SEL.
2. Select exact manufacturer parts and matching THT footprints from datasheets; verify pin pitch, pin dimensions, hole diameter, body envelope, mating direction, cable-entry direction, and availability/cost in Poland.
3. For each connector, evaluate extraction force as a complete plug (not per contact only), finger access, cable gauge, and strain relief. The 9-way J_SEL needs special attention.
4. Implement exact footprints and keepouts only after mechanical fit is demonstrated. Preserve net assignments and placement constraints; re-route F.Cu and re-run DRC/ERC.
5. MAINBOARD-to-MAINBOARD harness connector pinout must be defined from the actual board-to-board signal/power architecture before adding any connector. Do not invent a pin count or duplicate CAB slot outputs.
6. Keep KiCad source, footprint source/library provenance, connector BOM/order codes, pinout/harness drawing, DRC/ERC reports, and plots together in the next canonical checkpoint.

## Source reference used for initial candidate
Phoenix Contact MC 1,5/3-ST-3,81, order 1803581, official data:
https://www.phoenixcontact.com/en-gb/products/pcb-plug-mc-15-3-st-381-1803581
Phoenix Contact MC 1,5/3-G-3,81, order 1803280, official data:
https://www.phoenixcontact.com/en-us/products/pcb-header-mc-15-3-g-381-1803280

This is a candidate, not an approved locked BOM choice. Do not label the PCB production-ready until the exact connectors and mechanical fit have been verified.
