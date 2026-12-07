# ACTIVE PROJECT STATE — CAB-FENDER PCB PAIR + SM57

**Current restore point:** `RESTORE_CHECKPOINT_R3.62_2026-12-07.md`  
**Scope authority:** `ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `cab-fender-twin-bassman`  
**Current HEAD:** `1d662274fd91dfefd6c093f08dec6ce3013b2bf4`

## Latest validated state

### CAB-FENDER speaker card
- KiCad workflow 47862425272: SUCCESS.
- Native board `pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`.
- Fixed outline **58 × 120 mm**, with 5 mm copper/component-free top retention band. 160 × 78 mm is rejected.
- 112 controlled references; 111 placed plus J1 temporary placeholder handling.
- Three local F.Cu-only links: U1.1–U1.2 TW_BUF; U3.8–U3.9 BASS_LF_BUF; U4.1–U4.2 BASS_OUT.
- Latest DRC: **0 geometric violations, 223 unconnected pads, 0 footprint errors**.
- Placement and three local links only. Power, AGND, signal routing and connector interfaces remain open. Not fabrication-ready.
- Preserve validated R0.7 circuit and five TI TLE2074AIN PDIP-14 packages.

### MAINBOARD
- KiCad workflow 47862425272: SUCCESS.
- Native board `pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`; 21 footprints incl. JP1.
- Provisional 100 × 140 mm outline, not mechanically frozen.
- 41 F.Cu tracks, 0 vias, no B.Cu tracks/zones.
- Latest DRC: **0 geometric violations, 41 unconnected pads, 0 footprint errors**.
- Input trunk J_INPUT.1 → JP1.1 → U6.3; R1.1–JP1.1 is an intentional 25 mm insulated THT jumper (18.42 mm straight pad spacing).
- Four HONGQIWEI 805 connector interfaces and tail map/mechanics remain unverified. Keep connector-facing routing blocked until the physical mating part and pin map are confirmed. Keep selector throws isolated. Open: slot rail/AGND distribution, TP1–TP4 and remaining external I/O. Not fabrication-ready.

### SM57
- Workflow 47862460217: **SUCCESS**; XSPICE-enabled ngspice 47 built and all configured regression steps passed.
- Source-level calculations, Thevenin transient sweep, XSPICE capability, behavioral on-axis transfer, independent digitized fit, physical TLE2074 MFB, E96 synthesis, OPA1656 physical comparison, headroom/ringing, comparative noise and shared-rail diagnostic completed.
- TLE2074 vs OPA1656: max AC delta **0.0137 dB at 15 kHz**; transient extrema deltas **2.061% / 2.081%**. Within 0.15 dB / 5% limits.
- At 140 dB SPL-equivalent, worst SUM2 is **1.0795 Vpk at 5.36 kHz**, below 9.5 Vpk guard. Pulse late-tail is **0.057 mV p-p** for 0, 100 pF, 470 pF and 1 nF loads.
- Integrated macro-model noise, 20 Hz–20 kHz: TLE2074AIN **20.8045 µVrms output / 18.4464 µVrms input-referred**; OPA1656 **13.2349 / 12.0798 µVrms**. TLE is +3.93 dB output noise in this model; retained for THT package commonality, not noise performance.
- Shared-rail crosstalk at 0.10 Ω (both directions): −197.05 dB @1 kHz; −182.41 dB @5.36 kHz; −167.79 dB @10.513 kHz; −167.80 dB @15 kHz.
- At 0.50 Ω (both directions): −183.39 dB @1 kHz; −173.11 dB @5.36 kHz; −162.06 dB @10.513 kHz; −163.69 dB @15 kHz.
- These figures are rail-mediated coupling only; quad-package internal crosstalk and physical PCB parasitics remain unmodelled.
- **1.00 Ω feed stress case is deferred, not passed**; it timed out in the earlier full sweep.
- TLE2074AIN PDIP-14 remains the prototype candidate for commonality/serviceability. SM57 is not production-frozen.

## Remaining gates
- SM57: full loop-gain/phase-margin proof, true quad-package internal crosstalk, physical shared-supply/PCB parasitics, full passive tolerance corners, hardware noise/listening checks, final source/load boundary, and separate 1 Ω stress investigation.
- CAB-FENDER: route power, AGND and signal nets with exact pad coordinates and clearance checks.
- MAINBOARD: continue only on verified geometry; do not route 805-facing copper until the physical connector is confirmed.

## Manufacturing constraints
- Single-sided F.Cu only; no vias and no B.Cu tracks/zones.
- THT passives and DIP sockets; assume no user-side SMD soldering.
- F.SilkS blank; use F.Fab and separate assembly/layout print.
- Document every insulated THT jumper with endpoints and practical wire length.
- No fabrication release until all electrical connections, connector mechanics, DRC, drill/artwork and true 1:1 print checks are closed.

## Resume order
1. Continue CAB-FENDER power/AGND routing using exact global pad coordinates, same-net checks and geometric clearance checks.
2. Continue MAINBOARD only on verified geometry; keep 805-facing copper blocked pending physical connector verification.
3. Close SM57 loop stability, true package crosstalk, tolerance corners and hardware checks.
4. Save restore points after meaningful validated stages and within 15–20 minutes of substantive work.
