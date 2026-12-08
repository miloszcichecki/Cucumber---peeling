# RESTORE MASTER — R3.73 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Parent branch head before this archive entry: `391aeba4885c094d6795fbfa100a73b6fcad95f5`
Parent placement-generation commit: `c5f0434e33f866f39a6c7924779dfad680c7ea70`

This file supersedes the stale PCB status and next-step claims in `RESTORE_CHECKPOINT_R3.72_2026-12-08.md`. Keep this file as the single first-stop restore record and append future checkpoint updates here or link them from this file.

## User's current release priority
1. Finish CAB-FENDER speaker-response card (Twin Reverb 2x12 + Bassman-style 4x10, electrically separate except shared power/reference) and provide native KiCad PCB plus fabrication outputs.
2. Finish MAINBOARD, retaining the user-approved signal architecture: one input buffer fans out to all eight daughtercard module inputs; one output-only 1P8T selector chooses one of the eight module outputs. Do not revert to input/output 2P8T switching.
3. Keep SM57 and all other card work on hold until these two boards are genuinely released.
4. Save restore points and centralize the current status here so work can resume without searching repository history.

## Confirmed MAINBOARD geometry (newer than R3.72)
The current `MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt` states four socket centres:
- J_SLOT1: (24.00, 137.00) mm
- J_SLOT2: (50.60, 137.00) mm
- J_SLOT3: (77.20, 137.00) mm
- J_SLOT4: (103.80, 137.00) mm
All four are collinear on Y=137 mm, same orientation 90 degrees, 26.60 mm centreline pitch. This supersedes R3.72's older statement that the four sockets were arranged vertically at X=50 mm and were not collinear. Do not use the stale R3.72 geometry.
The current report describes a 140 x 170 mm provisional board envelope, four HONGQIWEI 805 16P placeholder footprints, and 25.0 mm nominal free laminate-face clearance for 1.6 mm daughtercards. Actual connector mating geometry, board thickness/insertion depth, chassis mounting and retainer clearance still require verification against the purchased parts and mechanical assembly.

## MAINBOARD electrical / DRC status at parent head
Source files:
- `MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`
- `MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt`
- `MAINBOARD_4SLOT_PLACEMENT_DRC_R0.1.txt`
- `MAINBOARD_WIRE_JUMPER_SCHEDULE_R0.1.csv`
- `MAINBOARD_WIRE_JUMPER_SCHEDULE_REPORT_R0.1.txt`

Latest committed DRC report (created 2026-12-08 09:16:08 UTC) says:
- 0 DRC violations
- 0 unconnected pads
- 0 footprint errors

Latest placement report says Freerouting imported 271 F.Cu tracks, zero vias, zero non-F.Cu tracks, footprints unchanged. Jumper schedule parses 0 unconnected pairs and contains no wire jumpers. This supersedes the earlier WJ1 proposal from an older report state; do not install or rely on WJ1.
The electrical DRC result does NOT make the board a fabrication release: J_SLOT footprints are explicitly provisional placeholders; J_PWR/J_INPUT/J_OUTPUT/J_SEL are generic harness/terminal placeholders, not selected order codes. Actual 805 mating and chassis mechanics remain open. Check selector mapping and netlist against the current physical connector orientation before release. Confirm there are no copper zones or hidden B.Cu objects and generate/inspect fabrication plots only after mechanical sign-off.

## CAB-FENDER electrical / DRC status at parent head
Source files:
- `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`
- `CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt`
- `CAB_FENDER_CARD_R07_PLACEMENT_DRC_R0.1.txt`
- `route_cab_fender_freerouting.py`
- `import_cab_fender_ses_worker.py`

Latest committed placement report: 58 x 175 mm; 112/112 component references placed; 75 F.Cu tracks; zero vias. Twin and Bassman are intended as independent paths; only +12V, -12V, PWR_0V and AGND are shared.
Latest committed DRC report (created 2026-12-08 09:16:07 UTC) says:
- 8 copper-to-board-edge violations at the eight J1 edge-contact pads (pads intentionally placed at the card insertion edge, but the footprint/finger geometry and edge clearance have not yet been validated against the actual connector).
- 174 unconnected pads reported by KiCad DRC.
This board is NOT routed or fabrication-ready. Do not waive the 174 unconnected pads. Do not simply suppress the eight edge warnings: verify the exact edge-finger length, width, mask opening, board edge datum, copper setback and mechanical spring engagement for the actual purchased 805 connector. The previous partitioned Freerouting import did not produce a verified final route; the script uses three domains (TWIN/BASSMAN/SHARED) and isolated SES import, but current reports show no successful completion evidence.
The DRC unconnected count is a count of reported unconnected items/pads, not a confirmed count of independent electrical nets.

## Reproducible workflow
Workflow: `.github/workflows/cab-fender-kicad.yml`
It runs official KiCad 9.0.9 in GitHub Actions, validates netlists and board partitioning, generates both boards, routes, runs DRC and produces placement artifacts. A successful run currently commits generated placement sources but not a manufacturing release. Preserve the F.Cu-only/no-via constraint and THT build requirement.
Relevant generator/routing scripts:
- `generate_cab_fender_partitioned_candidate.py`
- `route_cab_fender_local_links.py`
- `route_cab_fender_freerouting.py`
- `import_cab_fender_ses_worker.py`
- `generate_mainboard_placement.py`
- `route_mainboard_known_nets.py`
- `route_mainboard_slot_distribution.py`
- `route_mainboard_freerouting.py`
- `validate_single_sided_boards.py`

## Release gates — both boards
Do not call either PCB ready for etching until all are true:
1. Current native KiCad PCB is reproducibly generated and saved in the branch.
2. Electrical netlist validation passes; all required nets are connected (or any intentionally unconnected pad is explicitly documented and justified).
3. KiCad DRC has zero unexplained errors; edge fingers are handled by a validated manufacturing rule/geometry, not by suppressing genuine errors.
4. F.Cu only, no vias, no B.Cu copper; one-sided thermotransfer manufacturability reviewed.
5. Footprints, pad pitch, drills, edge connector numbering/orientation, and card insertion datum match the physical components.
6. Gerber F.Cu, solder mask if needed, Edge.Cuts and Excellon drill files are generated and inspected at 1:1 scale.
7. BOM and assembly/wire-link instructions are complete.
8. Final release archive and checkpoint are committed.

## Current honest status
- MAINBOARD: electrical DRC passes in the committed report; mechanically provisional and not yet a fabrication release.
- CAB-FENDER: not routed; 174 unconnected DRC items and eight edge-finger clearance errors remain; not a fabrication release.
- No Gerber/Excellon release is approved by this checkpoint.
- Do not claim completion based on placement-only artifacts or on the MAINBOARD DRC alone.
