# CAB-FENDER ROUTING READINESS AUDIT R0.1 — 2026-12-07

## Decision
Do **not** add long signal/power copper to the current CAB-FENDER placement. The 58 × 120 mm outline is correct, but the component placement is not yet a usable functional layout. Re-pack and validate the component groups before routing.

## Mechanical constraints retained
- CAD outline: 58 mm wide × 120 mm long.
- 5 mm copper/component-free top retention band.
- 160 × 78 mm remains rejected.
- THT parts and five TLE2074AIN PDIP-14 packages remain the electrical/package baseline.
- J1 is still a generic 2×8 placeholder, not a validated HONGQIWEI 805 edge connector. No edge fingers or connector copper may be released from it.

## Evidence from the current generated placement
The generator assigns each component a functional-zone label, but the active MaxRects packing uses one global free-rectangle pool. The placement report therefore does not keep each functional zone physically together.

Measured component bounding-box extents from `CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt`:

| Functional group | Components | Y extent (mm) |
|---|---:|---:|
| TWIN_LF | 19 | 7.22–109.08 |
| TWIN_MFB_T1_T4 | 27 | 7.22–74.59 |
| TWIN_SUMMER_AND_BASSMAN_LF | 23 | 7.22–87.35 |
| BASSMAN_LF_OUTPUT_AND_B1_B2 | 18 | 7.22–95.57 |
| BASSMAN_B3_B4_AND_OUTPUT | 24 | 7.22–107.62 |

All five groups begin at the same top coordinate and four of five span most of the board length. This is global area packing, not sequential signal-flow placement. Long nets consequently cross functional blocks and the current ratsnest is not a sound basis for hand-routing.

## Current copper / DRC boundary
- Three previously inserted direct local F.Cu links remain: U1.1–U1.2 (TW_BUF), U3.8–U3.9 (BASS_LF_BUF), U4.1–U4.2 (BASS_OUT).
- Track width 0.50 mm; no vias.
- The latest DRC is useful as a geometric/placement diagnostic, but the 223 unconnected pads mean the card is not routed.
- No fabrication artwork, drill set or manufacturing BOM is authorized.

## Required rework before routing
1. Keep the 58 × 120 mm outline and 5 mm retention band fixed.
2. Replace the global packing stage with an explicit placement strategy that minimizes cross-zone net length while retaining THT footprint clearances. Do not force five equal-width strips: area accounting shows the groups are dense and need a two-dimensional placement plan.
3. Put each TLE2074AIN and its associated 100 nF rail bypass pair close together; put C37/C38 and R68 at the power-entry/star region.
4. Keep Twin and Bassman input/output sections separated; keep MFB feedback parts adjacent to their respective op-amp pins.
5. Keep J1 as a visual placeholder only until the actual 805 contact/tail geometry and PCB thickness are confirmed.
6. Generate a new native KiCad board and assembly placement report, then run DRC and inspect the ratsnest. Only after that begin long F.Cu routes and explicit insulated THT jumpers.

## Next action
Build and compare at least two deterministic 2-D placement candidates inside the unchanged envelope. Score them by same-net Manhattan distance, high-impedance loop compactness, power-bypass distance, copper crossover demand and actual DRC. Keep the best candidate only if the geometry and all component clearances pass. Do not move or renumber the electrical netlist to make the placement look tidy.
