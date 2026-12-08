# RESTORE MASTER R3.91 — 2026-12-08 — MAINBOARD routing cleanup

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Latest source commit: `af0afb95d696b2b56e86157e9e512cda8993cc15`
Previous checkpoint: `RESTORE_MASTER_R3.90_2026-12-08.md`
Current MAINBOARD workflow: run #61, ID `48121463767`, source SHA `af0afb95d696b2b56e86157e9e512cda8993cc15`.
Status at checkpoint: run #61 queued; run #60 pending; run #59 cancelled by newer push. No new R0.3 board/DRC artifact confirmed. NOT a fabrication release.

## User-confirmed connector and pinout

One 8-contact 2×4 IDC connector J_SEL:
- PCB header Amphenol FCI Quickie 75869-132LF, 2×4, 2.54 mm, THT.
- Cable receptacle Amphenol FCI Quickie 71600-008LF, 2×4, IDC, cable clamp, 1.27 mm ribbon pitch.
- TME product pages:
  - https://www.tme.eu/en/details/75869-132lf/idc-connectors/amphenol-communications-solutions/
  - https://www.tme.eu/en/details/71600-008lf/idc-connectors/amphenol-communications-solutions/
- TME listing observed header 313 pcs in stock; receptacle appears in the 2×4 catalogue. Live stock and prices change.
- Footprint is candidate and follows manufacturer's 2.54 mm 2×4 grid, Ø1.02 ±0.08 mm recommended drill and nominal 17.37 ×9.2 mm housing envelope. Physical mating/orientation still needs verification.

Physical row assignment:
- Lower row, odd pins 1/3/5/7: SIM_A from Slots 1/2/3/4.
- Upper row, even pins 2/4/6/8: SIM_B from Slots 1/2/3/4.
- J_SEL.1 = SLOT1_SIM_A_OUT
- J_SEL.3 = SLOT2_SIM_A_OUT
- J_SEL.5 = SLOT3_SIM_A_OUT
- J_SEL.7 = SLOT4_SIM_A_OUT
- J_SEL.2 = SLOT1_SIM_B_OUT
- J_SEL.4 = SLOT2_SIM_B_OUT
- J_SEL.6 = SLOT3_SIM_B_OUT
- J_SEL.8 = SLOT4_SIM_B_OUT

## Binding MAINBOARD topology

- Four physical CAB cards, two independent simulations each, eight distinct outputs.
- MAINBOARD 1 sends exactly eight outputs to the external mechanical 1P8T break-before-make selector.
- Selector common CAB_SELECTED goes directly to MAINBOARD 2; no ninth J_SEL pin and no CAB_SELECTED on MAINBOARD 1.
- MAINBOARD 1 contains no J_MIC_IN, J_MIC_OUT or J_OUTPUT.
- MAINBOARD 2 contains microphone selection/manipulation and final output driver.
- MAINBOARD 1 → MAINBOARD 2 harness: exactly +12V, PWR_0V, -12V, AGND. AGND is distinct from PWR_0V.

## MAINBOARD R0.3 source files updated

- `MAINBOARD_PAD_NETLIST_R0.3.csv`: corrected J_SEL pin order; all rows are now five-column CSV (previous J_SEL descriptions had unquoted commas; corrected).
- `validate_mainboard_pad_netlist_r03.py`: checks CSV schema, required fields, duplicate Ref/Pad rows, exact J_SEL row grouping, exactly eight unique outputs, and forbidden old refs/nets.
- `generate_mainboard_placement_r03.py`: one J_SEL footprint, no split selector connectors.
- `route_mainboard_known_nets_r03.py`: now adds only local U6 unity-follower and U7 SENSE feedback links. Removed long fixed routes for J_MODE, MODE_SELECTED, PWR_0V, +12V and other rails.
- `route_mainboard_slot_distribution_r03.py`: no longer draws hard-coded supply/ground bus copper. It validates +12V, -12V, PWR_0V and AGND pad/testpoint assignments and leaves all long distribution to the F.Cu autorouter. It allows only the expected local feedback tracks before the autorouter.
- `route_mainboard_freerouting_r03.py`: still responsible for the complete remaining single-sided F.Cu routing.
- `validate_mainboard_drc_r03.py`: strict zero DRC and zero unconnected-pad gate.
- `validate_card_edge_mating_r03.py`: validates the four 805 card interfaces.
- `.github/workflows/mainboard-kicad.yml`: latest workflow source uses strict validator and routing cleanup.

## Why the routing strategy changed

Historical R0.2 DRC had fixed-route crossings/shorts involving +12V, PWR_0V, AGND and MODE_SELECTED. R0.3 inherited a manual bus-feed approach with fixed horizontal/vertical bus corridors, which risked recreating the same crossing topology. Those hand-drawn long buses have now been removed. Only local analog feedback links remain fixed; all long signal/power/ground nets are left to Freerouting on F.Cu. No via, B.Cu or loose-wire jumper is permitted.

## Actual workflow results

- Build #56, run ID `48120932605`, failed before board generation because the new CSV validator accessed DictReader.fieldnames after the file had been closed. The log identified the exact Python exception: `ValueError: I/O operation on closed file`.
- Fixed by reading fieldnames and all rows inside the `with open(...)` block.
- Build #59 was cancelled by the subsequent push.
- Build #60 was pending at capture.
- Build #61 is queued at capture and points at the latest routing cleanup source SHA `af0afb95...`.
- No artifact from the failed build was produced. Do not treat older R0.1/R0.2 boards as R0.3 deliverables.

## Next steps

1. Wait for MAINBOARD run #61 (or later run on a newer SHA) to complete.
2. If the CSV validator passes, inspect placement and Freerouting; verify no vias/non-F.Cu copper.
3. Inspect DRC report, unconnected pad count and all crossing/short violations.
4. If any errors remain, inspect native KiCad board and fix the source—not by adding loose-wire jumpers.
5. Confirm the 2×4 IDC footprint and cable clamp against actual purchased parts.
6. Confirm J_PWR_OUT four-position connector mating separately; MC 1.5 footprint remains a provisional candidate.
7. Only release the MAINBOARD files for thermotransfer after zero DRC violations, zero unconnected pads, validated connector mating, and full board outline/holes/clearance checks.

## Preserved constraints

- MAINBOARD target 140 × 170 mm; report any proposed enlargement before adoption.
- Four HONGQIWEI 805 16P slots; preserve 3.96 mm contact pitch and 5.04 mm row spacing.
- ±12V rails; AGND separate from PWR_0V.
- THT parts and socketed DIP ICs only.
- Single-sided F.Cu only; no vias, no B.Cu tracks/zones.
- No loose-wire jumpers as a substitute for routing.
- Do not change approved CAB filter circuits, reference levels or component values.
- No dummy parts.
