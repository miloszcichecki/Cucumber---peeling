# RESTORE POINT — MAINBOARD / CAB-FENDER / SM57 R0.2

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Latest checkpoint HEAD: `26058c4021e1302c22f3b785afd01c1089ad7183`
Purpose: preserve current working state and prevent losing the next PCB/validation steps.

## User-approved priorities
1. Finish MAINBOARD first; do not begin MD421 implementation as a fourth parallel workstream.
2. Finish the first CAB-FENDER speaker card PCB in parallel, with practical THT spacing.
3. Continue SM57 electrical/simulation validation in parallel.
4. Save meaningful restore points frequently, targeting approximately every 15 minutes during active work.
5. Cabinet card mechanics: 58 mm board height/width across the rack; length may exceed 120 mm. Current zoned candidate is 58 × 175 mm, not yet mechanically frozen.
6. No extra printed guide rails or new chassis holes. Use lower edge connector as one locating point and a simple approximately 30 mm upper retaining bar opposite it, provided it clears parts/copper and does not point-load the laminate. Controls and rotary switches mount to the enclosure, not plug-in boards. Rack installation and no routine cable handling are assumed.
7. Four 805 16P connectors are intended for the four cabinet cards: eight active positions on one PCB face; opposite face NC. No larger connectors are being ordered until later card pinouts and local availability are checked.

## MAINBOARD current evidence and work
- Native provisional board: `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`, envelope 100 × 140 mm.
- 21 footprints; 61 F.Cu segments in the last downloaded artifact; no vias.
- The latest available downloaded CI artifact was run 47896846302 (artifact 16094057770; generated 2026-12-07 19:02 UTC).
- Its DRC reported 4 F.Cu track crossings and 36 unconnected pads.
- The four crossing locations were traced to the negative-rail test-point drop crossing PWR_0V, the BUFFER_OUT spur crossing the R1 AGND return, and the OUTPUT trunk crossing the TP4 AGND route.
- Route script `cabinet-simulators/pcb/route_mainboard_known_nets.py` was changed in commit `258a1d6f52c665d66c055f29a14a1c7b674e1987`:
  - move -12 V test-point drop to x=92 mm;
  - move TP4 AGND corridor to x=17 mm;
  - move R1 AGND return corridor to x=76 mm.
- These are corrective geometry edits, NOT yet validated by a fresh KiCad DRC. The first run on the corrected route script, 47899917526, failed at runner startup before any job was created; this is infrastructure failure, not a route pass or a route failure. A new concurrency group v4 and 45-minute timeout were committed in `26058c4021e1302c22f3b785afd01c1089ad7183` to give the next run a clean slot. Do not mark the crossings cleared until a new KiCad report confirms it.
- 36 unconnected pads in the last DRC include slot power/ground distribution and per-slot Twin/Bassman input/output connections to the external 2P8T selector harness. These are not all intentional opens; the remaining electrical routing is still required.
- Slot pad function map: each 805 slot active face is +12V, -12V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT, AGND. Opposite face NC.
- Selector map: J_SEL pole 1 common BUFFER_OUT, pole 2 common OUTPUT; eight throws correspond to the four slots × Twin/Bassman. See `MAINBOARD_PAD_NETLIST_R0.1.csv` and `MAINBOARD_4SLOT_CONNECTOR_FUNCTION_MAP_R0.1.csv`.
- J_PWR remains a provisional 3-position screw-terminal footprint: +12V, PWR_0V, -12V. PSU topology/order code not frozen.
- Four 805 footprints remain placeholders; actual spring-contact tail map, pad spacing, accepted PCB thickness, edge pad dimensions and insertion orientation still require the actual part drawing/sample.
- New comparison note `HONGQIWEI_805_VS_EDAC_305_MECHANICAL_COMPARISON_R0.1.md`: EDAC 305-016-556-202 is dual-row 16P, 3.96 mm pitch, 3.56 mm row spacing, accepts 1.37–1.78 mm PCB and has 54.71 mm overall length. HONGQIWEI 805 listing confirms 3.96 mm pitch but does not publish enough exact mechanical dimensions. EDAC is a reference style, not a confirmed drop-in replacement; measure the ordered Chinese sockets before footprint freeze.
- Intentional insulated 25 mm THT wire jumper R1.1–JP1.1 remains documented.
- Do not route the four slot edge-contact faces or release artwork until exact connector mechanics are checked.

## CAB-FENDER current evidence and work
- Original placement artifact in run 47896846302: 58 × 120 mm legacy placement, 112-component physical netlist, 3 short local F.Cu links, zero vias.
- Its DRC showed zero geometric violations but 223 unconnected pads; this is not a routed card and not a fabrication release.
- The old placement has global packing and is not the selected physical signal-flow placement.
- A separate 58 × 175 mm zoned Twin/Bassman candidate generator exists at `generate_cab_fender_partitioned_candidate.py`. A source defect was found and corrected: it previously set two copper layers despite the single-sided contract. Commit `02b18eb7333fcc5f021b301a1be2d412767215b4` changes it to one copper layer and adds an explicit report statement for F.Cu-only. The current CI artifact did not contain its candidate board/report, so successful generation, fit and DRC are still not established.
- Preserve independent complete Twin and Bassman signal paths; only supply rails and grounds are shared. U3 is a single physical DIP14 quad package assigned separate amp sections, not a shared signal stage.
- Keep THT parts and practical hand-soldering spacing. F.SilkS blank. Single-sided F.Cu only, no vias/B.Cu.
- 5 mm top retention keepout remains.

## SM57 current status
- Preferred prototype op-amp: TLE2074AIN PDIP-14 in socket; OPA1656 remains comparison candidate.
- Previously validated: on-axis transfer fit ~0.4615 dB RMS; physical MFB candidate and behavioral transfer regression PASS; TLE2074AIN vs OPA1656 A/B max AC delta 0.0137 dB at 15 kHz and transient deltas ~2.1% within limits; 140 dB SPL-equivalent headroom screen PASS; pulse late-tail PASS through 1 nF; shared-rail crosstalk at 0.10Ω and 0.50Ω PASS.
- 1.00Ω feed stress timed out and is DEFERRED, not PASS.
- Latest full SM57 CI regression run 47896846302 completed successfully, including XSPICE/ngspice 47 build, source-level calculations, on-axis transfer fit, physical TLE2074 MFB and OPA1656 A/B, headroom/ringing, macro-model noise, and dual-channel shared-rail crosstalk at 0.10Ω and 0.50Ω.
- The 1.00Ω feed stress case remains explicitly deferred and was not run; the passing crosstalk result is rail-mediated only, not internal package or PCB-parasitic coupling.
- Still open: full loop-gain/phase-margin proof, true quad-package internal crosstalk, physical shared-rail/PCB parasitics, full passive tolerance corners, hardware noise/listening, source/load boundary.
- Do not repeat already passing tests unless needed; next meaningful work is loop stability and tolerance-corner validation.

## Connector planning convention
- For single-sided PCB, count contacts usable on the one engaged face, then multiply by two for the nominal 805 total: 8 usable = 805 16P; 10 = 20P; 12 = 24P; 15 = 30P.
- Four 805 16P connectors for cabinet cards only at this stage.
- Microphone card and BLEND/MASTER/MONITOR card require later confirmed pinouts; 20P/24P are planning classes, not purchase decisions.

## Next actions
1. Get a fresh KiCad run for the corrected MAINBOARD routing script and inspect DRC.
2. Continue MAINBOARD route plan: connect +12V, -12V, PWR_0V and AGND to all four slot interfaces; route all 16 per-slot audio nets to the matching selector throws without cross-net shorts; preserve isolation and document any insulated jumpers.
3. Re-run pad-netlist/selector isolation checks, DRC and F.Cu-only contract.
4. Get the 58 × 175 mm CAB-FENDER candidate generator to complete; inspect physical placement, clearances, 5 mm keepout, and DRC. Then begin routed single-sided copper and jumper schedule.
5. Continue SM57 loop stability/tolerance validation.
6. Update this checkpoint at roughly 15-minute intervals during active work and after each meaningful validated stage.

## Release boundary
Neither MAINBOARD nor CAB-FENDER is fabrication-ready at this checkpoint. The latest corrected MAINBOARD routing has not yet been validated by a fresh DRC; the CAB-FENDER 58 × 175 mm candidate has not yet been verified in the downloaded CI artifact. Preserve these caveats.
