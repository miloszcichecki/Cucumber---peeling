# ACTIVE PROJECT STATE — CAB-FENDER PCB PAIR

**Current restore point:** `ACTIVE_RESTORE_POINT_R3.44_2026-12-07.md`

**Current scope authority:** `ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`

**Repository:** `miloszcichecki/Cucumber---peeling`

**Branch:** `cab-fender-twin-bassman`

**Restore point commit:** `b117ab76f4c9c720c57c520089eaa90b9a3efb9e`

## Immediate objective

Complete the first Fender Twin + Bassman dual cabinet-simulation daughtercard and matching four-slot cabinet MAINBOARD/backplane as one matched pair. Required: native editable KiCad sources, fully routed copper, real ERC/DRC, mechanical verification and complete fabrication/printing package. PSU PCB remains out of scope; preserve provisional ±12 V interface.

## Parallel microphone workstream

SM57 source characterization and first approximate on-axis transfer fit have started. See:
- `microphone/SM57_ON_AXIS_CHARACTERIZATION_R0.1.md`
- `microphone/SM57_ON_AXIS_DIGITIZED_APPROX_R0.1.csv`
- `microphone/SM57_ON_AXIS_FIT_XSPICE_R0.1.cir`
- `microphone/SM57_TRANSFER_FIT_AUDIT_AND_ANALOG_DERIVATION_R0.1.md`
- `microphone/SM57_ON_AXIS_FIT_ERROR_TABLE_R0.1.csv`

User-confirmed staged microphone plan is in `microphone/MICROPHONE_CARD_SM57_MD421_CONCEPT_R0.1.md` (content R0.5): Stage 1 one active MIC 1 path and one manipulator; Stage 2 two independent MIC 1/MIC 2 paths on the SAME microphone-simulation card, each fed by its own position/axis path on separate control card(s); Stage 3 separate blend/master/monitor module with four independent output-level controls. Continue SM57 work in parallel without changing cabinet PCB electrical source files.

## Cabinet PCB audit status

`pcb/CABINET_PCB_PRE_CAD_SOURCE_AUDIT_R0.1.md` records PASS for the 112-reference physical manifest, 65-net endpoint audit and four-slot MAINBOARD function map. This is not KiCad ERC/DRC, copper connectivity, mechanical verification or fabrication readiness.

## Release status

The cabinet PCB pair is **not fabrication-ready**. Native KiCad schematic and routed PCB files do not yet exist in the repository. Connector mechanical details, selector part/pinout, copper routing, KiCad ERC/DRC, mechanical fit, drill files, mirrored 1:1 artwork and assembly/fabrication package remain open.

## Mandatory resume procedure

1. Read this file.
2. Read the one linked active restore point R3.44.
3. Read scope authority R3.36.
4. Read only the source files referenced by the restore point.
5. Continue from its numbered Next actions.
6. Do not treat older restore points as active specifications.
