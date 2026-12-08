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

For work resumed after this frozen snapshot, use section 14 of the live canonical restore point. The status below supersedes older workflow queue and engineering summaries.

- #316 (ID 48015629997) completed successfully. CAB-FENDER generated TWIN, BASSMAN and SHARED SES files, but none imported: the first stage failed with a SWIG iterable error, and later stages inherited an invalid SWIG proxy. Final CAB-FENDER remained unchanged at 75 F.Cu tracks, 8 J1 edge findings, 174 unconnected pads, 0 footprint errors.
- MAINBOARD #316: 299 F.Cu tracks, 0 vias, 0 non-F.Cu tracks; DRC 0 violations, 6 unconnected pad pairs, 0 footprint errors. DRC-derived jumper generator parsed and verified all 6 pairs, with 0 unresolved. Proposed links are recorded in section 14.10; they are not installed.
- #316 artifact (16147852320) is preserved in Library as run316-kicad(1).zip.
- #317 (ID 48018794976, source acb16318e4f879d716682bc2a4913a35e186df3f) is running a diagnostic build. It records exact traceback and transaction phase and improves rollback reload validation. Inspect that before changing the SES importer again.
- Both boards remain NOT FOR FABRICATION. Preserve F.Cu-only construction, zero vias, frozen connector geometry and Twin/Bassman signal separation.

**Immediate order:** inspect #317 traceback and artifact; identify the precise SES transaction failure phase; then fix importer and rerun. Do not treat router SES files as imported copper until the KiCad board file and DRC prove it.
