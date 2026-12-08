# RESTORE CHECKPOINT R3.61 — 2026-12-07 22:10 UTC

## Repository / branch
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- Latest generated board commit: `99145d55c8142542c51f3dcbe6965d9fbad89058`
- Previous stable source/route commit before generated files: `515723736877e07e86fff472f0bd279adc022207`
- Preserve all commits; do not reset or overwrite the branch.

## User-confirmed mechanical decisions
- MAINBOARD purchased HONGQIWEI 805: 3.96 mm contact pitch along each row; nominal inter-row spacing 5.08 mm. PCB footprint datum accepted at **5.04 mm**. Do not use EDAC 305/3.56 mm assumptions.
- CAB-FENDER is **58 × 175 mm**, Twin left and Bassman right on one card. The old 58 × 120 mm constraint in R3.59 is obsolete.
- CAB-FENDER central nominal seam is 8 mm; shared U3 DIP14 is 9.78 mm wide. Generator reserves a 0.45 mm local clearance moat into both columns; C31/C32 sit on their respective sides.
- Single-sided F.Cu only. No B.Cu tracks/zones and no vias. Crossovers must be explicit insulated THT wire links.
- Do not reopen settled placement decisions or change connector pin mapping without a real reason.

## MAINBOARD current verified state
- Native board: `MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`; outline 100 × 140 mm, 21 footprints, 69 F.Cu tracks, 0 vias.
- HONGQIWEI 805 footprint rows at ±2.52 mm = 5.04 mm; pitch along row 3.96 mm; drills 1.5 mm, pads 2.2 mm.
- Current DRC (2026-12-07 22:08:29 UTC): **0 geometric DRC violations**, **36 unconnected-pad items**.
- The 36 open items are connector-facing: four slot supply/return nets (+12V, −12V, PWR_0V, AGND), sixteen isolated slot-to-selector signal paths, and the already documented R1.1–JP1.1 input jumper.
- Verified existing routing includes U6 feedback, local power-entry/bypass, panel grounds, selector commons/testpoints, input path, and the three power/testpoint corridors. Latest TP2/TP3 geometry gives zero shorts/crossings.
- A trial adding four long vertical slot buses was tested at commit `68ed46d`; it created 27 DRC violations by crossing NC pads/other nets. It was explicitly reverted at `5157237`. **Do not restore that unsafe bus implementation.**
- Keep the current zero-geometric-violation state as baseline. Next work is connector/selector routing with a carefully planned single-sided escape and documented insulated links. Do not claim MAINBOARD complete while 36 items remain open.

## CAB-FENDER current verified state
- Native board: `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`; outline **58 × 175 mm**.
- 112/112 references placed, Twin/Bassman partition validated, no footprint errors, three direct local same-net F.Cu links, 0 vias.
- Current DRC (2026-12-07 22:08:29 UTC): **8 violations**, all eight are intentional J1 edge-finger copper-to-board-edge clearances at 0.000 mm. J1 is still an unverified 2×8 edge-contact placeholder; do not silence these by moving pads inward. Exact mating connector/chamfer geometry remains OPEN.
- **223 unconnected-pad items** remain. Signal, power and AGND routing is not complete; not a fabrication release.
- Generator now reports true footprint center coordinates (not lower-left placement coordinates) and accurately states the U3 seam envelope.
- Local route script connects only U1.1–U1.2, U3.8–U3.9, U4.1–U4.2. All other nets remain open.

## CI / toolchain
- Workflow: `.github/workflows/cab-fender-kicad.yml`.
- Stable execution: host GitHub runner checks out normally; KiCad 9.0.9 runs in official Docker image with workspace mounted as runner UID. Avoid job-level container because checkout post-step hit EACCES; avoid apt-get index refresh because it stalled.
- Latest workflow run #239 completed successfully; native KiCad files and DRC reports were committed.
- Latest generated commit: `99145d5`.
- DRC is diagnostic and workflow permits unconnected pads; a green workflow is not a fabrication release.

## Next actions
1. Preserve MAINBOARD's 0 geometric DRC violations while designing connector pad escape and selector routing; do not repeat the failed vertical-bus experiment.
2. Keep the 5.04 mm row datum and 3.96 mm pitch unchanged.
3. Continue CAB-FENDER signal/power/AGND routing only after confirming the routing strategy; preserve the two-column placement and U3 keepout.
4. Save another restore point every 15 minutes during active work, even if no source changed; checkpoint before risky geometry/routing edits.
