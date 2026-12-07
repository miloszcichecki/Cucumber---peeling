# ACTIVE RESTORE POINT R3.41 — physical manifest audit + microphone workstream split

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Previous active checkpoint: R3.40.

## Current cabinet PCB objective

Continue the matched pair as one release:
1. Twin + Bassman dual cabinet-simulation daughtercard;
2. four-slot MAINBOARD/backplane.

Do not design the PSU PCB. Keep +12 V / PWR_0V / -12 V as the provisional shared rails. Do not change R0.7 cabinet filter values/topology without approval and revalidation.

## R3.41 changes

- Strengthened `pcb/validate_cab_fender_physical_netlist.py` to check:
  - 112 unique component references and expected component counts;
  - two-terminal passive pad maps;
  - complete physical DIP14 pad coverage for U1–U5 and supply pins 4/11;
  - J1 active-face pin order and NC opposite-face convention;
  - intended Twin/Bassman input and output net endpoints.
- The script explicitly states that it is not KiCad ERC/DRC, copper connectivity validation, or mechanical release.
- Recorded the user's new, separate microphone-card workstream in `microphone/MICROPHONE_CARD_SM57_MD421_CONCEPT_R0.1.md`.

## Microphone workstream brief (separate from cabinet PCB)

- First microphone card: Shure SM57 + Sennheiser MD 421 on one PCB.
- Card must be no larger than the cabinet daughtercard; target same or smaller.
- Shared +12 V / PWR_0V / -12 V.
- Virtual position and axis are separate control dimensions.
- Initial deployment may be one microphone card plus one manipulator; reserve a path to add a second card/manipulator later.
- This is a concept brief only. No microphone circuit values, models, or PCB are yet validated.
- Microphone discussions must not interrupt or mutate the cabinet PCB release artifacts.

## Current blockers / gates unchanged

- Native KiCad schematics and PCB sources are not yet present.
- Exact HONGQIWEI 805 mechanical drawing/sample dimensions, numbering, active face, tails and card-edge geometry remain unverified.
- Complete copper routing, footprint-pad audit, KiCad ERC/DRC, mechanical fit, drill/etch/assembly outputs remain OPEN.
- The old placement generator remains non-production and must not be used as fabrication source.

## Next cabinet PCB actions

1. Build native schematics and KiCad PCB source from the corrected physical netlist and MAINBOARD connectivity definition.
2. Establish provisional 805 mechanical footprint for layout, clearly non-release until verified against sample/drawing.
3. Place and route both boards as a coordinated pair.
4. Verify all pad-to-net connectivity, feedback-loop layout, rails, AGND/PWR_0V separation and jumper list.
5. Run KiCad ERC/DRC in a real KiCad environment; do not claim those checks without tool output.
6. Generate fabrication outputs only after all mechanical and electrical gates pass.

## Key source files

- `pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`
- `pcb/validate_cab_fender_physical_netlist.py`
- `pcb/MAINBOARD_4SLOT_SELECTOR_NETMAP_R0.1.md`
- `pcb/MAINBOARD_4SLOT_CONNECTOR_FUNCTION_MAP_R0.1.csv`
- `pcb/TWIN_BASSMAN_MAINBOARD_COORDINATED_LAYOUT_PLAN_R0.1.md`
- `pcb/HONGQIWEI_805_CONNECTOR_DECISION_R0.1.md`
- `microphone/MICROPHONE_CARD_SM57_MD421_CONCEPT_R0.1.md`

## Restore rule

Resume from `ACTIVE_PROJECT_STATE.md` and this R3.41 checkpoint only. Earlier restore points are immutable history.
