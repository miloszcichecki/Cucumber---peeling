# RESTORE MASTER R4.29 — controlled wire-link strategy and C5/C6 mounting
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`

## Previous checkpoint
- R4.28: `RESTORE_MASTER_R4.28_2026-12-08.md` (use the commit recorded in Git history for this file; the earlier R4.24 SHA is not the R4.28 commit).

## Immutable PCB baselines
- Pad baseline: `MAINBOARD_VARIANT_2_PAD_CANDIDATE_R0.2_2026-12-08.kicad_pcb`, blob `115b539b527b44b581537253bba720f32e80fbde`.
- Partial routing candidate: `MAINBOARD_VARIANT_2_ROUTING_CANDIDATE_R0.2_2026-12-08.kicad_pcb`, blob `71fa335a5bc046d1b3d9305eb411365e09605947`.
- Preserve both unchanged.

## User-approved manufacturing clarification
- F.Cu only. No B.Cu, no vias, no hidden second copper layer.
- User has now explicitly allowed a small number of insulated wire links to cross unavoidable single-layer routing conflicts.
- This is a limited exception: design target <=6 short insulated links. If more are needed, revisit placement/topology instead of accumulating jumpers.
- Wire links must be individually numbered, kept short/low, insulated, away from power wiring and mechanically secured.
- PWR_0V and AGND remain separate.
- Keep production traces >=1.00 mm; prefer 1.20–1.50 mm. Copper-edge clearance >=1.00 mm is the absolute minimum.

## Wire-link plan
- New document: `MAINBOARD_WIRE_LINK_AND_UNDERBOARD_CAP_PLAN_R0.1_2026-12-08.md`
- Commit: `f4c517b258465390a371268f8bb3605b8e546b72`
- Proposed six endpoint pairs: R4.2→JP_PAD.1 (LINE_HOT_PRO), R6.2→JP_PAD.2 (LINE_COLD_PRO), R5.2→JP_PAD.5 (LINE_HOT_CONS), R7.2→JP_PAD.6 (LINE_COLD_CONS), R8.1→U7.3 (LINE_HOT_PAD), R8.2→U7.2 (LINE_COLD_PAD).
- These are candidate endpoints only; not yet represented as electrically connected PCB tracks or validated physical wire paths.
- Direct straight-line screening found pad conflicts, so do not substitute direct F.Cu segments.

## C5/C6 underside mounting
- Retain the existing no-drill F.Cu direct-solder footprints.
- Capacitor bodies to lie flat against the underside, parallel to MAINBOARD; bent leads solder to 2.4×3.0 mm lands at 20 mm pitch.
- Current nominal body-to-Slot1 card-face gap is approximately 1.0 mm; physical clearance remains unverified and is a release gate.

## Current routing state
- 38 footprints, 155 pads, 20 F.Cu segments, 0 vias, 0 zones.
- Existing completed candidate routes: INST_IN, INST_OUT, MODE_SELECTED, LINE_OUT.
- No claim of full routing, KiCad parser/DRC, connectivity completion, Gerber validation or fabrication readiness.

## Next work
Complete a single-layer routing plan around the six candidate links; then CAB_INPUT, eight independent selector feeds and broad power distribution. Keep candidate revisions separate and preserve all previous checkpoints.
