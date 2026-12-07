# ACTIVE RESTORE POINT R3.46 — 2026-12-07

**Branch:** `cab-fender-twin-bassman`  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Previous baseline:** R3.45  
**SM57 calculation update:** sensitivity and input-level budget R0.1 added in commit `110a53696bd6410b90a9d976aa668b4a6fb13fa1`.

## 1. Cabinet daughtercard — unchanged, not fabrication-ready

Preserve the R3.45 controlled sources and physical TLE2074AIN DIP14 pin map:
- `pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`
- `pcb/CAB_FENDER_TLE2074AIN_PHYSICAL_PINMAP_R0.1.md`
- `pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`

Latest placement evidence from R3.45:
- 112 footprints (111 fitted components plus J1 placeholder), provisional 120 × 58 mm outline.
- 0 tracks / 0 vias.
- DRC diagnostic: 112 violations (98 silk overlaps, 14 silk-over-copper), 226 unconnected pads, 0 footprint errors.
- Placement is area-packed, not functional-zone layout. Do not route it as-is.
- J1 is still a generic 2×8 placeholder; the selected HONGQIWEI 805 16P mating contact geometry, numbering, thickness, bevel and plating remain open.
- No complete schematic, routed copper, jumper plan, ERC or fabrication outputs.

Important: the active physical manifest expands the TLE2074AIN package pins explicitly (A 1/2/3, B 7/6/5, C 8/9/10, D 14/13/12; supplies 4 and 11). Do not regress to the legacy channel-local A/B/C/D pin notation.

## 2. Four-slot MAINBOARD — unchanged, not fabrication-ready

Preserve:
- `pcb/MAINBOARD_PAD_NETLIST_R0.1.csv`
- `pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`
- `pcb/MAINBOARD_4SLOT_SELECTOR_NETMAP_R0.1.md`

R3.45 evidence:
- 20 provisional footprints, 100 × 140 mm preliminary outline.
- 0 tracks / 0 vias.
- Geometric DRC diagnostic: 0 violations; 55 unconnected pads.
- Pad-level netlist validator PASS for slot-specific nets, rails, AGND, test points and selector mapping.
- Keep BUFFER_OUT -> Pole 1 common -> selected slot input. Never fan the buffer output directly to all eight cabinet inputs.
- Four 805 footprints and J_PWR/J_INPUT/J_OUTPUT/J_SEL remain provisional; confirm real connector/switch part numbers and terminal maps before routing.
- PSU board remains out of scope; preserve the ±12 V interface.

## 3. SM57 — new absolute sensitivity and input-level calculation

Added:
- `microphone/SM57_SENSITIVITY_AND_INPUT_LEVEL_BUDGET_R0.1.md`

Results from Shure's -56.0 dBV/Pa (1.6 mV/Pa) open-circuit sensitivity:
- 94 dB SPL -> 1.60 mV RMS at 1 kHz.
- 120 dB SPL -> 31.9 mV RMS.
- 130 dB SPL -> 101 mV RMS.
- 140 dB SPL -> 319 mV RMS.
- With a 310 Ω Thevenin source approximation, 100 kΩ input loading changes level by only -0.027 dB; 10 kΩ gives -0.26 dB.

The earlier on-axis fit remains unchanged:
- 40 Hz–15 kHz, cardioid, 310 Ω actual output impedance.
- Relative on-axis fit RMS 0.4615 dB across 22 in-band digitized points; max absolute residual 0.9635 dB at 9 kHz.
- Peak sections at 5.360 kHz (Q≈1.3335, +7.368 dB isolated) and 10.513 kHz (Q≈3.7553, +4.100 dB isolated); HP pole 129.37 Hz; LP pole 10.00 kHz.
- Fit is mathematical against an approximate digitization of Shure's typical graph, not measured microphone accuracy.
- XSPICE execution, practical active-filter topology, ±12 V op-amp macromodel validation, noise/headroom and tolerance corners remain OPEN.
- Position/axis response remains separate. MIC 1 and MIC 2 remain independent paths on the same future microphone card, with independent downstream position/axis controls.

## 4. Next execution order

1. Re-layout the cabinet daughtercard by functional signal-flow zones; preserve THT service access, local decoupling and 5 mm retention keepout.
2. Resolve actual 805 16P connector mechanics and contact numbering; do not silently substitute a generic 2×8 header.
3. Build/verify complete schematics and pad-to-net mappings for both boards.
4. Freeze real 2P8T selector and harness pinout; then route MAINBOARD and daughtercard with AGND/PWR_0V star strategy and documented THT jumpers for single-sided etch.
5. Run KiCad ERC/DRC on routed boards and mechanical connector coupon checks. Only then create mirrored 1:1 artwork, drill, assembly, BOM and fabrication notes.
6. Continue SM57 practical active-filter synthesis and ngspice validation in parallel. Do not alter the accepted on-axis fit or invent off-axis/position data.

**Release rule:** Neither PCB is routed or fabrication-ready at this restore point.
