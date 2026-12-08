# RESTORE CHECKPOINT R3.62 — 2026-12-07

## Scope
- Repository `miloszcichecki/Cucumber---peeling`, branch `cab-fender-twin-bassman`.
- Cabinet Simulator only, under `cabinet-simulators/`; do not mix with amplifier-simulator projects.
- Supersedes R3.61.

## CAB-FENDER speaker card
- Fixed mechanical envelope: **58 × 120 mm**, with 5 mm copper/component-free top retention band. 160 × 78 mm remains rejected.
- KiCad workflow 47862425272: SUCCESS.
- Native board: `pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`.
- 112 controlled references; 111 placed plus J1 temporary placeholder handling.
- Three verified local F.Cu links, 0.50 mm, no vias: U1.1–U1.2 TW_BUF; U3.8–U3.9 BASS_LF_BUF; U4.1–U4.2 BASS_OUT.
- Latest DRC: **0 geometric violations, 223 unconnected pads, 0 footprint errors**.
- Only placement + three local links; main power, AGND, signal routing and connector interfaces remain open. Not fabrication-ready.
- Preserve validated R0.7 circuit and five TI TLE2074AIN PDIP-14 packages.

## MAINBOARD
- KiCad workflow 47862425272: SUCCESS.
- Native board: `pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`.
- 21 footprints incl. JP1; provisional 100 × 140 mm outline, not mechanically frozen.
- 41 F.Cu tracks, 0 vias, no B.Cu tracks/zones.
- Latest DRC: **0 geometric violations, 41 unconnected pads, 0 footprint errors**.
- Input trunk J_INPUT.1 → JP1.1 → U6.3; R1.1–JP1.1 is an intentional 25 mm insulated THT jumper (18.42 mm straight pad spacing).
- Four HONGQIWEI 805 connector interfaces and their tail map/mechanics remain unverified. Keep all connector-facing routing blocked until physical mating sample/drawing is verified. 16 selector throws stay isolated. Open: slot rail/AGND distribution, TP1–TP4 and remaining external I/O. Not fabrication-ready.

## SM57 — latest regression
- Workflow **47862460217** completed SUCCESS; XSPICE-enabled ngspice 47 built successfully.
- Source-level calculations, Thevenin transient sweep, XSPICE capability, behavioral on-axis transfer, independent digitized fit, physical TLE2074 MFB, E96 synthesis, OPA1656 physical comparison, headroom/ringing, comparative noise and shared-rail diagnostic all completed without a failing step.
- TLE2074 vs OPA1656 physical MFB comparison: max AC delta **0.0137 dB at 15 kHz**; transient extrema deltas **2.061% / 2.081%**. Test passed limits 0.15 dB / 5%.
- Operating envelope: at 140 dB SPL-equivalent, worst SUM2 is **1.0795 Vpk at 5.36 kHz**, below 9.5 Vpk guard. Pulse late-tail is **0.057 mV p-p** for 0, 100 pF, 470 pF and 1 nF loads.
- Comparative integrated macro-model noise (20 Hz–20 kHz): TLE2074AIN **20.8045 µVrms output / 18.4464 µVrms input-referred**; OPA1656 **13.2349 / 12.0798 µVrms**. TLE is +3.93 dB output noise in this model; retained for THT package commonality, not noise performance.
- Shared-rail crosstalk, four decks at 0.10/0.50 Ω, both aggressor directions:
  - 0.10 Ω: −197.05 dB @1 kHz; −182.41 dB @5.36 kHz; −167.79 dB @10.513 kHz; −167.80 dB @15 kHz.
  - 0.50 Ω: −183.39 dB @1 kHz; −173.11 dB @5.36 kHz; −162.06 dB @10.513 kHz; −163.69 dB @15 kHz.
  - Validator reports all finite and victim below aggressor. These are **rail-mediated coupling only**; internal quad-package crosstalk and physical PCB parasitics are unmodelled.
- **1.00 Ω feed stress case is excluded/deferred, not passed**; it timed out in the earlier full sweep. Do not claim a three-impedance pass.
- Prototype op-amp remains TI TLE2074AIN PDIP-14 in THT socket for commonality/serviceability. It is not production-frozen.

## Remaining SM57 gates
- Full loop-gain / phase-margin proof.
- True quad-package internal crosstalk and physical shared-rail/PCB parasitic coupling.
- Complete passive tolerance corners.
- Hardware noise/listening verification.
- Freeze source/load boundary.
- Keep 1 Ω feed as separate bounded stress investigation.

## Manufacturing constraints
- Single-sided F.Cu only; no vias and no B.Cu tracks/zones.
- THT passives and DIP sockets; assume no user-side SMD soldering.
- F.SilkS blank; use F.Fab and separate assembly/layout print.
- Document every insulated THT jumper with endpoints and practical wire length.
- No fabrication release until all electrical connections, connector mechanics, DRC, drill/artwork and true 1:1 print checks are closed.

## Resume order
1. Continue CAB-FENDER power/AGND routing using exact global pad coordinates, same-net checks and geometric clearance checks; no blind autorouting.
2. Continue MAINBOARD only on verified geometry; keep 805-facing copper blocked pending physical connector verification.
3. Close SM57 loop stability, true package crosstalk, tolerance corners and hardware checks.
4. Save restore points after meaningful validated stages and within 15–20 minutes of substantive work.
