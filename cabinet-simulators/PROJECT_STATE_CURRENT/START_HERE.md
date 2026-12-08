# PROJECT STATE CURRENT — START HERE

**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `cab-fender-twin-bassman`  
**Snapshot source revision:** `09fb55396924a35f864ca7a27d3e9d2bd31ec8e0` (snapshot commit `a924886d62ba02f1570cd8f407edc7e8bea47ee6`)  
**Snapshot folder:** `cabinet-simulators/PROJECT_STATE_CURRENT/`  
**Canonical restore history:** `cabinet-simulators/RESTORE_POINT/RESTORE_POINT.md`

## What this folder contains

This is a frozen, self-contained copy of the Cabinet Simulator project at the source revision above. The `FILES/` directory contains every file that was under `cabinet-simulators/` at capture time (360 files), preserving the original relative paths. The `WORKFLOWS/` directory contains all 9 `cab-fender-*.yml` workflows. These are duplicate Git-tree references to the exact original Git blobs, not hand-copied or reconstructed files. The snapshot manifest lists every captured source path and Git blob SHA.

The original pause handoff is in section 13 of the canonical restore point. The live continuation and newer CI results are in section 14; section 14 supersedes the older workflow statuses below.

## Verified engineering state at pause

### MAINBOARD

- 140 × 170 mm provisional outline; 21 footprints; four 2×8 HONGQIWEI 805 sockets at the frozen centers documented in the restore point.
- Run #310 imported 1,051 F.Cu tracks, zero vias, zero non-F.Cu tracks; four shared supply/reference buses are closed.
- Run #310 native DRC had five open signal connections and four zero-length/dangling SES artifacts. The five opens are precisely listed in the canonical restore point section 13.1.
- The wire-jumper schedule is corrected to those five open nets only. It is an insulated-wire proposal, not yet installed copper.
- Run #311 adds automatic removal of SES artifacts shorter than 0.01 mm; its DRC result is still pending.

### CAB-FENDER

- 58 × 175 mm provisional outline; 112/112 footprints placed; baseline 75 F.Cu tracks, zero vias.
- Run #310 Freerouting timed out at 300 s during fanout; no SES was imported. DRC: 8 intentional J1 edge-finger edge-clearance errors and 174 unconnected items.
- The timeout is now 1,500 s in the tested script. Run #311 is the validation run; if it fails, split the routing by independent signal domains.

### Live workflow queue at snapshot

- #311 — run ID `47960611650`, source SHA `0406e4330a9505744c977875bce424e580d6d7fb`, job `147121730068`: in progress at last inspection.
- #312 — run ID `47961800487`, source SHA `09fb55396924a35f864ca7a27d3e9d2bd31ec8e0`: cancelled.
- #313 — run ID `47962292204`, source SHA `a924886d62ba02f1570cd8f407edc7e8bea47ee6`: pending behind #311 at last inspection.
- Do not launch another duplicate workflow before checking these runs and the current branch head.

## Non-negotiable design decisions

- No vias and no B.Cu copper. F.Cu-only routing.
- Keep Twin and Bassman signal paths separate; only the declared supply/reference nets are shared.
- Preserve CAB-FENDER J1 edge fingers and MAINBOARD socket mating geometry.
- MAINBOARD centers: (24.0,137.0), (50.6,137.0), (77.2,137.0), (103.8,137.0) mm; 26.6 mm pitch; card thickness 1.6 mm; 25.0 mm clear face gap.
- J1.1–J1.8 mate in order to active spring row 1–8. Reverse spring row 9–16 is intentionally unused.
- Not fabrication-ready until route closure, fresh DRC, connector sample/coupon check, mounting and harness review.

## Preserved diagnostic archive

Run #310's complete ZIP (KiCad boards, DRC, DSN/SES and router logs) is also saved in the persistent Library folder [`Cabinet Simulator Project Snapshots`](https://chatgpt.com/library/d/6b175c5312648191a219e62124befdc0), file `run310-kicad.zip` (Library file ID `file_000000004778821080374d0ccf4cbcfc`; record ID `libfile_40df1258a12c8191bde434a3802376b5`). Original Actions artifact ID: `16123236508`.

## Start work tomorrow

1. Check #311 and #313, then read the current branch HEAD and artifacts. #312 was cancelled.
2. Verify MAINBOARD cleanup and its five DRC-open nets.
3. Evaluate CAB-FENDER's 1,500 s route; if it does not import, partition routing rather than just extending timeout.
4. Continue routing, DRC and validation. Update the canonical restore point and this snapshot entry point after each meaningful milestone.

**Do not restart from old R3.x checkpoints. This folder and the canonical restore point are the handoff.**


## Current continuation — 2026-12-08

For work resumed after this frozen snapshot, use section 14 of the live canonical restore point. The status below supersedes the older queue and engineering summaries in this historical snapshot.

- Runs #311 and #313 completed successfully; their artifacts were inspected.
- Run #314 (ID 48012954812, source 04c5ea54628a19b547ae2e2ddf9cdab4c94367cd) completed successfully; artifact ID 16146617446. The CAB-FENDER TWIN routing pass produced an SES but the script failed during rollback because its backup filename had the wrong extension. No CAB-FENDER autoroute was imported; DRC remained at 8 J1 edge findings and 174 unconnected pads.
- MAINBOARD in #314 had 0 DRC violations, 0 dangling tracks and 5 unconnected pad pairs. Its open pairs differed from #313, so the static jumper CSV can become stale between routing runs.
- Run #315 (ID 48013668939, source f7aa793bb8180c580cef65446137920cb1ea1b11) is in progress. It does not contain the later backup-extension fix or DRC-derived jumper generator.
- The live CAB-FENDER router now has a backup-extension/diagnostic fix committed after #315's source SHA. The next integrated run must reveal the actual SES import result and then continue to Bassman and Shared.
- A new generator, cabinet-simulators/pcb/generate_mainboard_wire_jumper_schedule.py, now derives WJ rows from the final MAINBOARD DRC and verifies each pad coordinate/net against the KiCad board. The workflow invokes it after DRC; this automation is not yet validated by a completed run.
- A proposed MAINBOARD BUFFER_OUT route edit was reverted after #314 showed no dangling-track warning. Do not treat that old warning as a current open issue unless a fresh DRC reproduces it.

**Immediate order:** inspect #315; then run the integrated branch with the SES rollback fix and DRC-derived jumper generation. Keep both boards NOT FOR FABRICATION until routes, DRC, connector sample/coupon and mechanical checks pass. Preserve F.Cu-only construction, zero vias, frozen connector geometry and Twin/Bassman separation.