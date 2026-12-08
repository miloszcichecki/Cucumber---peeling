# MAINBOARD CAB selector connector — 2×4 IDC R0.5
Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Status: selected TME-available candidate pair; footprint is still a candidate pending exact drawing/physical mating validation.

## Connector selection

Use one 8-contact, 2-row × 4-position IDC connector instead of two separate 4-position plugs.

- PCB header: **Amphenol FCI Quickie 75869-132LF** — 8 positions, 2×4, 2.54 mm, straight THT, gold-plated contacts. TME page: https://www.tme.eu/en/details/75869-132lf/idc-connectors/amphenol-communications-solutions/
- Cable receptacle: **Amphenol FCI Quickie 71600-008LF** — 8 positions, 2×4, 2.54 mm, IDC ribbon-cable termination, with cable clamp. TME page: https://www.tme.eu/en/details/71600-008lf/idc-connectors/amphenol-communications-solutions/

TME's current catalogue search showed the header 75869-132LF at 313 pcs in stock and the matching 71600-008LF cable receptacle at 430 pcs in stock. Stock and prices are live and can change. Both are standard catalogue parts, individually orderable. The 71600-008LF uses 1.27 mm ribbon-cable pitch and includes a cable clamp. The 2×4 IDC arrangement provides a single keyed/organized cable interface and is materially simpler than separate 4-way terminal plugs. The 71600-008LF receptacle is specified for 28–30 AWG ribbon cable; this J_SEL harness carries only low-current audio signals and is not the MAINBOARD power harness. Confirm cable width/gauge and clamp fit with the selected cable before assembly. The header's specified retention is firm enough that unplugging should be tested by gripping the connector body, not pulling the ribbon conductors; the actual hand-release feel must be checked before locking the mechanical choice.

The previously investigated Anytek KE081151A000G + KD081050A000G 2×4 terminal-block pair is not selected: although the PCB-side part appears in TME stock, the mating cable plug showed zero stock and a very high minimum order quantity. Do not design around an unavailable mating half.

## Physical row and electrical map

Use the standard Amphenol Quickie 2×4 IDC pin numbering. In the 75869 drawing, pin 1 is the lower-left pad when viewed from the component side in the selected 0° footprint orientation. The odd-numbered row is therefore the physical lower row (Row A); the even-numbered row is the upper row (Row B). The square pad marks pin 1:

| Physical row | IDC pins | Signal assignment |
|---|---|---|
| Row A — first row | 1, 3, 5, 7 | Slot 1 SIM_A, Slot 2 SIM_A, Slot 3 SIM_A, Slot 4 SIM_A |
| Row B — second row | 2, 4, 6, 8 | Slot 1 SIM_B, Slot 2 SIM_B, Slot 3 SIM_B, Slot 4 SIM_B |

Equivalent pad-to-net map:
- J_SEL.1 = SLOT1_SIM_A_OUT
- J_SEL.3 = SLOT2_SIM_A_OUT
- J_SEL.5 = SLOT3_SIM_A_OUT
- J_SEL.7 = SLOT4_SIM_A_OUT
- J_SEL.2 = SLOT1_SIM_B_OUT
- J_SEL.4 = SLOT2_SIM_B_OUT
- J_SEL.6 = SLOT3_SIM_B_OUT
- J_SEL.8 = SLOT4_SIM_B_OUT

This deliberately groups all SIM_A outputs in one physical row and all SIM_B outputs in the other. The 1P8T selector throw wiring must follow the pad-to-net map above, not the previous sequential A/B/A/B ordering.

## Signal topology — unchanged

- MAINBOARD 1 sends exactly eight independent CAB simulation outputs to the external mechanical 1P8T selector.
- The external selector common CAB_SELECTED goes directly to MAINBOARD 2.
- MAINBOARD 1 → MAINBOARD 2 inter-board harness remains exactly four conductors: +12V, PWR_0V, -12V, AGND.
- AGND remains separate from PWR_0V.
- No ninth selector contact, CAB_SELECTED conductor, MIC_OUT or system OUTPUT is added to MAINBOARD 1.

## PCB footprint status

Footprint file:
`cabinet-simulators/pcb/footprints/Cabinet_Simulator_Placeholders.pretty/FCI_75869_132LF_2x4_2.54_THT_CANDIDATE.kicad_mod`

It is explicitly marked CANDIDATE. The current geometry follows the Amphenol 75869 drawing: 2.54 mm grid, recommended drill Ø1.02 ±0.08 mm, 17.37 × 9.2 mm nominal body envelope for 2×4. Before manufacture, verify the manufacturer's exact mechanical drawing, shroud/body outline, pin-tail dimensions, pin-1 marking and mating direction against the delivered 75869-132LF and 71600-008LF. Confirm that the cable clamp clears adjacent components and the rack chassis. Do not treat the provisional footprint outline/drills as production-validated.

## Preserved constraints

- THT only; single-sided F.Cu; no vias or B.Cu tracks/zones.
- Do not change any CAB filter circuit, simulation level or signal processing.
- Selector common remains a direct cable from external selector to MAINBOARD 2.
- No dummy parts or loose-wire jumper workarounds.
- Do not declare the PCB fabrication-ready until zero DRC violations, zero unconnected pads, correct connector mating and full manufacturing checks are complete.
