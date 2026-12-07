# RESTORE CHECKPOINT R3.60 — 2026-12-07 21:55 UTC

## Repository / branch
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- Latest active source commit at checkpoint creation: `06e2f8cae5a21f44499cd59ba62a4b66b4784731`
- Previous CAB-FENDER edge-finger correction commit: `6628626c6075136ae204ecddd2787c9ba6bc2895`
- Earlier CAB-FENDER placement orientation fix: `6edd7484c5e434bf1ba096fc05090d77f8f66acc`
- Preserve the Git history; do not reset or overwrite these commits.

## Important user-confirmed mechanical decisions (supersede R3.59)
- MAINBOARD purchased HONGQIWEI 805 connector: 3.96 mm contact pitch along each row; nominal inter-row spacing 5.08 mm. PCB footprint datum accepted at **5.04 mm**. Do not substitute EDAC 305 assumptions or 3.56 mm spacing.
- CAB-FENDER board envelope is **58 × 175 mm**, with Twin and Bassman circuits in two side-by-side columns on the same card. The old 120 × 58 mm constraint in R3.59 is obsolete and explicitly superseded.
- CAB-FENDER central seam reserved for shared U3 and bypass capacitors; shared supply parts occupy the lower common strip.
- Single-sided F.Cu only; no B.Cu tracks/zones and no vias. Crossovers must be explicit insulated THT wire links.
- User wants MAINBOARD closed as far as possible and CAB-FENDER card advanced without reopening settled layout decisions.

## MAINBOARD state
- Native placement envelope: 100 × 140 mm.
- HONGQIWEI 805 placeholder footprint now has row centers ±2.52 mm = 5.04 mm row spacing; contact pitch remains 3.96 mm.
- Generator report text already reflects 5.04 mm row spacing.
- Current routing generator: `route_mainboard_known_nets.py`.
- Verified local routing includes U6 feedback, local power entry/bypass, panel grounds, selector commons/test points, input path with one documented insulated jumper, and test points.
- Latest change moves the PWR_0V TP2 trunk to y=27 mm to clear J_INPUT.1; commit `06e2f8c`.
- Remaining work: validate new geometry in KiCad DRC; close slot +12V/−12V/PWR_0V/AGND distribution and all 16 selector throw paths where single-sided routing is possible; document required insulated jumpers. Connector-facing routing remains provisional until exact pin orientation/mechanics are confirmed.
- Prior DRC report in repository is stale (created before the latest power-entry reroutes); do not treat it as current evidence.
- Prior DRC showed geometric shorts/crossings and 36 unconnected pads; regenerate after latest script.

## CAB-FENDER state
- Active generator: `generate_cab_fender_partitioned_candidate.py`.
- Target: 58 × 175 mm, two independent columns (Twin left, Bassman right), central seam reserved for shared U3/bypass.
- Packing now allows 90-degree rotation of passive parts, including axial resistors, to avoid the previous overflow at R25.
- J1 is a provisional edge-finger placeholder. It must remain anchored at y=175 mm so the finger copper terminates at the card edge. Expected J1 edge-clearance DRC hits are intentional placeholder behavior until the actual mating connector/chamfer geometry is verified; do not move the contacts inward just to silence DRC.
- Three local adjacent DIP14 same-net links are routed by `route_cab_fender_local_links.py`; all other signal/power/AGND nets remain unrouted.
- Do not claim fabrication readiness. Inspect generated placement, overlaps, board edge, and full DRC after the workflow finishes.

## Active CI runs
- Run #221: `47927203959`, commit `be08e68`; still in progress at KiCad package installation when last checked.
- Run #222: `47927724496`, commit `6628626`; cancelled by concurrency.
- Run #223: `47927848461`, commit `06e2f8c`; pending behind the active build.
- The build workflow runs KiCad CLI/pcbnew, validates both netlists and module partition, generates both boards, runs the known local routing scripts, checks F.Cu-only constraints, runs diagnostic DRC, uploads artifacts and commits generated boards.
- Poll runs #221/#223, capture exact generator errors and DRC reports. Do not assume a green workflow means routed/fabrication-ready: DRC step is diagnostic with continue-on-error.

## Next actions
1. Get run #221 past KiCad install; inspect CAB-FENDER generation after passive rotation and corrected edge-finger placement.
2. Run the new MAINBOARD router with PWR_0V y=27 corridor; inspect DRC for remaining shorts/clearance and the unconnected-pad list.
3. Fix only grounded geometric problems; preserve footprint positions and the user's accepted mechanical dimensions.
4. Save another restore point every 15 minutes during active work, even if there were no source changes. Also checkpoint before risky geometry/routing edits.
