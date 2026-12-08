# RESTORE MASTER R3.90 — 2026-12-08 — selector architecture audit

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Latest branch commit at checkpoint: `723ec75b47ead4c2448a80157a0163dc18b308e6`
Mainboard source validation commit: `8eff2ff0f39914ab29c7f100ba77cec0adca7e29`
Selector connector spec: `cabinet-simulators/pcb/MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md`
Architecture authority: `cabinet-simulators/pcb/MAINBOARD_SELECTOR_AND_INTERBOARD_ARCHITECTURE_R0.4_2026-12-08.md` (contents are R0.5)
Current MAINBOARD workflow: run #54, ID `48120668321`, source SHA `8eff2ff0f39914ab29c7f100ba77cec0adca7e29`.
Status at checkpoint: workflow #54 is in progress at Generate/route/DRC; no artifact or generated PCB confirmed. NOT a fabrication release.

## User-confirmed selector connector

Use one 8-contact, 2-row × 4-position IDC connector J_SEL, not two separate 4-position connectors.

TME candidate pair:
- PCB header: Amphenol FCI Quickie 75869-132LF, 8 pins, 2×4, 2.54 mm, straight THT.
- Cable receptacle: Amphenol FCI Quickie 71600-008LF, 8 pins, 2×4, 2.54 mm, IDC, with cable clamp.
- TME product pages:
  - https://www.tme.eu/en/details/75869-132lf/idc-connectors/amphenol-communications-solutions/
  - https://www.tme.eu/en/details/71600-008lf/idc-connectors/amphenol-communications-solutions/
- Current TME search snapshot: header 313 pcs in stock, approx. USD 0.92 net at qty 1; receptacle appears in the TME 2×4 catalogue with stock (catalogue listing); live stock/prices can change.
- IDC receptacle uses 1.27 mm ribbon cable pitch. Verify cable gauge/width and clamp with actual selected cable.

Manufacturer drawing basis:
- 2.54 mm × 2.54 mm 2×4 pin grid.
- Recommended drill Ø1.02 ±0.08 mm.
- Nominal body envelope approx. 17.37 × 9.2 mm for 2×4.
- Pin 1 square; selected footprint has pin 1 lower-left in component-side view at 0°.
- Footprint remains CANDIDATE pending physical mating and mechanical clearance validation.

## Binding J_SEL physical row map

- Physical lower row / odd pads 1,3,5,7 = SIM_A from Slots 1,2,3,4.
- Physical upper row / even pads 2,4,6,8 = SIM_B from Slots 1,2,3,4.

Pad mapping:
- J_SEL.1 = SLOT1_SIM_A_OUT
- J_SEL.3 = SLOT2_SIM_A_OUT
- J_SEL.5 = SLOT3_SIM_A_OUT
- J_SEL.7 = SLOT4_SIM_A_OUT
- J_SEL.2 = SLOT1_SIM_B_OUT
- J_SEL.4 = SLOT2_SIM_B_OUT
- J_SEL.6 = SLOT3_SIM_B_OUT
- J_SEL.8 = SLOT4_SIM_B_OUT

Wire the external 1P8T selector throws according to this exact pad map.

## Binding electrical topology — do not revert

- Four physical CAB cards; two independent simulations per card; eight outputs.
- MAINBOARD 1 sends exactly eight independent outputs to external mechanical 1P8T break-before-make selector.
- External selector common CAB_SELECTED goes directly to MAINBOARD 2; it never enters MAINBOARD 1 and there is no ninth contact.
- MAINBOARD 1 has no J_MIC_IN, J_MIC_OUT or J_OUTPUT.
- MAINBOARD 2 owns microphone modules, selection/position/axis manipulation, final output driver and system OUTPUT.
- MAINBOARD 1 → MAINBOARD 2 carries exactly four conductors on J_PWR_OUT: +12V, PWR_0V, -12V, AGND.
- AGND remains distinct from PWR_0V.
- MAINBOARD 1 receives no audio return from MAINBOARD 2.

## Current MAINBOARD R0.3 files

- `MAINBOARD_PAD_NETLIST_R0.3.csv` — eight J_SEL pads, odd/even physical row mapping.
- `generate_mainboard_placement_r03.py` — one J_SEL footprint, no split selector plugs.
- `validate_mainboard_pad_netlist_r03.py` — now rejects duplicate Ref/Pad rows, enforces exact row mapping, exactly eight unique selector outputs, rejects J_SEL_A/J_SEL_B, J_MIC_IN and CAB_SELECTED on MAINBOARD 1.
- `route_mainboard_known_nets_r03.py`
- `route_mainboard_slot_distribution_r03.py`
- `route_mainboard_freerouting_r03.py`
- `validate_mainboard_drc_r03.py`
- `validate_card_edge_mating_r03.py`
- `validate_single_sided_boards.py`
- `.github/workflows/mainboard-kicad.yml`

## Documentation corrections completed

- `MAINBOARD_DUAL_INPUT_ARCHITECTURE_R0.3_2026-12-08.md`: section 5 now uses the R0.5 selector/inter-board boundary, not the old ninth pin/J_MIC_IN.
- `MAINBOARD_SIGNAL_CHAIN_AND_CONNECTOR_DECISION_R0.2_2026-12-08.md`: explicitly marked historical for selector/inter-board mapping; corrected J_SEL to 2×4 and J_PWR_OUT to four pins; removed acceptance of loose-wire jumpers.
- `MAINBOARD_1_TO_MAINBOARD_2_INTERFACE_R0.2.md`: four-wire inter-board interface, CAB_SELECTED direct from external selector to MAINBOARD 2.
- `MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md`: procurement and exact physical pin mapping.
- `MAINBOARD_SELECTOR_AND_INTERBOARD_ARCHITECTURE_R0.4_2026-12-08.md`: contents are architecture R0.5.

## Audit notes / open risks

1. Build #53 was cancelled by the subsequent MAINBOARD workflow run; it produced no artifact.
2. Build #54 is the current validation run. At capture, job is still executing Generate/route/DRC. Wait for completion and inspect the generated artifact/DRC/logs.
3. No current R0.3 generated board or DRC report is present in the repository listing. Older R0.1/R0.2 boards and DRC reports are historical diagnostics, not substitutes.
4. Prior R0.2 DRC had crossing/short and unconnected-pad issues; no wire-jumper schedule is accepted as a fix.
5. The R0.3 routing scripts include fixed-coordinate local copper and four slot distribution buses. Inspect the final KiCad DRC for tracks_crossing, shorting_items, unconnected pads, copper-to-edge and footprint errors. Do not trust autorouter exit code alone.
6. Confirm generated footprint J_SEL has exact 2×4 pin geometry, orientation, pin-1 marking and no overlap with cable clamp/rack structure.
7. Validate J_PWR_OUT 4P connector mechanical mating separately; its MC 1.5 footprint remains a provisional candidate.
8. Keep the 140 × 170 mm MAINBOARD target unless a dimensional increase is explicitly presented for approval.

## Preserved project constraints

- Four HONGQIWEI 805 16P card slots; retain 3.96 mm contact pitch and 5.04 mm row-spacing model.
- ±12V rails; AGND separate from PWR_0V.
- THT parts and socketed DIP ICs only.
- Single-sided F.Cu copper only; no vias and no B.Cu tracks/zones.
- No loose-wire jumpers as a substitute for routing.
- Do not change approved CAB filter circuits, reference levels or component values.
- No dummy parts.
- Do not mark any PCB fabrication-ready until zero DRC violations, zero unconnected pads, verified connector mating, and full manufacturing checks are complete.

## Next actions

1. Monitor MAINBOARD run #54 and fetch artifact when available.
2. Inspect native KiCad board, DRC report, Freerouting log and report.
3. If any DRC errors or unconnected pads remain, correct the source and rerun.
4. Only after MAINBOARD passes, continue the MAINBOARD 2 connector and final system harness.
5. Continue CAB-FENDER card/SM57 work as a separate stream; do not mix it into MAINBOARD routing.
