# RESTORE CHECKPOINT R3.63 — 2026-12-07

## Repository / scope
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- Scope: Cabinet Simulator only, files under `cabinet-simulators/`.
- This checkpoint supersedes R3.62.

## MAINBOARD
- Last validated KiCad workflow: 47862425272 SUCCESS.
- Native board: `pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`.
- 21 footprints including JP1; provisional 100 × 140 mm outline.
- 41 F.Cu track segments, no vias, no B.Cu tracks/zones.
- Latest DRC: 0 geometric violations, 41 unconnected pads, 0 footprint errors.
- Existing input trunk, U6 feedback, local bypass links, AGND jack link and selector common/test-point links remain.
- R1.1–JP1.1 is an intentional 25 mm insulated THT jumper (18.42 mm straight pad spacing).
- Keep 805 connector-facing copper blocked pending the physical socket/tail map and mechanical stack-up. Keep selector throws isolated. Not fabrication-ready.

## CAB-FENDER speaker card
- Mechanical authority remains **58 × 120 mm**, with 5 mm copper/component-free top retention band. The 160 × 78 mm alternative is rejected.
- Native board: `pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`.
- R0.7 electrical manifest remains 112 controlled references; five TI TLE2074AIN PDIP-14 packages.
- Three local F.Cu links remain: U1.1–U1.2 TW_BUF; U3.8–U3.9 BASS_LF_BUF; U4.1–U4.2 BASS_OUT.
- Latest KiCad DRC from workflow 47862425272: 0 geometric violations, 223 unconnected pads, 0 footprint errors.
- **New finding R3.63:** current generator assigns functional-zone labels but packs all items with one global MaxRects free-rectangle pool. The resulting zone extents overlap across almost the entire board (measured in `CAB_FENDER_ROUTING_READINESS_AUDIT_R0.1_2026-12-07.md`). This is not a functional signal-flow placement; do not begin long signal/power routes on this layout.
- Next: build and compare deterministic 2-D placement candidates within the unchanged 58 × 120 mm outline, optimize same-net distances and local feedback/bypass loops, retain 5 mm top keepout, and re-run DRC. Keep J1 as a placeholder only until the actual 805 contact/tail geometry is confirmed.
- The audit report is an engineering blocker record, not a release. No fabrication outputs.

## SM57
- Workflow 47862460217 completed SUCCESS; XSPICE-enabled ngspice 47 and all configured regression steps passed.
- TLE2074 vs OPA1656 physical MFB comparison: max AC delta 0.0137 dB at 15 kHz; transient extrema deltas 2.061% / 2.081%, within 0.15 dB / 5% gates.
- 140 dB SPL-equivalent screen: worst SUM2 1.0795 Vpk at 5.36 kHz, below 9.5 Vpk guard. Pulse late-tail 0.057 mV p-p for 0, 100 pF, 470 pF and 1 nF loads.
- Macro-model noise 20 Hz–20 kHz: TLE2074AIN 20.8045 µVrms output / 18.4464 µVrms input-referred; OPA1656 13.2349 / 12.0798 µVrms. TLE is +3.93 dB output noise in this model; retained for THT package commonality, not lower noise.
- Shared-rail coupling diagnostic at 0.10 Ω and 0.50 Ω completed in both directions. 1.00 Ω stress case deferred, not passed.
- Still open: full loop-gain/phase-margin proof, true quad-package internal crosstalk, physical PCB parasitics, full passive tolerance corners, hardware noise/listening checks, source/load boundary, separate 1 Ω stress investigation. Not production-frozen.

## Manufacturing constraints
- F.Cu only, no vias and no B.Cu tracks/zones.
- THT passives and DIP sockets; assume no user-side SMD soldering.
- F.SilkS blank; F.Fab and separate assembly/layout print.
- Document every insulated THT jumper.
- No fabrication release until all electrical connections, connector mechanics, DRC, drill/artwork and true 1:1 print checks are closed.

## Resume order
1. CAB-FENDER: fix functional placement before adding long copper; generate at least two deterministic 2-D candidates and compare routing/clearance metrics.
2. MAINBOARD: continue verified non-805 routing only; no speculative connector copper.
3. SM57: close stability, internal package crosstalk, tolerance and hardware gates.
4. Save restore points after meaningful validated stages and within 15–20 minutes of substantive work.
