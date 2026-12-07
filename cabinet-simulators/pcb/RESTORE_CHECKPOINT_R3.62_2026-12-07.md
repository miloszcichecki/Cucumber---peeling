# RESTORE CHECKPOINT R3.62 — 2026-12-07 22:24 UTC

## Repository / branch
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- Latest generated-file commit after rollback and clean rebuild: `79086d8cafad43b9f1fc6ee155889ce425606e26`
- Routing experiment commit: `cdf24cd338810d817b8f02cbbb52ad2c77a556d7`
- Experiment rollback commit: `887f1db9c31339bb0f8e454ae478db408a5264dd`
- Preserve commit history; do not reset or force-push.

## User-confirmed mechanical decisions
- MAINBOARD HONGQIWEI 805: 3.96 mm contact pitch along each row; nominal inter-row spacing 5.08 mm; accepted PCB footprint datum **5.04 mm**. Do not substitute EDAC 305 / 3.56 mm geometry.
- CAB-FENDER is **58 × 175 mm**, Twin left and Bassman right. Old 58 × 120 mm notes are obsolete.
- CAB-FENDER shared U3 DIP14 is 9.78 mm wide; preserve 0.45 mm local moat into both columns.
- Single-sided F.Cu only. No B.Cu tracks/zones, no vias. Crossovers must be explicit insulated THT wire links.
- Keep Twin and Bassman signals separate. Shared CAB-FENDER nets only +12V, -12V, PWR_0V, AGND.

## MAINBOARD verified baseline (after rollback)
- Native board: `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`
- Report: `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt`
- DRC: `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_DRC_R0.1.txt`
- Outline 100 × 140 mm (still provisional); 21 footprints, **67 F.Cu track segments**, 0 vias.
- 805 footprint row spacing 5.04 mm; pitch 3.96 mm; drills 1.5 mm; pads 2.2 mm.
- Clean DRC after rollback, generated 2026-12-07T22:24:01Z: **0 geometric violations, 36 unconnected-pad items**.
- Existing verified local routing includes U6 feedback, local power-entry/bypass, panel grounds, selector commons/testpoints, input path, TP1–TP4, and documented R1.1–JP1.1 insulated input jumper.
- Keep this zero-geometric-violation state as baseline.

## Failed slot-rail bus experiment — preserve findings, do not restore
- Tried four F.Cu service buses in the inter-pad gaps at x=38.12, 42.08, 46.04, and 61.88 mm for +12V, -12V, PWR_0V, and AGND.
- The 805 pad-to-lane clearance itself was adequate, but the long buses crossed existing AGND, OUTPUT, BUFFER_OUT and PWR_0V routes.
- KiCad DRC for the experiment: **10 track-crossing violations**, 22 unconnected-pad items. This experiment is NOT accepted.
- Reverted in commit `887f1db9c31339bb0f8e454ae478db408a5264dd`; subsequent CI rebuild confirmed clean baseline (0 DRC violations / 36 unconnected).
- Do not repeat direct continuous vertical buses. Next design must route around existing trunks or explicitly split the copper and document insulated wire links at crossings.

## MAINBOARD remaining work
- 4 slot power/return nets still need connection from the slot pads to the external rails.
- 16 separate slot-to-selector signal paths remain open; keep each net isolated according to the existing selector map.
- R1.1–JP1.1 is the one documented intentional insulated wire link.
- Preserve current track placement and DRC0 while designing new escape geometry. Do not change pin mapping or connector geometry casually.

## CAB-FENDER verified state
- Native board: `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`
- Report: `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt`
- DRC: `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_DRC_R0.1.txt`
- Outline **58 × 175 mm**; 112/112 references placed; Twin/Bassman partition retained; three local same-net F.Cu links; 0 vias.
- DRC: **8 violations**, all intentional J1 edge-finger copper-to-board-edge clearances at 0.000 mm (placeholder edge-contact geometry). Do not silence by moving pads inward.
- **223 unconnected-pad items** remain. Signal, power and AGND routing is not complete. Not a fabrication release.
- Preserve central seam and U3 keepout. Do not describe placement as routing complete.

## CI / toolchain
- Workflow: `.github/workflows/cab-fender-kicad.yml`
- Host GitHub runner checks out normally; KiCad 9.0.9 official Docker image runs as runner UID. Avoid apt refresh and job-level container.
- Latest rollback rebuild workflow run: `47933524408`, completed successfully.
- Experiment workflow run: `47933250514`, completed successfully as a build; its DRC report exposed 10 geometric track crossings. Green CI does not mean fabrication-ready.

## Next actions
1. Keep MAINBOARD at the clean DRC0 baseline while designing a single-sided slot rail escape that avoids existing horizontal trunks.
2. Consider explicit insulated THT jumpers only where a genuine crossing is unavoidable; document each anchor pair, wire span and net.
3. Continue the 16 selector paths with the existing pin mapping; plan crossings before adding copper.
4. CAB-FENDER still needs a routing plan for signal, power and AGND nets; preserve the two-column placement and J1 edge geometry.
5. Save another restore point every 15 minutes during active work, even if no source changed; checkpoint before risky geometry/routing edits.
