# RESTORE MASTER R3.89 — 2026-12-08 — corrected FCI 2×4 footprint

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Latest source commit at checkpoint: `feb9b3605d4bfa8127018b36eb707ba713faa0ef`
Selector connector spec: `cabinet-simulators/pcb/MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md`
Workflow: MAINBOARD R0.3 build #53, run ID `48119731163`, head `feb9b3605d4bfa8127018b36eb707ba713faa0ef`
Status at capture: build #53 running; no routed/DRC-clean board confirmed. NOT a fabrication release.

## Latest connector choice

One 2×4 IDC connector J_SEL, replacing the two separate 4-position plugs.

TME-available candidate pair:
- PCB header: Amphenol FCI Quickie 75869-132LF, 8 pins, 2×4, 2.54 mm, straight THT.
- Cable receptacle: Amphenol FCI Quickie 71600-008LF, 8 pins, 2×4, 2.54 mm, IDC ribbon cable with cable clamp.
- TME stock observed during research: header 197 pcs, cable receptacle 700 pcs; stock is dynamic.
- Product pages:
  - https://www.tme.eu/en/details/75869-132lf/idc-connectors/amphenol-communications-solutions/
  - https://www.tme.eu/en/details/71600-008lf/idc-connectors/amphenol-communications-solutions/

The alternative Anytek KE081151A000G/KD081050A000G was not selected because the mating KD plug showed zero TME stock and MOQ 2,100 pcs.

## Physical pin rows and net map

Amphenol's standard 2×4 pin numbering:
- Row A (physical lower row in selected 0° footprint; odd pins 1,3,5,7) = SIM_A from Slots 1,2,3,4.
- Row B (physical upper row; even pins 2,4,6,8) = SIM_B from Slots 1,2,3,4.

Pad map:
- J_SEL.1 = SLOT1_SIM_A_OUT
- J_SEL.3 = SLOT2_SIM_A_OUT
- J_SEL.5 = SLOT3_SIM_A_OUT
- J_SEL.7 = SLOT4_SIM_A_OUT
- J_SEL.2 = SLOT1_SIM_B_OUT
- J_SEL.4 = SLOT2_SIM_B_OUT
- J_SEL.6 = SLOT3_SIM_B_OUT
- J_SEL.8 = SLOT4_SIM_B_OUT

Pin 1 is the lower-left pad in the selected footprint orientation and is square. The connector/cable orientation must be checked against the delivered parts; use the exact table above for selector wiring.

## Corrected footprint

`cabinet-simulators/pcb/footprints/Cabinet_Simulator_Placeholders.pretty/FCI_75869_132LF_2x4_2.54_THT_CANDIDATE.kicad_mod`

Footprint geometry was corrected using the TME-hosted Amphenol 75869 drawing:
- 2.54 mm × 2.54 mm 2×4 hole grid;
- recommended drill Ø1.02 ±0.08 mm;
- 17.37 × 9.2 mm nominal body envelope for 2×4;
- pad 1 square, pin numbering follows the manufacturer drawing.
Still CANDIDATE: verify all mechanical details and actual mating against delivered parts before fabrication.

## Updated MAINBOARD files

- `cabinet-simulators/pcb/MAINBOARD_PAD_NETLIST_R0.3.csv` — eight J_SEL pads, odd/even row mapping.
- `cabinet-simulators/pcb/generate_mainboard_placement_r03.py` — one J_SEL at (120,86.5), 0°.
- `cabinet-simulators/pcb/validate_mainboard_pad_netlist_r03.py` — asserts exact row A/B mappings and no split connectors.
- `.github/workflows/mainboard-kicad.yml` — build #53 uses latest connector/footprint code.
- `cabinet-simulators/pcb/MAINBOARD_SELECTOR_AND_INTERBOARD_ARCHITECTURE_R0.4_2026-12-08.md` — current contents are architecture R0.5.
- `cabinet-simulators/pcb/MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md` — procurement and pin map.

## Electrical topology unchanged

- Four CAB cards, two independent simulations each, eight outputs.
- MAINBOARD 1 sends exactly eight outputs to the external 1P8T break-before-make selector.
- External selector common CAB_SELECTED goes directly to MAINBOARD 2.
- MAINBOARD 1 → MAINBOARD 2 harness remains exactly +12V, PWR_0V, -12V, AGND.
- AGND remains separate from PWR_0V.
- MAINBOARD 1 has no ninth CAB_SELECTED contact, MIC_OUT, system OUTPUT or duplicated simulation outputs.
- MAINBOARD 2 owns microphones, mic manipulation, final output driver and system OUTPUT.

## Preserved constraints

- Four HONGQIWEI 805 16P card slots; retain 3.96 mm contact pitch and 5.04 mm row-spacing model.
- ±12V rails; THT components and socketed DIP ICs.
- Single-sided F.Cu only, no vias, no B.Cu tracks/zones.
- Do not change CAB filter circuits, reference levels or approved electrical values.
- No dummy parts and no loose-wire jumper workarounds.
- MAINBOARD target 140 × 170 mm; any enlargement must be reported.
- Do not release for fabrication before zero DRC violations, zero unconnected pads, correct connector mating and full manufacturing checks.

## Next actions

1. Inspect build #53 and download the artifact if produced.
2. Confirm generator/validator passes and inspect routed board, Freerouting log, DRC and all unconnected pads.
3. Repair source and rerun if anything fails.
4. Verify 75869-132LF / 71600-008LF and cable fit physically.
5. Continue matching MAINBOARD 2 connector and final wiring.
