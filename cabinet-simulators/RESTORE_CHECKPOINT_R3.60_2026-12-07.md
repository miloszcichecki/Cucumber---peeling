# RESTORE CHECKPOINT R3.60 — 2026-12-07

## Repository / scope
- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- Work scope: Cabinet Simulator only, under `cabinet-simulators/`.
- Do not use the Fender Twin amplifier-simulator circuits as design input.
- This checkpoint supersedes R3.59.

## Mechanical authority — CAB-FENDER speaker card
- Controlling board envelope: **58 mm × 120 mm** (58 mm card width × 120 mm depth).
- Preserve the 5 mm copper/component-free top retention band.
- The 160 × 78 mm candidate is rejected; do not restore it.
- Temporary 2×8 connector placeholder is rotated parallel to the 58 mm card edge. Actual 805 mating interface, tail geometry, PCB thickness, edge contacts and insertion orientation remain unverified.

## MAINBOARD
Latest verified workflow: CAB-FENDER KiCad build run 47860169916, SUCCESS.
- 21 footprints including the added THT jumper anchor JP1.
- 41 F.Cu track segments, 0 vias, no B.Cu tracks/zones.
- Latest KiCad DRC: **0 geometric violations**.
- 41 unconnected pads remain; the INPUT net includes one intentionally open insulated-wire link.
- Input trunk: J_INPUT.1 → JP1.1 → U6.3, four F.Cu segments in the x=3.50 mm left corridor.
- R1.1 → JP1.1 is an intentional **25 mm insulated THT wire jumper**; straight pad spacing is 18.42 mm. It crosses the BUFFER_OUT feedback/local bypass copper while remaining insulated. DRC therefore reports the jumper as an intentional open connection.
- Existing U6 BUFFER_OUT feedback, local bypass links, AGND jack-sleeve link, selector common/test-point links remain.
- Still open: four 805 slot connector interfaces, 16 isolated selector throws, slot rail/AGND distribution, TP1–TP4 and remaining external I/O.
- 805 connector copper remains deferred until the physical mating part/drawing is verified. Do not fabricate.

## CAB-FENDER daughtercard
- Validated electrical source remains R0.7; five TI TLE2074AIN PDIP-14 packages; all 112 controlled references audited (68 R, 38 C, 5 IC, 1 connector).
- The DRC-clean placement candidate fits 58 × 120 mm with 111 components placed and J1 separately positioned; 0 geometric DRC violations before adding the new local links.
- New local routing script: `pcb/route_cab_fender_local_links.py`.
- It adds three short F.Cu-only same-net links:
  - U1.1–U1.2, TWIN_BUF
  - U3.8–U3.9, BASS_LF_BUF
  - U4.1–U4.2, BASS_OUT
- Workflow run 47860558176 FAILED at the route-script guard because the expected U1 net was mistyped as TWIN_BUF; the canonical physical netlist names it TW_BUF. The route script has been corrected in commit 3bf4951. Rerun 47862425272 is in progress; do not call the links validated until its DRC report is fetched.
- Before local links, the placement-only DRC showed 226 unconnected pads. Remaining full-board routing is still substantial; this is not a routed/fabrication-ready board.

## SM57
- Preferred prototype op-amp remains TI TLE2074AIN PDIP-14 in a THT socket, matching the speaker card and serviceability preference.
- Existing core workflow tests passed: source-level sweep, on-axis transfer fit (0.4615 dB RMS), physical TLE2074 MFB, E96 synthesis, OPA1656 A/B comparison (max AC delta 0.0137 dB; transient difference about 2.1%), operating-envelope/headroom screen, capacitive-load pulse-tail screen and comparative noise analysis.
- TLE2074AIN macro-model noise estimate: 20.8045 µVrms output / 18.4464 µVrms input-referred. OPA1656: 13.2349 / 12.0798 µVrms. TLE is selected for THT package commonality, not lower noise (+3.93 dB output-noise difference versus OPA1656).
- 140 dB SPL-equivalent screen: worst internal stage SUM2 = 1.0795 Vpk; configured 9.5 Vpk guard not approached. Pulse tail 0.057 mV p-p for 0, 100 pF, 470 pF and 1 nF loads.
- Dual-channel shared-rail crosstalk diagnostic: 0.1 Ω and 0.5 Ω cases completed in both directions. The 1 Ω stress case exceeded 60 s and failed the job. The blocking regression has therefore been narrowed to 0.1/0.5 Ω only; the 1 Ω stress case is deferred, not passed. The updated regression is running as workflow 47862460217.
- Open: full loop-gain/phase-margin proof, true quad-package internal crosstalk, shared-supply coupling acceptance, complete passive tolerance corners, hardware noise/listening checks and final source/load boundary. Do not production-freeze SM57.

## Manufacturing constraints
- Single-sided F.Cu copper; no vias and no B.Cu tracks/zones.
- THT passives and DIP sockets; no user-side SMD soldering.
- F.SilkS kept blank; references go to F.Fab and the separate layout print.
- Any crossover must be an explicitly documented insulated THT wire jumper with endpoints and practical wire length.
- No fabrication-ready claim until connector mechanics, all electrical connections, DRC, drill/artwork and 1:1 print checks are closed.

## Immediate next actions
1. Fetch run 47860558176 results and inspect CAB-FENDER DRC after the three local links.
2. Fetch run 47860868319 results; if the 1 Ω stress case still times out, isolate it as a bounded diagnostic rather than blocking the remaining SM57 closure.
3. Continue CAB-FENDER routing from exact pad coordinates, preserving F.Cu-only and documenting unavoidable THT jumpers.
4. Continue MAINBOARD only on verified connector geometry; do not route into provisional 805 contacts.
5. Close SM57 loop stability and crosstalk gates before production freeze.
6. After these three workstreams are closed, begin the Sennheiser MD421 project.


## Post-checkpoint recovery notes — 2026-12-07 16:07 CET
- The prior statement that CAB-FENDER KiCad was still stuck installing was inaccurate: installation completed. The actual failure was a route-script expected-net typo (`TWIN_BUF` vs canonical `TW_BUF`).
- MAINBOARD remains at its last verified DRC state from run 47860169916 until run 47862425272 completes.
- Speaker card envelope remains 58 × 120 mm; do not use 160 × 78 mm.
