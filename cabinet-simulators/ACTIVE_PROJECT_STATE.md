# ACTIVE PROJECT STATE — CAB-FENDER PCB PAIR + SM57

**Current restore point:** `pcb/RESTORE_CHECKPOINT_R3.59_2026-12-07.md`  
**Scope authority:** `ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `cab-fender-twin-bassman`  
**R3.59 follows:** MAINBOARD buffer route validation and CAB-FENDER mechanical-envelope correction.

## Current objective

Complete the matched CAB-FENDER daughtercard and four-slot MAINBOARD/backplane as real, buildable single-sided THT boards. Keep the cabinet simulator work separate from the amplifier-simulator work elsewhere in this repository.

## MAINBOARD — current verified state

Native board: `pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`

- 20 footprints; approved placement preserved.
- Provisional outline 100 × 140 mm; not mechanically frozen.
- 37 F.Cu track segments, 0 vias, no B.Cu tracks/zones.
- Latest KiCad DRC: 0 geometric violations, 42 unconnected items.
- Latest single-sided validator: PASS.
- Latest placement/build workflow: run 47853229969, SUCCESS; step `Route verified MAINBOARD local feedback link` completed.
- The BUFFER_OUT feedback branch now joins the J_SEL.1/TP5 spur to the U6 feedback node; this closes one previously missing same-net connection.
- The four HONGQIWEI 805 16P footprints and J_PWR/J_INPUT/J_OUTPUT/J_SEL remain mechanical placeholders. Do not fabricate or route connector-facing copper until the physical 805 sample/drawing and exact tail map are verified.
- Preserve the existing footprint placement. Do not fan BUFFER_OUT to all slot inputs. Selector throws remain isolated.

The current route script/report text is synchronized at R3.58. Continue only on known nets with route-by-route DRC; preserve F.Cu-only, 0.50 mm current track convention, no vias and explicit insulated THT jumpers for any future crossover.

## CAB-FENDER daughtercard — current verified state

Native board: `pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`

- 112 controlled references; current report shows 111/112 placed plus temporary J1 placeholder handling.
- Controlling mechanical envelope: 120 mm depth × 58 mm height, with a 5 mm copper/component-free top retention band.
- The 160 × 78 mm generated candidate is rejected as outside this envelope; retain it only as a temporary component/net assignment source while the THT placement is re-packed.
- Current placement has 0 tracks, 0 vias and diagnostic DRC 0 geometric violations / 226 unconnected items, but is NOT mechanically compliant and must not be routed or fabricated.
- Preserve the R0.7 validated circuit source and TLE2074AIN PDIP-14 package allocation. Next daughtercard step is a new 120 × 58 mm placement with serviceable THT clearances, followed by a fresh KiCad DRC.

## SM57 — latest CI evidence

Latest workflow run 47847542700: SUCCESS. The run completed the following checks:

- Thevenin source-level sweep and analytical loading regression: PASS.
- Approximate on-axis target fit: 0.4615 dB RMS, PASS.
- Behavioural XSPICE transfer deck and physical MFB candidate runs: PASS.
- TLE2074AIN versus OPA1656 physical-model A/B: maximum AC delta 0.0137 dB; transient extrema differ by about 2.1%, PASS against the test limits.
- TLE2074AIN envelope screen at 140 dB SPL-equivalent: worst internal stage 1.0795 Vpk; configured 9.5 Vpk guard not approached.
- Output pulse tail: 0.057 mV p-p for 0, 100 pF, 470 pF and 1 nF loads.

Integrated 20 Hz–20 kHz macro-model noise:
- TLE2074AIN: 20.8045 µVrms output; 18.4464 µVrms input-referred.
- OPA1656: 13.2349 µVrms output; 12.0798 µVrms input-referred.
- TLE2074AIN output noise is 3.93 dB higher in this comparison. It remains the practical preferred candidate because it is the same PDIP-14 THT device used on CAB-FENDER and avoids the OPA1656 SOIC-8 adapter burden. This is a trade-off, not a noise-performance win.

The SM57 device is not production-frozen. Macro-model noise is comparative, the single-channel model does not model quad-package crosstalk/shared-rail coupling, and the pulse-tail screen is not a full loop-gain/phase-margin stability proof. Complete tolerance, hardware noise and final stability checks remain OPEN.

## Manufacturing constraints

- Single-sided F.Cu copper only; no vias and no B.Cu tracks/zones.
- THT passives and DIP sockets preferred; no SMD soldering assumed.
- Keep F.SilkS blank. Put reference designators, values and footprint outlines on F.Fab and the separate assembly/layout print.
- User-facing deliverables must include native KiCad files, netlist/BOM, DRC/ERC, drill data, true 1:1 copper artwork, mirrored toner-transfer artwork, assembly layout and explicit jumper schedule.
- No board is fabrication-ready until all electrical connections, connector mechanics, DRC and print-scale checks are closed.

## Resume order

1. Continue MAINBOARD known-net routing without moving footprints; do not touch provisional 805-facing copper.
2. Resolve and verify the remaining MAINBOARD open nets, then rerun KiCad DRC and single-sided validator.
3. Re-pack CAB-FENDER THT components inside the controlling 120 × 58 mm envelope; the 160 × 78 mm candidate is rejected. Route only after this placement and connector mechanical gate.
4. Continue SM57 with full stability/phase-margin, tolerance and dual-channel crosstalk/shared-supply validation.
5. Save the next restore point within 15–20 minutes of substantive work and after each meaningful validation stage.
