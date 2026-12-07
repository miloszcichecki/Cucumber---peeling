# ACTIVE PROJECT STATE — CAB-FENDER PCB PAIR + SM57

**Current restore point:** `RESTORE_CHECKPOINT_R3.60_2026-12-07.md`  
**Scope authority:** `ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `cab-fender-twin-bassman`  
**R3.60 follows:** MAINBOARD buffer route validation and CAB-FENDER mechanical-envelope correction.

## Current objective

Complete the matched CAB-FENDER daughtercard and four-slot MAINBOARD/backplane as real, buildable single-sided THT boards. Keep the cabinet simulator work separate from the amplifier-simulator work elsewhere in this repository.

## MAINBOARD — current verified state

Native board: `pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`

- 21 footprints including the THT jumper anchor JP1; approved existing placement otherwise preserved.
- Provisional outline 100 × 140 mm; not mechanically frozen.
- 41 F.Cu track segments, 0 vias, no B.Cu tracks/zones.
- Latest KiCad DRC: **0 geometric violations**, 41 unconnected pads.
- Latest placement/build workflow: run 47860169916, SUCCESS.
- Input trunk: J_INPUT.1 → JP1.1 → U6.3, four F.Cu segments in the x=3.50 mm left corridor.
- R1.1 → JP1.1 is one intentional **25 mm insulated THT wire jumper** (18.42 mm straight pad spacing). This is the documented single open connection; it crosses feedback/bypass copper while insulated.
- Existing U6 BUFFER_OUT feedback, local bypass links, AGND jack-sleeve link, selector common/test-point links remain.
- Still open: four 805 slot connector interfaces, 16 isolated selector throws, slot rail/AGND distribution, TP1–TP4 and remaining external I/O.
- Four HONGQIWEI 805 16P footprints and J_PWR/J_INPUT/J_OUTPUT/J_SEL remain mechanical placeholders. Do not fabricate or route connector-facing copper until the physical 805 sample/drawing and exact tail map are verified.
- Preserve the existing footprint placement. Do not fan BUFFER_OUT to all slot inputs. Selector throws remain isolated.

## CAB-FENDER daughtercard — current verified state

Native board: `pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`

- 112 controlled references; 111 components placed plus temporary J1 placeholder handling.
- Controlling mechanical envelope: **58 mm × 120 mm** (58 mm card width × 120 mm depth), with a 5 mm copper/component-free top retention band.
- The 160 × 78 mm candidate is rejected. Do not restore or fabricate it.
- DRC-clean global placement candidate previously passed with 0 geometric violations; the current workflow adds three short F.Cu links and must be checked before accepting the new report.
- New local routing script: `pcb/route_cab_fender_local_links.py`; intended links are U1.1–U1.2 (TWIN_BUF), U3.8–U3.9 (BASS_LF_BUF), and U4.1–U4.2 (BASS_OUT).
- Current validation workflow: run 47860558176, still in progress at checkpoint time.
- Preserve the R0.7 validated circuit source and TI TLE2074AIN PDIP-14 package allocation. The card is not fully routed and is not fabrication-ready.

## SM57 — latest CI evidence

Latest completed core regression: run 47859776280. All tests through the comparative noise analysis passed; the added dual-channel shared-rail crosstalk step failed because the 1 Ω feed case exceeded the 30 s per-deck timeout.

Core evidence:
- Thevenin source-level sweep and analytical loading regression: PASS.
- Approximate on-axis target fit: 0.4615 dB RMS, PASS.
- Behavioural XSPICE transfer deck and physical MFB candidate runs: PASS.
- TLE2074AIN versus OPA1656 physical-model A/B: maximum AC delta 0.0137 dB; transient extrema differ by about 2.1%, PASS against the test limits.
- TLE2074AIN envelope screen at 140 dB SPL-equivalent: worst internal stage 1.0795 Vpk; configured 9.5 Vpk guard not approached.
- Output pulse tail: 0.057 mV p-p for 0, 100 pF, 470 pF and 1 nF loads.

Integrated 20 Hz–20 kHz macro-model noise:
- TLE2074AIN: 20.8045 µVrms output; 18.4464 µVrms input-referred.
- OPA1656: 13.2349 µVrms output; 12.0798 µVrms input-referred.
- TLE2074AIN output noise is 3.93 dB higher in this comparison. It remains the practical preferred candidate because it is the same PDIP-14 THT device used on CAB-FENDER and avoids the OPA1656 SOIC-8 adapter burden. This is a package/commonality trade-off, not a noise-performance win.

The optimized shared-rail diagnostic rerun is run 47860868319: lower AC sweep density, both directions at 0.1/0.5 Ω, one direction at 1 Ω due channel symmetry, 60 s per-deck timeout. It is still in progress at checkpoint time.

SM57 is not production-frozen. Full loop-gain/phase-margin proof, true quad-package internal crosstalk, shared-supply coupling acceptance, complete passive tolerance corners, hardware noise/listening checks and final source/load boundary remain OPEN.

## Manufacturing constraints

- Single-sided F.Cu copper only; no vias and no B.Cu tracks/zones.
- THT passives and DIP sockets preferred; no SMD soldering assumed.
- Keep F.SilkS blank. Put reference designators, values and footprint outlines on F.Fab and the separate assembly/layout print.
- User-facing deliverables must include native KiCad files, netlist/BOM, DRC/ERC, drill data, true 1:1 copper artwork, mirrored toner-transfer artwork, assembly layout and explicit jumper schedule.
- No board is fabrication-ready until all electrical connections, connector mechanics, DRC and print-scale checks are closed.

## Resume order

1. Inspect CAB-FENDER workflow 47860558176 and accept the three local links only after DRC review.
2. Inspect SM57 workflow 47860868319; if the 1 Ω case still times out, isolate it as a bounded stress diagnostic without blocking the 0.1/0.5 Ω results.
3. Continue CAB-FENDER routing from exact pad coordinates, preserving F.Cu-only and documenting unavoidable insulated THT jumpers.
4. Continue MAINBOARD only on verified connector geometry; do not route into provisional 805 contacts.
5. Close SM57 loop stability, tolerance and crosstalk gates before production freeze.
6. After these workstreams are closed, begin the Sennheiser MD421 project.
7. Save restore points after meaningful validation stages and within 15–20 minutes of substantive work.
