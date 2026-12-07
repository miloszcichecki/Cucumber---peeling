# RESTORE CHECKPOINT R3.59 — 2026-12-07

## Repository
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- This checkpoint supersedes R3.58 as the active continuation point.
- Scope authority: `cabinet-simulators/ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`
- Active state: `cabinet-simulators/ACTIVE_PROJECT_STATE.md`

## MAINBOARD — verified route result
Workflow: [47853229969](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47853229969), conclusion SUCCESS.

Completed workflow steps include:
- validate controlled cabinet manifest;
- validate MAINBOARD pad-level net isolation and selector mapping;
- generate native KiCad daughtercard and MAINBOARD placement;
- route verified MAINBOARD local feedback link;
- enforce single-sided F.Cu-only copper contract;
- run KiCad DRC diagnostics and upload/commit generated board artifacts.

Latest generated MAINBOARD report:
- 20 footprints, placement preserved;
- 37 F.Cu segments, 0 vias;
- no B.Cu tracks/zones;
- KiCad DRC: 0 geometric violations, 42 unconnected items;
- single-sided F.Cu-only validator completed successfully.

The R3.58 candidate route connecting the J_SEL.1/TP5 BUFFER_OUT spur to the U6 feedback node is now confirmed by the workflow. The missing same-net connection count decreased from 43 to 42. The board remains partially routed and is not fabrication-ready.

Remaining known MAINBOARD work includes slot +12V/−12V/PWR_0V distribution, AGND distribution, input path J_INPUT.1 → R1.1 → U6.3, and 16 isolated selector throw paths. 805 card-edge connector-facing copper remains deferred pending physical sample/drawing verification. Preserve all footprints; do not fan BUFFER_OUT to all slot inputs.

## CAB-FENDER daughtercard — mechanical correction
The historical mechanical plan explicitly specified a card envelope of **120 mm depth × 58 mm height**, with a 5 mm copper/component-free retention band along the top edge.

The 160 × 78 mm functional-zone candidate introduced in R3.56/R3.58 does not meet that envelope. This checkpoint rejects it as the active mechanical candidate. The existing 160 × 78 mm KiCad placement and its 0-track DRC diagnostic are retained only as a temporary component/net assignment source; they must not be routed or fabricated.

Next required work:
1. Re-pack all THT components and the temporary connector placeholder inside 120 × 58 mm.
2. Preserve the 5 mm retention band and practical socket/passive service clearances.
3. Re-run KiCad generation and DRC; if the full design cannot fit at realistic THT clearances, report the exact geometric conflict rather than silently enlarging the board or shrinking footprints.
4. Only then begin daughtercard routing.

Electrical authority remains the validated R0.7 circuit and TI TLE2074AIN PDIP-14 package allocation. Do not change filter values to make placement easier. The actual 805 card-edge mechanical interface remains provisional until physical evidence is available.

## SM57 — active candidate and open validation
- Preferred prototype device remains TI TLE2074AIN PDIP-14 in a THT socket, matching the cabinet card and user service requirement.
- A/B model comparison against OPA1656 passed the existing workflow limits: maximum AC magnitude delta 0.0137 dB and transient extrema difference about 2.1%.
- TLE2074AIN macro-model integrated noise estimate is 20.8045 µVrms output / 18.4464 µVrms input-referred; OPA1656 is lower at 13.2349 / 12.0798 µVrms. TLE is selected for common THT package/serviceability, not lower noise.
- Headroom screen at 140 dB SPL-equivalent: worst internal stage SUM2 = 1.0795 Vpk; configured 9.5 Vpk guard not approached.
- Output pulse tail screen: 0.057 mV p-p for 0, 100 pF, 470 pF and 1 nF loads.
- These tests do not constitute full loop-gain/phase-margin stability proof.

Open SM57 gates:
- full loop-gain/phase-margin stability;
- actual quad-package crosstalk and shared-rail coupling for the two independent mic channels;
- full passive tolerance corners;
- hardware noise/listening checks and final source/load boundary.
Do not production-freeze the SM57 PCB.

## Manufacturing constraints
- Single-sided F.Cu only; no vias or B.Cu tracks/zones.
- THT passives and DIP sockets; no user-side SMD soldering.
- F.SilkS blank; F.Fab and separate layout print carry component references.
- Any crossover must be a documented insulated THT wire jumper with net, endpoints and wire length.
- No fabrication-ready claim until every electrical connection, mechanical interface, DRC, drill/artwork and 1:1 print check is closed.

## Next actions
1. Continue safe MAINBOARD known-net routing from exact pad coordinates and clearance checks.
2. Re-pack CAB-FENDER inside 120 × 58 mm and validate actual THT geometry before routing.
3. Continue SM57 stability, tolerance and dual-channel crosstalk/shared-supply validation.
4. Save the next restore point after the next meaningful validation stage and within 15–20 minutes of substantive work.
