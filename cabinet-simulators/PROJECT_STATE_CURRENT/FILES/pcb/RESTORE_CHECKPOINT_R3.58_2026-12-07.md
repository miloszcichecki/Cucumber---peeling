# RESTORE CHECKPOINT R3.58 — 2026-12-07

## Repository and parent state
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- Parent HEAD: `ea7671f55ce315199ce77ad7355b2f805c4f0c7f`
- This checkpoint supersedes the stale R3.57 status for current continuation. R3.57 remains preserved as historical evidence.
- Scope authority remains `cabinet-simulators/ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`.

## Review of repository activity dated 6–7 December
The complete commit history for this branch was enumerated for the local-date window 2026-12-06 through 2026-12-07 (UTC query boundaries 2026-12-05 23:00Z to 2026-12-08 00:00Z):
- 800 commit entries on the active project branch: 174 dated 6 December UTC and 626 dated 7 December UTC.
- 588 commit titles matched the Cabinet Simulator work terms (CAB-FENDER, cabinet, MAINBOARD, PCB, SM57, microphone, TLE2074, connector, Twin/Bassman speaker/cabinet work). The rest are unrelated repository work and must not be used as a basis for this project.
- The default `main` branch has 10 entries in the same window, including the canonical R0.7 CAB-FENDER baseline/BOM pointers and SM57 source-sweep regression. No other listed branch had commits in the window.
- The older `feature/cab-mic-rack-2u` branch contains preliminary rack architecture documents, but no commits in this date window and no R3.57 PCB state. Do not use its preliminary architecture as a replacement for the active R3.36 scope authority.

Major Cabinet Simulator progression found:
1. 6 December evening: Twin 2×12 and Bassman 4×10 acoustic/driver targets, independent LF and upper-band filter synthesis, finite-GBW checks, TLE2074 model/pin-order audit, PEQ tolerance/Monte-Carlo work, and cabinet-only scope/selector architecture.
2. 7 December early: R0.7 canonical CAB-FENDER circuit/BOM baseline, mechanical envelope and connector sourcing work, then correction of the 16-contact card-edge interpretation to eight active contacts on one face plus eight opposing NC contacts.
3. 7 December morning: MAINBOARD four-slot netlist/selector isolation, physical pad mapping, test points, SM57 on-axis digitization/fit, source-level sweep and staged dual-microphone architecture.
4. 7 December midday: SM57 active MFB realization, buffered peak/difference-summer topology, TI TLE2074AIN PDIP-14 model, OPA1656 comparison model, THT/socket requirement and single-sided F.Cu PCB constraints.
5. 7 December afternoon: R3.53–R3.57 PCB checkpoints, CAB-FENDER functional-zone placement attempt and correction, then MAINBOARD partial routing and SM57 headroom/noise validation.

This checkpoint records the full date-window commit inventory and the relevant project progression. It does not claim that every unrelated amplifier commit was used as engineering input.

## MAINBOARD — current generated board after R3.57 continuation
Files:
- `MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`
- `MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt`
- `MAINBOARD_4SLOT_PLACEMENT_DRC_R0.1.txt`
- `route_mainboard_known_nets.py`

Current verified values from latest successful KiCad workflow:
- 20 footprints; placement preserved.
- Provisional outline 100 × 140 mm; not mechanically frozen.
- 34 F.Cu track segments; 0 vias; no B.Cu tracks/zones.
- 0 geometric DRC violations; 43 unconnected items.
- Single-sided F.Cu-only validator: PASS.
- Latest build workflow run 47847483335: SUCCESS.
- No fabrication release.

The 34 segments currently cover:
- U6.2–U6.6 BUFFER_OUT unity-follower feedback;
- local J_PWR/C3/C4 supply-entry bypass links;
- U6 local ±12 V bypass and C1/C2 return;
- local J_INPUT.2–J_OUTPUT.2 AGND reference;
- J_SEL.1 BUFFER_OUT common to TP5;
- J_SEL.10 OUTPUT common to J_OUTPUT.1 and TP6.

The route script's BUFFER_OUT spur is physically routed at x=80 mm, to the left of J_SEL; an old report/comment incorrectly said x=92 mm/right-hand side. R3.58 corrects that documentation mismatch without changing board geometry.

Remaining unconnected items are not a routing PASS:
- slot power and AGND distribution remains open;
- all four slot-specific Twin/Bassman input/output throw connections remain open;
- input path J_INPUT.1 → R1.1 → U6.3 remains open;
- some power/ground test-point and slot links remain open.
The 805 connector-facing pads are still placeholders. Do not route or freeze those contacts until a physical sample or authoritative mechanical drawing verifies the exact contact numbering, tail positions, PCB thickness, edge-finger geometry and insertion orientation.

## CAB-FENDER daughtercard — latest generated placement
Files:
- `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`
- `CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt`
- `CAB_FENDER_CARD_R07_PLACEMENT_DRC_R0.1.txt`

Latest successful workflow run 47847483335:
- controlled manifest: PASS;
- 112 references in the controlled source manifest;
- report records 111/112 placed plus the temporary J1 placeholder handled separately;
- provisional 160 × 78 mm functional-zone candidate envelope;
- 0 tracks, 0 vias;
- DRC 0 geometric violations, 226 unconnected items.
This is placement-only. It is not routed or fabrication-ready.

The document `CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md` still contained the superseded 120 × 58 mm envelope; R3.58 updates it to the current provisional 160 × 78 mm candidate and explicitly keeps it unfrozen.

## SM57 — latest successful physical-model regression
Workflow run 47847542700: SUCCESS. The job completed all listed steps:
- analytical Thevenin source-level regression and transient sweep;
- XSPICE s_xfer capability probe and behavioural on-axis transfer deck;
- digitized on-axis fit validation: 0.4615 dB RMS residual;
- TI TLE2074AIN ±12 V physical MFB deck;
- E96 component synthesis and matched-difference summer checks;
- OPA1656 physical MFB deck and numerical A/B comparison;
- TLE2074AIN operating-envelope and output capacitive-load pulse-tail screen;
- integrated noise comparison.

A/B response:
- maximum AC magnitude difference: 0.0137 dB at 15 kHz;
- transient extrema difference: approximately 2.06–2.08%;
- both within the workflow's 0.15 dB / 5% regression limits.

TLE2074AIN envelope screen:
- at 140 dB SPL-equivalent, worst internal stage is SUM2 = 1.0795 Vpk at 5.36 kHz;
- the script's 9.5 Vpk guard is not approached;
- 100 mV pulse late tail is 0.057 mV p-p for 0, 100 pF, 470 pF and 1 nF output loads.
This is a finite test matrix, not a full phase-margin or loop-gain stability proof.

Integrated 20 Hz–20 kHz macro-model noise:
| Candidate | Output noise | Input-referred noise |
|---|---:|---:|
| TLE2074AIN | 20.8045 µVrms | 18.4464 µVrms |
| OPA1656 | 13.2349 µVrms | 12.0798 µVrms |

TLE2074AIN is 3.93 dB noisier at the output in this model comparison (input-referred ratio: +3.68 dB). It remains the practical preferred candidate for the next prototype because it is the same PDIP-14 THT device used on the CAB-FENDER card and avoids the OPA1656 SOIC-8 adapter. This is an explicit assembly/commonality versus noise trade-off, not a noise advantage.

Open SM57 gates:
- actual quad-package crosstalk and shared-rail coupling are not represented by the single-channel macro-model replication;
- full loop-gain/phase-margin stability remains open;
- complete passive tolerance corners and hardware noise/listening checks remain open;
- do not mark the microphone card production-frozen.

## Manufacturing and release constraints
- Single-sided F.Cu only; no vias or B.Cu tracks/zones.
- THT passives and PDIP sockets preferred; no SMD soldering assumed.
- F.SilkS blank; F.Fab and separate layout print carry component references.
- Any unavoidable crossover must be an insulated THT wire jumper with net, endpoints and wire length documented.
- No fabrication-ready claim until every required electrical connection is resolved, connector mechanics are verified, DRC is clean, and true 1:1 mirrored transfer/drill/assembly outputs are checked.

## Next concrete work
1. Continue MAINBOARD routing on known, non-connector nets first; preserve all footprints.
2. Route and validate the input path and local service test-point links only after a geometry/clearance check.
3. Keep 805-facing copper deferred until connector mechanics are verified.
4. Then route safe power/AGND distribution and only later selector throws after the connector and selector harness pin maps are frozen.
5. Review CAB-FENDER THT clearances and zone separation; do not start daughtercard copper routing from a placement-only report.
6. Continue SM57 stability, tolerance and dual-channel crosstalk/shared-supply validation.
7. Save a new restore point within 15–20 minutes of substantive work and after each meaningful validation stage.
