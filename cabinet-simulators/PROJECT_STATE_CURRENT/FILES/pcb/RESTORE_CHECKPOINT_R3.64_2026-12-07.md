# RESTORE CHECKPOINT R3.64 — 2026-12-07 22:52 UTC

## Repository
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- Latest source commit: `6d587f3da66a75b9da717b9f60d6bebd128e6893`.
- Preserve history; do not reset or force-push.
- Current workflow #259 tests a small T3_N escape adjustment.

## Fixed decisions / constraints
- MAINBOARD 805 footprint row spacing datum 5.04 mm, contact pitch 3.96 mm; do not substitute EDAC 305 / 3.56 mm geometry.
- CAB-FENDER outline 58 × 175 mm, Twin left, Bassman right, shared U3 DIP14 at centre with 0.45 mm local moat.
- F.Cu only, no B.Cu tracks/zones, no vias. Crossovers must be explicit insulated THT wire links.
- Keep Twin/Bassman signals separate. CAB-FENDER shared nets only +12V, -12V, PWR_0V, AGND.
- Do not claim fabrication readiness until all nets routed, DRC reviewed, J1 edge mating geometry and mechanical fit verified.

## MAINBOARD
Files:
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt`
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_DRC_R0.1.txt`
- Router: `cabinet-simulators/pcb/route_mainboard_known_nets.py`
- Routing plan: `cabinet-simulators/pcb/MAINBOARD_SLOT_ESCAPE_PLAN_R0.1.md`

Last verified baseline (workflow #248, 2026-12-07T22:35:17Z):
- 21 footprints, 67 F.Cu segments, 0 vias.
- **0 geometric DRC violations, 36 unconnected-pad items.**
- Existing verified local routes include U6 feedback, local power entry/bypass, panel grounds, selector commons/testpoints, input path, TP1–TP4 and documented R1.1–JP1.1 insulated INPUT jumper.
- Outline 100 × 140 mm remains provisional.
- Keep this DRC0 state as baseline.

Rejected experiments:
- Four offset vertical slot-rail buses crossed existing copper; reverted.
- Direct +12V trace on x=36.14 mm passed through no-net J_SLOT1.9 at (36.14,20.52) and crossed AGND, BUFFER_OUT, OUTPUT and PWR_0V; DRC 10 violations. Reverted.
- No slot rail or selector signal copper is accepted yet. Remaining: 4 slot service rails (+12V, -12V, PWR_0V, AGND), 16 separate slot-to-selector signal paths, plus the already documented input wire link.
- The endpoint table and failed-bus findings are in MAINBOARD_SLOT_ESCAPE_PLAN_R0.1.md. Preserve pin mapping and 5.04 mm connector datum.

## CAB-FENDER
Files:
- `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`
- `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt`
- `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_DRC_R0.1.txt`
- Router: `cabinet-simulators/pcb/route_cab_fender_local_links.py`

Last fully verified DRC-clean local routing state (workflow #257, 2026-12-07T22:47:39Z):
- 112/112 references placed, 65 F.Cu track segments, 0 vias.
- **8 DRC violations**, all eight intentional J1 edge-finger copper-to-edge findings at 0.000 mm; mating connector geometry is still a placeholder. Do not move pads inward to silence these.
- **178 unconnected-pad items**.
- 38 direct same-net links plus nine local detours; these passed geometric DRC. They connect local Twin/Bassman signal chains, decoupling and local AGND escapes.
- Remaining long signal runs, power distribution, AGND trunks and J1 fanout are not routed.

Current unverified T3_N experiment in workflow #259:
- Four-segment C9.2–R19.2 route avoids C9.1 (T3_X) and R20.2 (T4_X).
- First trial lane x=10.00 mm caused one 0.145 mm clearance violation to U2.1; it has been shifted to x=9.50 mm in source commit `6d587f3...`.
- Accept only if the new DRC shows no violations beyond the eight intentional J1 edge findings. Otherwise remove the T3_N polyline and preserve workflow #257 baseline (65 tracks / 178 opens).

Rejected CAB-FENDER routes:
- Direct R52.2–R55.2 AGND link crossed B3_X / C21.1; removed.
- Direct C9.2–R19.2 T3_N link crossed T3_X; replaced with dog-leg trial.
- Direct U4.5–R42.2 AGND link was misidentified and shorted B2_BP_N; removed.
- C32.2–U3.11 -12V detour crossed U3.10 BASS_LF_HP1 and R52.2 AGND; removed.
- Direct R37.1–U3.14 was too close to C17.2; retained only the dog-leg around C17.2 that passed DRC.

## CI / toolchain
- Workflow: `.github/workflows/cab-fender-kicad.yml`
- KiCad 9.0.9 official Docker image on normal GitHub runner; avoid apt refresh and job-level container.
- Green CI means build completed; DRC report remains the geometry/connectivity authority.

## Next actions
1. Fetch workflow #259 DRC and accept or revert shifted T3_N dog-leg.
2. Continue CAB-FENDER local routes only from exact DRC pad coordinates; preserve the DRC0 geometry state and do not bridge different-net pads.
3. Continue MAINBOARD slot escape design without restoring failed continuous vertical buses; document each wire link physically.
4. Save the next checkpoint after another 15 minutes of active work, even if no source changed.
