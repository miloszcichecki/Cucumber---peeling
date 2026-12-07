# RESTORE CHECKPOINT R3.61 — 2026-12-07

## Scope and branch
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- Cabinet Simulator only; all relevant files are under `cabinet-simulators/`.
- Do not mix with the separate Fender Twin amplifier-simulator circuit work.
- This checkpoint supersedes R3.60.

## Mechanical authority — CAB-FENDER speaker card
- Fixed outline: **58 mm × 120 mm** (58 mm card width × 120 mm depth).
- Preserve the 5 mm copper/component-free top retention band.
- 160 × 78 mm is explicitly rejected.
- Connector remains a placeholder pending confirmation of mating part, tail map, PCB thickness, edge geometry and insertion orientation.

## Latest CAB-FENDER + MAINBOARD validation
KiCad workflow **47862425272** completed SUCCESS; generated native boards and reports were committed by Actions bot at branch commit `d2bc9d65353f42fcebca87160c926a5362314a90`.

### CAB-FENDER
- Native board: `pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`.
- 58 × 120 mm envelope, 5 mm top retention keepout.
- 112 controlled references; 111 placed plus J1 temporary placeholder handling.
- Three local direct same-net F.Cu links, 0.50 mm, no vias:
  - U1.1–U1.2: TW_BUF (correct canonical net; earlier TWIN_BUF typo fixed).
  - U3.8–U3.9: BASS_LF_BUF.
  - U4.1–U4.2: BASS_OUT.
- Latest DRC: **0 geometric violations, 223 unconnected pads, 0 footprint errors**.
- This is placement plus three local links, not a fully routed board. Power, AGND, signal distribution and external interfaces remain open. Not for fabrication.

### MAINBOARD
- Native board: `pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`.
- 21 footprints including JP1; provisional outline 100 × 140 mm, not mechanically frozen.
- 41 F.Cu track segments, 0 vias, no B.Cu tracks/zones.
- Latest DRC: **0 geometric violations, 41 unconnected pads, 0 footprint errors**.
- R1.1–JP1.1 is an intentional 25 mm insulated THT wire jumper; straight pad spacing 18.42 mm. Input trunk J_INPUT.1 → JP1.1 → U6.3.
- Open: four 805 slot connector interfaces, 16 isolated selector throws, slot rail/AGND distribution, TP1–TP4 and remaining external I/O.
- Do not route into provisional HONGQIWEI 805 connector pads until physical mating geometry and tail map are confirmed. Preserve selector isolation; do not fan BUFFER_OUT to all slot inputs.
- Not for fabrication.

## SM57
- Preferred prototype op-amp: TI TLE2074AIN PDIP-14 in THT socket, selected for serviceability/package commonality with CAB-FENDER, not lower noise.
- Existing core test evidence from prior completed regression: source-level sweep, on-axis transfer fit (~0.4615 dB RMS), physical MFB candidate, E96 synthesis, TLE2074/OPA1656 A/B (max AC delta 0.0137 dB; transient difference ~2.1%), headroom and capacitive-load pulse-tail screens, comparative macro-model noise.
- Macro-model noise: TLE2074AIN 20.8045 µVrms output / 18.4464 µVrms input-referred; OPA1656 13.2349 / 12.0798 µVrms. TLE is +3.93 dB output noise in this model; common THT package is the reason for retaining it.
- Earlier shared-rail sweep completed 0.1 Ω and 0.5 Ω in both directions. 1 Ω timed out and is deferred, not passed.
- Updated regression **47862460217** is currently in progress at the XSPICE-enabled ngspice 47 build step. Do not claim PASS until all steps and reports are inspected.
- Open: full loop-gain/phase-margin proof, true quad-package internal crosstalk, shared-supply coupling acceptance, complete passive tolerance corners, hardware noise/listening checks and final source/load boundary. Do not production-freeze SM57.

## Manufacturing constraints
- Single-sided F.Cu only; no vias and no B.Cu tracks/zones.
- THT passives and DIP sockets; assume no user-side SMD soldering.
- Keep F.SilkS blank; use F.Fab and separate assembly/layout print for references and values.
- Document every insulated THT jumper with endpoints and practical wire length.
- No fabrication-ready claim until all electrical connections, connector mechanics, DRC, drill/artwork and true 1:1 print checks are closed.

## Resume sequence
1. Inspect SM57 run 47862460217 after it completes; read actual logs and metrics.
2. Continue CAB-FENDER routing from exact pad coordinates, with same-net verification and F.Cu-only rules.
3. Continue MAINBOARD routing only where geometry is verified; keep 805-facing copper blocked pending the physical connector.
4. Close SM57 stability, crosstalk and tolerance gates before production freeze.
5. Save restore points after meaningful validated stages and within 15–20 minutes of substantive work.
