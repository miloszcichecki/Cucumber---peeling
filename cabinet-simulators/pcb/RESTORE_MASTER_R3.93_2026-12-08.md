# RESTORE MASTER R3.93 — 2026-12-08 — MAINBOARD R0.3 DRC-clean candidate and export package

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Latest branch commit at checkpoint: `5855bcc1312414f6e6cd3160f9642acd9a4394b1`
Previous checkpoint: `RESTORE_MASTER_R3.92_2026-12-08.md`
MAINBOARD routing workflow: run #63, ID `48122013238`, source SHA `3ed0e789024b21ec243fd515cd97863bdf3fda97`, conclusion SUCCESS.
Export workflow: run #1, ID `48122673240`, source SHA `7fe1b79a49b8c6a7b1b2965b82c617b2fd080ace`, conclusion SUCCESS.
Export artifact ID: `16196735389`, name `mainboard-r03-fabrication-and-toner-transfer`.
Status: electrical DRC-clean candidate, single-sided F.Cu verified, manufacturing/mechanical release still OPEN.

## User-confirmed J_SEL connector

One 8-contact 2×4 IDC connector:
- PCB header: Amphenol FCI Quickie 75869-132LF, 2×4, 2.54 mm, THT.
- Cable receptacle: Amphenol FCI Quickie 71600-008LF, 2×4, IDC, cable clamp, 1.27 mm ribbon pitch.
- TME pages:
  - https://www.tme.eu/en/details/75869-132lf/idc-connectors/amphenol-communications-solutions/
  - https://www.tme.eu/en/details/71600-008lf/idc-connectors/amphenol-communications-solutions/
- TME snapshot at research time: header 313 pcs, receptacle 430 pcs. Dynamic stock.
- Receptacle accepts 28–30 AWG ribbon cable; J_SEL is audio-signal-only, not the power harness.
- Physical unplug force, cable clamp and clearance still require a real-part check.
- Footprint remains CANDIDATE.

J_SEL row assignment:
- Lower physical row, pins 1/3/5/7 = SIM_A from Slots 1/2/3/4.
- Upper physical row, pins 2/4/6/8 = SIM_B from Slots 1/2/3/4.
- Exact mapping is in `MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md`.

## Binding electrical topology

- Four physical CAB cards; two independent simulations per card; eight outputs.
- MAINBOARD 1 sends exactly eight outputs to the external mechanical 1P8T break-before-make selector.
- External selector common CAB_SELECTED goes directly to MAINBOARD 2; no ninth J_SEL pin and no CAB_SELECTED on MAINBOARD 1.
- MAINBOARD 1 has no J_MIC_IN, J_MIC_OUT or J_OUTPUT.
- MAINBOARD 2 owns microphones, microphone selection/position/axis manipulation, final output driver and system OUTPUT.
- MAINBOARD 1 → MAINBOARD 2 carries exactly +12V, PWR_0V, -12V, AGND. AGND is separate from PWR_0V.

## MAINBOARD R0.3 source files and routing

- `MAINBOARD_PAD_NETLIST_R0.3.csv`: valid five-column CSV, 151 pad rows; J_SEL exact odd/even 2×4 mapping.
- `generate_mainboard_placement_r03.py`: 34 footprints on 140 × 170 mm candidate outline.
- `route_mainboard_known_nets_r03.py`: local U6 feedback and U7 SENSE feedback only. U6 feedback routes above the DIP, clear of R1.2 AGND.
- `route_mainboard_slot_distribution_r03.py`: validates +12V, -12V, PWR_0V and AGND pad/testpoint assignments; emits no fixed long bus copper.
- `route_mainboard_freerouting_r03.py`: routes remaining nets on F.Cu only.
- `validate_mainboard_pad_netlist_r03.py`: strict CSV schema, duplicate-pad and architecture checks.
- `validate_mainboard_drc_r03.py`: zero DRC violations, zero unconnected pads, zero footprint errors.
- `validate_card_edge_mating_r03.py`: verifies CAB card slot/finger mapping.
- `export_mainboard_r03.sh` and `.github/workflows/mainboard-export-r03.yml`: DRC-gated Gerber, Excellon and mirrored 1:1 SVG exports.

## DRC-clean build #63 — verified

Committed native board:
`cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.3.kicad_pcb`

Committed report:
`cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_DRC_R0.3.txt`

DRC report:
- 0 DRC violations.
- 0 unconnected pads.
- 0 footprint errors.

Router:
- 763 imported F.Cu tracks.
- 0 vias.
- 0 non-F.Cu tracks.
- Freerouting exit code 0; final route log reports 0 unrouted items and 0 violations.
- KiCad single-sided validator passed.
- Card-edge mating validator passed.

Root cause of prior DRC issue: U6 feedback escape had been routed below DIP and passed through R1.2 AGND pad. The route was moved above the DIP. This fixed the short, solder-mask bridge and AGND open pair without changing component values or electrical topology.

## Export package — verified

Committed export folder:
`cabinet-simulators/pcb/MAINBOARD_R0.3_EXPORTS/`

Contains:
- `MAINBOARD_R0.3_F_Cu_MIRRORED_1TO1.svg` — already mirrored, exact board-outline page size for toner transfer.
- `MAINBOARD_R0.3_F_Cu_VIEW_1TO1.svg` — non-mirrored visual counterpart.
- `GERBER/MAINBOARD_4SLOT_PLACEMENT_R0.3-F_Cu.gtl` — standard unmirrored F.Cu Gerber.
- `GERBER/MAINBOARD_4SLOT_PLACEMENT_R0.3-Edge_Cuts.gm1` — board outline.
- `DRILL/*-PTH.drl` — plated through-hole Excellon drill.
- `DRILL/*-NPTH.drl` — empty NPTH file (no non-plated holes currently defined).
- Drill map PDFs.
- `PRINT_AND_FABRICATION_NOTES.txt`.

A user-facing combined package was also assembled at `/mnt/data/mainboard-r03-complete-candidate.zip`; it includes native KiCad PCB, DRC report, placement report, Freerouting log, Gerbers, drill data, mirrored SVG, non-mirrored SVG, and a mirrored 1:1 PDF generated from the exact SVG. PDF page size verified at 396.936 × 481.968 pt, equivalent to approximately 140.03 × 170.03 mm.

Toner transfer:
- Use the mirrored SVG or mirrored 1:1 PDF.
- Do not mirror again.
- Print at 100% / Actual Size; disable Fit to Page/Shrink.
- Verify printed outline measures approximately 140 × 170 mm.

## Open mechanical/manufacturing items — NOT production release

1. Board outline currently has no rack mounting-hole pattern. Rack mounting-hole positions must be agreed before production.
2. J_SEL FCI Quickie 2×4 footprint remains candidate pending physical header/receptacle mating, pin-1 orientation and cable-clamp/hand-release check.
3. J_PWR_OUT 4-position MC 1.5 footprint remains candidate; its mating plug and tool-free disconnect behaviour are not yet confirmed.
4. Four HONGQIWEI 805 edge connector finger lengths, thickness, pad plating/tinning and physical spring contact pressure still require physical validation.
5. The 140 × 170 mm board outline is a candidate envelope; check against rack chassis, rear panel connectors, cable bend radius and 2U assembly clearance.
6. Analog signal integrity/noise performance still needs bench verification after a physical board is made; zero DRC does not prove analog performance.
7. Do not treat the Gerber/Excellon files as a final production release until all mechanical checks above are closed.

## Preserved constraints

- MAINBOARD target 140 × 170 mm; any enlargement must be reported before adoption.
- Four HONGQIWEI 805 16P card slots; preserve 3.96 mm contact pitch and 5.04 mm row spacing.
- ±12V rails; AGND separate from PWR_0V.
- THT parts and socketed DIP ICs only.
- Single-sided F.Cu only; no vias, no B.Cu tracks/zones.
- No loose-wire jumpers as a substitute for routing.
- Do not change approved CAB filter circuits, reference levels or component values.
- No dummy parts.
