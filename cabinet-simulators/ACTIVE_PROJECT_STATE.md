# ACTIVE PROJECT STATE — CAB-FENDER PCB PAIR

**Current restore point:** `ACTIVE_RESTORE_POINT_R3.45_2026-12-07.md`

**Current scope authority:** `ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`

**Repository:** `miloszcichecki/Cucumber---peeling`

**Branch:** `cab-fender-twin-bassman`

**R3.45 baseline commit:** `18e136e8f47e8b5eb4a7942635da8dac1e6c0803`

## Immediate objective

Continue the first Fender Twin + Bassman dual cabinet-simulation daughtercard and matching four-slot cabinet MAINBOARD/backplane as one matched pair.

Native KiCad 9.0.8 placement files now exist for both boards and are committed to this branch:
- `pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb` — 112 footprints, 0 tracks, 0 vias; initial packed placement only.
- `pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb` — 20 footprints, 0 tracks, 0 vias; provisional connector/mechanical placement.
- `pcb/MAINBOARD_PAD_NETLIST_R0.1.csv` — pad-level map with slot-specific input/output nets and service test points.
- `pcb/validate_mainboard_pad_netlist.py` — CI validator, PASS.
- `pcb/generate_cab_fender_placement.py`, `pcb/generate_mainboard_placement.py` — repeatable native placement generators.
- `.github/workflows/cab-fender-kicad.yml` — KiCad CLI/pcbnew CI, DRC diagnostics and generated-source commit.

Both boards remain unrouted and are **not fabrication-ready**. See R3.45 for exact DRC findings and mechanical placeholders. The next PCB action is functional-zone re-layout of the daughtercard, then routing; do not blindly route the current area-packed placement.

## Parallel microphone workstream

SM57 on-axis fit audit is updated:
- `microphone/SM57_TRANSFER_FIT_AUDIT_AND_ANALOG_DERIVATION_R0.1.md`
- `microphone/SM57_ON_AXIS_FIT_ERROR_TABLE_R0.1.csv`

Correct in-band RMS is 0.46 dB over 40 Hz–15 kHz; 0.73 dB includes the extra 18 kHz out-of-band point. Mathematical fit PASS only; physical active filter, op-amp macromodel, XSPICE execution, tolerance and listening validation remain OPEN.

User-confirmed staged microphone plan remains in `microphone/MICROPHONE_CARD_SM57_MD421_CONCEPT_R0.1.md` (content R0.5): Stage 1 one active MIC 1 path and one manipulator; Stage 2 two independent MIC 1/MIC 2 paths on the SAME microphone-simulation card, each fed by its own position/axis path on separate control card(s); Stage 3 separate blend/master/monitor module with independent MIC 1, MIC 2, SUM and MONITOR level controls. Continue SM57 work in parallel without changing cabinet PCB electrical source files.

## Mandatory resume procedure

1. Read this file.
2. Read `ACTIVE_RESTORE_POINT_R3.45_2026-12-07.md`.
3. Read scope authority R3.36.
4. Read only the source files referenced by R3.45.
5. Continue from R3.45 numbered Next actions.
6. Do not treat older restore points or placement artifacts as fabrication-ready specifications.
