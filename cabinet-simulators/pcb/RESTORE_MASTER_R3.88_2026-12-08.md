# RESTORE MASTER R3.88 — 2026-12-08 — 2×4 selector connector

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Latest source commit at checkpoint: `1588612bfd394d6bc5ff6d6462b709082974bb01`
Architecture: MAINBOARD selector/inter-board R0.5
Connector specification: `cabinet-simulators/pcb/MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md`
Workflow: MAINBOARD R0.3 build #51, run ID `48119385713`, head `1588612bfd394d6bc5ff6d6462b709082974bb01`
Status at capture: build #51 in progress; no generated/fully routed/DRC-clean board confirmed. NOT a fabrication release.

## 1. User's latest mechanical preference

Use one 8-contact connector arranged as two physical rows of four. The user prefers the first row to contain all SIM_A outputs (one from each of the four CAB cards) and the second row to contain all SIM_B outputs. This is now the binding layout for J_SEL.

## 2. Selected TME connector candidate

The Anytek KE/KD 2×4 pair was investigated but not selected: its mating KD081050A000G cable plug showed zero TME stock and a 2,100-piece minimum order.

Selected candidate:
- PCB header: Amphenol FCI Quickie **75869-132LF**, 8 positions, 2×4, 2.54 mm, straight THT.
- Cable receptacle: Amphenol FCI Quickie **71600-008LF**, 8 positions, 2×4, 2.54 mm, IDC ribbon cable with cable clamp.
- TME product pages:
  - https://www.tme.eu/en/details/75869-132lf/idc-connectors/amphenol-communications-solutions/
  - https://www.tme.eu/en/details/71600-008lf/idc-connectors/amphenol-communications-solutions/
TME listings showed these as stocked at the time checked (stock is dynamic). Verify cable width, header/receptacle mating, pin-1 keying and physical fit with actual delivered parts before fabrication.

## 3. Physical row mapping — important

Standard IDC 2×4 numbering:
- Row A = odd pins 1,3,5,7 → SLOT1_SIM_A_OUT, SLOT2_SIM_A_OUT, SLOT3_SIM_A_OUT, SLOT4_SIM_A_OUT.
- Row B = even pins 2,4,6,8 → SLOT1_SIM_B_OUT, SLOT2_SIM_B_OUT, SLOT3_SIM_B_OUT, SLOT4_SIM_B_OUT.

The external 1P8T selector throw wiring must follow the exact pad-to-net map in `MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md`, not the previous sequential A/B/A/B map.

## 4. Updated MAINBOARD R0.3 files

- `cabinet-simulators/pcb/MAINBOARD_PAD_NETLIST_R0.3.csv` — J_SEL now has exactly eight pads with the odd/even row mapping above.
- `cabinet-simulators/pcb/generate_mainboard_placement_r03.py` — one J_SEL footprint placed at (120, 86.5), 0°.
- `cabinet-simulators/pcb/validate_mainboard_pad_netlist_r03.py` — validates exact row A and row B mappings and rejects J_SEL_A/J_SEL_B.
- `cabinet-simulators/pcb/footprints/Cabinet_Simulator_Placeholders.pretty/FCI_75869_132LF_2x4_2.54_THT_CANDIDATE.kicad_mod` — provisional THT footprint.
- `.github/workflows/mainboard-kicad.yml` — build triggered on latest selector mapping commit.
- `cabinet-simulators/pcb/MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md` — full connector procurement and pin map.
- `cabinet-simulators/pcb/MAINBOARD_SELECTOR_AND_INTERBOARD_ARCHITECTURE_R0.4_2026-12-08.md` updated in place to R0.5 content.

The footprint is marked CANDIDATE; verify exact manufacturer mechanical drawing, shroud envelope, hole/drill size, pin-1 orientation and cable clearance. Do not treat it as production-validated.

## 5. Electrical architecture — unchanged

- Four physical CAB cards; two independent simulations per card; eight outputs.
- MAINBOARD 1 sends exactly eight outputs to the external 1P8T break-before-make selector.
- Selector common CAB_SELECTED goes directly to MAINBOARD 2.
- MAINBOARD 1 → MAINBOARD 2 harness remains exactly four conductors: +12V, PWR_0V, -12V, AGND.
- AGND remains separate from PWR_0V.
- MAINBOARD 1 has no ninth CAB_SELECTED contact, MIC_OUT, system OUTPUT or duplicated simulation outputs.
- MAINBOARD 2 owns microphones, mic position/axis controls, final output driver and system OUTPUT.

## 6. Preserved hardware constraints

- Four HONGQIWEI 805 16P card slots; retain 3.96 mm contact pitch and 5.04 mm row-spacing model.
- ±12V rails.
- THT parts and socketed DIP ICs only.
- Single-sided F.Cu copper, no vias, no B.Cu tracks/zones.
- Do not change CAB filter circuits, reference levels or approved electrical values.
- No dummy parts and no loose-wire jumper workarounds.
- MAINBOARD target 140 × 170 mm; any enlargement must be reported.
- Do not declare fabrication-ready until the workflow has zero DRC violations, zero unconnected pads, correct connector mating, and complete manufacturing checks.

## 7. Immediate next steps

1. Inspect MAINBOARD workflow run #51 and its logs/artifact.
2. Confirm generator places the new J_SEL footprint and the netlist validator passes the 2×4 mapping.
3. Inspect the generated board, Freerouting log, KiCad DRC report and all unconnected pads.
4. Repair the source and rerun if anything fails; do not commit a failing board as manufacturing-ready.
5. Verify the 75869-132LF / 71600-008LF mating pair and cable physically.
6. Continue MAINBOARD 2 connector matching and final system wiring after MAINBOARD 1 routing passes.
