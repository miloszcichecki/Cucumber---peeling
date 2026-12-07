# RESTORE CHECKPOINT R3.63 — 2026-12-07 22:38 UTC

## Repository
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- Preserve commit history; do not reset or force-push.
- Latest source commit at checkpoint: `afc37a52d87dda211313a840f6d486a84957d786`.
- Latest successful baseline rebuild before current experiment: workflow #248, commit `ec745949e8426b9bb57cd90014d36fd1b878764f`.
- Current workflow #249 is running for commit `afc37a52d87dda211313a840f6d486a84957d786`; it tests added local CAB-FENDER power/return links.

## Fixed mechanical / electrical constraints
- MAINBOARD HONGQIWEI 805 connector row spacing datum 5.04 mm, contact pitch 3.96 mm. Do not substitute EDAC 305 / 3.56 mm geometry.
- CAB-FENDER outline 58 × 175 mm, Twin left and Bassman right, shared U3 DIP14 at centre with 0.45 mm local moat.
- Single-sided F.Cu only. No B.Cu tracks/zones, no vias. Crossovers must be explicit insulated THT wire links.
- Keep Twin/Bassman signals separate. CAB-FENDER shared nets only +12V, -12V, PWR_0V, AGND.
- Do not claim fabrication readiness until all nets routed, DRC reviewed, edge-contact mating geometry and mechanical fit verified.

## MAINBOARD
Files:
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt`
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_DRC_R0.1.txt`
- Generator: `cabinet-simulators/pcb/route_mainboard_known_nets.py`
- New route planning document: `cabinet-simulators/pcb/MAINBOARD_SLOT_ESCAPE_PLAN_R0.1.md`

Last verified baseline (workflow #248, 2026-12-07T22:35:17Z):
- 21 footprints, 67 F.Cu segments, 0 vias.
- **0 geometric DRC violations, 36 unconnected-pad items.**
- Existing verified local routes include U6 feedback, local power entry/bypass, panel grounds, selector commons/testpoints, input path, TP1–TP4, and documented R1.1–JP1.1 insulated input jumper.
- Board outline 100 × 140 mm remains provisional.
- Keep the 67-segment DRC0 state as baseline.

Rejected experiments:
- Four offset vertical slot-rail buses caused track crossings; reverted.
- A direct +12V vertical trace on x=36.14 mm passed through no-net J_SLOT1.9 at (36.14,20.52) and crossed AGND, BUFFER_OUT, OUTPUT and PWR_0V. DRC found 10 violations. Reverted; do not restore.
- MAINBOARD_SLOT_ESCAPE_PLAN_R0.1.md records all 16 slot-to-selector endpoint pairs and the four supply/return rails, plus these failed test findings.
Remaining: 4 slot service rails (+12V, -12V, PWR_0V, AGND), 16 separate slot-to-selector signal paths, and the documented R1.1–JP1.1 jumper. Preserve pin mapping and 5.04 mm connector datum.

## CAB-FENDER
Files:
- `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`
- `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt`
- `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_DRC_R0.1.txt`
- Generator: `cabinet-simulators/pcb/generate_cab_fender_partitioned_candidate.py`
- Local router: `cabinet-simulators/pcb/route_cab_fender_local_links.py`

Last verified completed routing state (workflow #247, 2026-12-07T22:35:17Z):
- Board 58 × 175 mm, 112/112 references placed.
- **32 F.Cu segments, 0 vias.**
- **8 DRC violations**, all eight are intentional J1 edge-finger copper-to-edge findings at 0.000 mm; exact edge-contact mating geometry remains open. Do not move pads inward to silence these.
- **193 unconnected-pad items** (down from 223 in the initial placement baseline).
- The 32 local links connect adjacent same-net pads in Twin/Bassman signal chains, including decoupling and local DIP14 links. They passed DRC with no new geometric violations.
- Still not routed completely: long signal runs, power distribution, AGND trunks and J1 fanout remain open.

Current unverified experiment in workflow #249:
- Adds two direct local PWR_0V links C34.1-C33.2 and C34.1-C35.2.
- Adds a three-segment +12V detour C33.1-C35.1 around the intervening PWR_0V pad C34.1.
- The intended total is 37 F.Cu segments if accepted. Do not treat as accepted until DRC is fetched and reviewed.
- If the detour crosses C34.1 or any unrelated pad, revert the detour and keep the previous 32-segment DRC state.

## CI / toolchain
- Workflow: `.github/workflows/cab-fender-kicad.yml`
- Host GitHub runner checks out normally; KiCad 9.0.9 official Docker image runs as runner UID. Avoid apt refresh and job-level container.
- Green CI means build completed; it does not mean fabrication-ready. DRC reports remain the authority for geometry/connectivity.

## Next actions
1. Fetch workflow #249 DRC and accept or revert the C33/C34/C35 power experiment.
2. Keep MAINBOARD at DRC0 while developing slot rail escapes and selector signal routing from the endpoint table. Never re-add failed continuous buses.
3. Continue CAB-FENDER local routes only where the actual DRC coordinates prove a short same-net path; do not connect DIP pins across an intervening different-net pin.
4. Save the next checkpoint after another 15 minutes of active work, even if no source changed.
