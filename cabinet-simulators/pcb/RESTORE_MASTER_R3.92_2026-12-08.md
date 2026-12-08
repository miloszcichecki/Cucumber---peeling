# RESTORE MASTER R3.92 — 2026-12-08 — U6/R1 DRC correction

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Latest source commit: `3ed0e789024b21ec243fd515cd97863bdf3fda97`
Previous checkpoint: `RESTORE_MASTER_R3.91_2026-12-08.md`
Current MAINBOARD workflow: run #63, ID `48122013238`, source SHA `3ed0e789024b21ec243fd515cd97863bdf3fda97`.
Status at capture: run #63 in progress at Generate/route/DRC; no result artifact yet. NOT a fabrication release.

## User-confirmed J_SEL connector

One 8-contact 2×4 IDC connector:
- PCB header: Amphenol FCI Quickie 75869-132LF, 2×4, 2.54 mm, THT.
- Cable receptacle: Amphenol FCI Quickie 71600-008LF, 2×4, IDC, cable clamp, 1.27 mm ribbon pitch.
- TME pages:
  - https://www.tme.eu/en/details/75869-132lf/idc-connectors/amphenol-communications-solutions/
  - https://www.tme.eu/en/details/71600-008lf/idc-connectors/amphenol-communications-solutions/
- TME catalogue snapshot: 75869-132LF header 313 pcs; 71600-008LF receptacle 430 pcs. Dynamic stock.
- Receptacle accepts 28–30 AWG ribbon cable. J_SEL is audio-signal-only; do not use this thin IDC harness for power distribution.
- Verify cable clamp fit and manual unplug force physically before final mechanical lock.
- Footprint remains CANDIDATE pending physical mating validation.

J_SEL physical row map:
- Lower row, pins 1/3/5/7 = SIM_A from Slots 1/2/3/4.
- Upper row, pins 2/4/6/8 = SIM_B from Slots 1/2/3/4.
- Exact pad mapping is in `MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md`.

## Binding electrical topology

- Four physical CAB cards; two independent simulations per card; eight outputs.
- MAINBOARD 1 sends exactly eight outputs to the external mechanical 1P8T break-before-make selector.
- External selector common CAB_SELECTED goes directly to MAINBOARD 2; no ninth J_SEL pin and no CAB_SELECTED on MAINBOARD 1.
- MAINBOARD 1 contains no J_MIC_IN, J_MIC_OUT or J_OUTPUT.
- MAINBOARD 2 owns microphones, microphone selection/position/axis manipulation, final output driver and system OUTPUT.
- MAINBOARD 1 → MAINBOARD 2 harness remains exactly +12V, PWR_0V, -12V, AGND. AGND is separate from PWR_0V.

## Current source state

- `MAINBOARD_PAD_NETLIST_R0.3.csv`: five-column valid CSV; J_SEL odd/even row mapping.
- `validate_mainboard_pad_netlist_r03.py`: strict CSV schema, duplicate Ref/Pad rejection, exact J_SEL mapping and prohibited legacy connector/net checks.
- `generate_mainboard_placement_r03.py`: generates 34 footprints on a 140 × 170 mm outline.
- `route_mainboard_known_nets_r03.py`: only local U6 unity-follower feedback and U7 SENSE feedback links are fixed. U6 feedback now routes ABOVE the DIP body.
- `route_mainboard_slot_distribution_r03.py`: validates +12V, -12V, PWR_0V and AGND endpoints; no fixed long bus copper.
- `route_mainboard_freerouting_r03.py`: all remaining nets routed on F.Cu, no vias.
- `validate_mainboard_drc_r03.py`: requires zero DRC violations, zero unconnected pads/open pairs, and zero footprint errors.
- `.github/workflows/mainboard-kicad.yml`: latest pipeline compiles and runs the above checks.

## First full R0.3 route result — run #61

Artifact from run #61 (diagnostic candidate only): artifact ID `16196150556`, name `mainboard-dual-input-r03`.
- Generator passed: 34 footprints, 151 manifest rows, 27 nets.
- Netlist validator passed all input, line receiver, CAB fanout, eight selector outputs and four-wire inter-board assertions.
- F.Cu autorouter imported 479 tracks, 0 vias, 0 non-F.Cu tracks.
- Single-sided validator passed.
- KiCad DRC: 2 violations, 1 unconnected pad pair, 0 footprint errors. Do not fabricate this artifact.

Exact DRC findings:
1. `shorting_items`: INST_OUT feedback track at (23.195, 36.730) mm shorts to R1 pad 2 AGND at (23.080, 40.000) mm.
2. `solder_mask_bridge`: same INST_OUT track and R1.2 AGND pad.
3. One unconnected AGND pair: J_INST_IN.2 at (13.905, 32.000) mm to R1.2 at (23.080, 40.000) mm.

Root cause: the U6 feedback loop had been routed below the DIP, and its left vertical escape passed through the R1.2 AGND pad. The same obstruction prevented the autorouter from connecting the J_INST_IN AGND pad to R1.

## Corrective source change

Commit `f6867f3296abcfeaac67b7e58fa44fbe4f35b9c9`:
- Move the U6 feedback loop to the upper side of the DIP body.
- This keeps the feedback trace clear of R1.2 and opens the lower AGND corridor.
- No component value, signal topology, or amplifier configuration changed.

Commit `3ed0e789024b21ec243fd515cd97863bdf3fda97`:
- Strengthen DRC gate to require the KiCad summary `Found 0 Footprint errors` as well as zero DRC violations and zero unconnected pads.

Run #63 is testing these changes. Run #62 was cancelled by the newer push.

## Immediate next actions

1. Inspect run #63 and download its artifact.
2. Confirm the U6 feedback route no longer overlaps R1.2 and the J_INST_IN.2 → R1.2 AGND pair is connected.
3. Require zero DRC violations, zero unconnected pads/open pairs, zero footprint errors.
4. Confirm F.Cu-only copper: no vias, no B.Cu tracks/zones.
5. If any errors remain, inspect exact DRC coordinates and fix source; do not add wire jumpers.
6. If clean, review the native board and connector clearances, then prepare mirrored 1:1 F.Cu thermotransfer artwork and drill data.
7. Validate J_PWR_OUT four-position mating connector separately; current MC 1.5 footprint remains provisional.
8. Keep CAB-FENDER and SM57 work separate from MAINBOARD routing.

## Preserved constraints

- MAINBOARD target 140 × 170 mm; any enlargement must be reported before adoption.
- Four HONGQIWEI 805 16P slots; preserve 3.96 mm contact pitch and 5.04 mm row spacing.
- ±12V rails; AGND separate from PWR_0V.
- THT parts and socketed DIP ICs only.
- Single-sided F.Cu only; no vias, no B.Cu tracks/zones.
- No loose-wire jumpers as a substitute for routing.
- Do not change approved CAB filter circuits, reference levels or component values.
- No dummy parts.
- No fabrication release before complete zero-DRC/zero-unconnected and mechanical/manufacturing validation.
