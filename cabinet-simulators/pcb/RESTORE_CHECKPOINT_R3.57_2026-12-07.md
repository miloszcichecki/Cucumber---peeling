# Restore checkpoint R3.57 — 2026-12-07

## Repository state
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- Latest observed branch HEAD before this checkpoint: `049dce2ee90dbbd4e633a4097e813abce8f78b84`
- Latest verified CAB-FENDER KiCad workflow: run `47842375295`, conclusion SUCCESS.
- Workflow URL: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47842375295

## MAINBOARD — placement preserved, partial routing R0.1C
Native board:
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`

Associated files:
- `MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt`
- `MAINBOARD_4SLOT_PLACEMENT_DRC_R0.1.txt`
- `route_mainboard_known_nets.py`

Placement:
- 20 footprints, unchanged from approved placement.
- Board envelope remains provisional 100 x 140 mm; not mechanically frozen.
- Four HONGQIWEI 805 16P connector footprints remain placeholders. Actual tail numbering, row spacing, mounting holes, PCB thickness and card insertion geometry remain OPEN.
- Generic J_PWR/J_INPUT/J_OUTPUT/J_SEL harness footprints remain placeholders.

Partial routing:
- 10 F.Cu track segments, 0 vias, 0 B.Cu copper.
- U6.2–U6.6 BUFFER_OUT unity-follower feedback: 5 segments.
- J_PWR.2–C3.2–C4.1 PWR_0V local bypass return: 2 segments.
- J_INPUT.2–J_OUTPUT.2 AGND reference link routed around the J_OUTPUT signal pad: 3 segments.
- No footprints moved.
- Selector signal poles and all slot contacts remain unrouted. No 805-facing copper is frozen.
- No jumper schedule is required for these local links; crossovers elsewhere must use explicit insulated THT jumpers, not vias or B.Cu.

Latest KiCad DRC:
- 0 geometric DRC violations.
- 51 unconnected pads remain.
- This is a partial routing increment, NOT a fabrication release.

Workflow:
- Run `47842375295` (commit `f832b6cd4ea4c6e985cd1409881a321b45cc8f04`) completed SUCCESS.
- Controlled cabinet manifest validation: PASS.
- MAINBOARD pad-level selector isolation validation: PASS.
- MAINBOARD route script: PASS.
- Single-sided F.Cu-only validator: PASS.
- DRC diagnostic: 0 violations; 51 unconnected pads.
- Note: DRC step is diagnostic and workflow success does not imply the board is fully routed.

## CAB-FENDER daughtercard
- Source-mapped five-zone placement generator and map are committed.
- Latest observed CAB-FENDER placement workflow passed.
- Provisional candidate envelope is 160 x 78 mm; do not mechanically freeze without review.
- Inspect generated zone report and board before treating placement as final.

## SM57
- SM57 TLE2074AIN vs OPA1656 A/B workflow previously passed with max AC delta 0.0137 dB and transient extrema difference about 2.1%.
- Prefer TLE2074AIN PDIP-14 for THT assembly at this stage.
- Noise integration, clipping/headroom and stability/ringing remain open; do not final-freeze the microphone circuit.

## Manufacturing constraints
- Single-sided board only: F.Cu copper, no B.Cu tracks/zones, no vias.
- THT preferred; ICs in standard THT sockets where possible.
- Any future crossover must be an explicit insulated THT wire jumper with net, endpoints and wire length documented.
- User does not need copper silkscreen text for toner-transfer artwork; provide separate assembly/layout documentation.

## Immediate next work
1. Continue MAINBOARD routing only on known nets and preserve current footprint placement.
2. Keep selector pole wiring logically isolated; do not fan BUFFER_OUT to all slot inputs.
3. Defer all 805 connector copper until a physical sample establishes the exact geometry and pin map.
4. Work through power distribution and buffer input/output nets with route-by-route DRC.
5. Produce explicit jumper schedule for any single-sided crossovers.
6. Do not mark MAINBOARD fabrication-ready until all 51 unconnected pads are resolved, DRC passes, connector fit is confirmed, and manufacturing outputs are checked.
