# ACTIVE RESTORE POINT R3.45 — 2026-12-07

**Baseline commit:** `18e136e8f47e8b5eb4a7942635da8dac1e6c0803`  
**Branch:** `cab-fender-twin-bassman`  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Previous electrical/mechanical authority:** R3.44 and scope authority R3.36.  
**This checkpoint adds native placement CAD and a corrected MAINBOARD pad-level net map. It does not declare either PCB fabrication-ready.**

## 1. Cabinet daughtercard — initial native KiCad placement generated

Files:
- `pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`
- `pcb/CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt`
- `pcb/CAB_FENDER_CARD_R07_PLACEMENT_DRC_R0.1.txt`
- Generator: `pcb/generate_cab_fender_placement.py`
- Physical pin manifest: `pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`

Verified in KiCad 9.0.8 CI:
- 112 footprints present (111 fitted components plus J1 placeholder).
- Provisional outline 120 × 58 mm.
- 0 tracks and 0 vias.
- DRC diagnostic: 112 violations (98 silk overlaps, 14 silk-over-copper), 226 unconnected pads, 0 footprint errors.

Interpretation:
- This is an initial packed placement only. It is not the final functional-zone placement and must not be blindly routed.
- J1 is still a generic 2×8 header placeholder. It is not the HONGQIWEI 805 16P mating interface.
- The 805 16P connector is selected, but its exact edge-pad geometry, contact numbering/orientation, accepted PCB thickness, bevel and plating remain open.
- No schematic, copper routing, jumper list, ERC, fabrication artwork or drill package exists yet.

## 2. Four-slot MAINBOARD — initial native KiCad placement generated

Files:
- `pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`
- `pcb/MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt`
- `pcb/MAINBOARD_4SLOT_PLACEMENT_DRC_R0.1.txt`
- Generator: `pcb/generate_mainboard_placement.py`
- Pad-level net map: `pcb/MAINBOARD_PAD_NETLIST_R0.1.csv`
- Validator: `pcb/validate_mainboard_pad_netlist.py`
- Provisional footprint library: `pcb/footprints/Cabinet_Simulator_Placeholders.pretty/`

Verified in KiCad 9.0.8 CI:
- 20 footprints placed: four 805 socket placeholders, U6 TLE2071AIP, R1, C1–C4, J_PWR, J_INPUT, J_OUTPUT, J_SEL and TP1–TP6.
- Provisional outline 100 × 140 mm.
- 0 tracks and 0 vias.
- DRC diagnostic: 0 geometric DRC violations, 55 unconnected pads, 0 footprint errors.
- Pad-level netlist validator PASS: all four 16-pad slot maps, rails/AGND, six test points, and eight unique slot-specific input/output nets are mapped.
- Selector map PASS: U6 BUFFER_OUT feeds Pole 1 common; Pole 1 throws route to the eight distinct slot inputs; Pole 2 common is OUTPUT; Pole 2 throws route from the eight distinct slot outputs.

Important engineering correction:
- Do NOT fan U6 output directly to all eight cabinet inputs. That would defeat the 2P8T input-selection pole and tie unselected circuits together. The corrected topology is BUFFER_OUT → Pole 1 common → selected slot input.
- The 805 footprint is explicitly provisional: 53 × 8.7 mm body, 3.96 mm pad pitch, provisional 3.96 mm row spacing, no mounting holes. Tail arrangement, row spacing, mounting holes and actual contact numbering still need physical verification.
- J_PWR, J_INPUT, J_OUTPUT and J_SEL are generic THT placeholders, not frozen purchased part footprints.
- No schematic, copper routing, ERC, jumper list or fabrication package exists yet.

## 3. SM57 on-axis model — fit audit corrected

Files:
- `microphone/SM57_ON_AXIS_CHARACTERIZATION_R0.1.md`
- `microphone/SM57_ON_AXIS_DIGITIZED_APPROX_R0.1.csv`
- `microphone/SM57_ON_AXIS_FIT_XSPICE_R0.1.cir`
- `microphone/SM57_TRANSFER_FIT_AUDIT_AND_ANALOG_DERIVATION_R0.1.md`
- `microphone/SM57_ON_AXIS_FIT_ERROR_TABLE_R0.1.csv`

Independent recalculation of the stored four-section complex transfer fit:
- RMS error: 0.46 dB over 40 Hz–15 kHz (22 in-band points).
- Maximum absolute error: 0.96 dB at 9 kHz.
- RMS including the extra 18 kHz point outside the stated response band: 0.73 dB.
- The earlier 0.73 dB statistic must not be quoted as the in-band RMS.

Peaking-section decomposition:
- Peak 1: 5.360 kHz, Q ≈ 1.3335, isolated peak +7.368 dB.
- Peak 2: 10.513 kHz, Q ≈ 3.7553, isolated peak +4.100 dB.
- Input HP pole: 129.37 Hz.
- Final LP pole: 10.00 kHz.

Status:
- Mathematical fit to approximate digitized Shure typical-response graph: PASS.
- XSPICE/ngspice execution: OPEN.
- Physical active-filter implementation, selected op-amp macromodel, noise/headroom, tolerances and listening comparison: OPEN.
- Position/axis response is a separate workstream and is not included in this on-axis fit.

## 4. Mandatory next actions

1. Re-layout the daughtercard by electrical functional zones (Twin LF, Twin upper-band, Bassman LF, Bassman upper-band, power/ground), keeping THT service access and local bypass loops. Do not route the current area-packed placement as final.
2. Resolve and implement the real 805 16P card-edge pad interface from the actual connector sample/drawing. Preserve the selected 805 connector; do not silently revert to a generic 2×8 header.
3. Build the MAINBOARD schematic/PCB from the corrected slot-specific pad netlist. Freeze the 2P8T selector part and harness pinout before routing.
4. Route both boards with explicit AGND/PWR_0V separation and documented THT jumpers wherever single-sided home-etch routing requires crossovers.
5. Run KiCad ERC/DRC after routing, then mechanical fit and connector coupon verification.
6. Only after all release gates pass, generate mirrored 1:1 copper artwork, drill drawings, assembly drawings, BOM and fabrication notes.
7. Continue SM57 physical active-filter synthesis and SPICE validation in parallel; do not change the cabinet card electrical source values/topology.

## 5. Non-negotiable scope

- First matched pair remains Twin + Bassman daughtercard plus four-slot MAINBOARD.
- PSU board remains out of scope; preserve the provisional ±12 V interface.
- MIC 1 and MIC 2 remain two independent paths on the same future microphone-simulation card, each with its own position/axis controls; separate blend/master/monitor module remains Stage 3.
- Do not claim either PCB is routed, DRC-PASS or fabrication-ready at this checkpoint.
