# ACTIVE RESTORE POINT R3.40 — coordinated PCB electrical definitions

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Previous active checkpoint: R3.39.

## User instruction

Proceed with actual design of the matched pair:
1. Twin + Bassman dual cabinet-simulation daughtercard;
2. four-slot MAINBOARD/backplane.

Connector selection is settled: HONGQIWEI 805 series 16P, 3.96 mm pitch, spring contacts on opposing faces. User reports six units for ~66 PLN delivered. No return to 2.54 mm generic headers or EDAC sourcing.

Do not design PSU PCB. MAINBOARD retains 3-position screw-terminal entry +12V / PWR_0V / -12V.

## New engineering artifacts committed

1. `pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`
   - 112 component rows, 112 unique references.
   - Expands five TLE2074AIN channel-local A/B/C/D maps into physical DIP14 package pins.
   - Verified pin map: A=(1,2,3), B=(7,6,5), C=(8,9,10), D=(14,13,12); +12V pin 4, -12V pin 11.
   - Programmatic audit performed in-session: all five ICs cover pins 1–14; supply pins correct; no duplicate references.
2. `pcb/CAB_FENDER_TLE2074AIN_PHYSICAL_PINMAP_R0.1.md`
3. `pcb/validate_cab_fender_physical_netlist.py`
4. `pcb/MAINBOARD_4SLOT_SELECTOR_NETMAP_R0.1.md`
   - Defines four-slot 2P8T selector mapping: slot 1 Twin/Bassman on positions 1/2, slot 2 on 3/4, slot 3 on 5/6, slot 4 on 7/8.
   - Defines input buffer U6 TLE2071AIP, R1 1 MΩ, power terminal, grounds and test points.
5. `pcb/MAINBOARD_4SLOT_CONNECTOR_FUNCTION_MAP_R0.1.csv`
6. `pcb/TWIN_BASSMAN_MAINBOARD_COORDINATED_LAYOUT_PLAN_R0.1.md`

## Connector electrical convention for CAD

For the selected 805 16P opposing-face socket, the working implementation uses eight active contacts on one card face and eight opposing-face positions NC. This avoids assuming opposing spring fingers are internally common and avoids eight unplated through-board links on the home-etched daughtercard. The actual physical numbering, active face and pad geometry must follow the exact 805 drawing/sample.

The functional eight-net order per slot remains:
1 +12V; 2 -12V; 3 PWR_0V; 4 TWIN_IN; 5 TWIN_OUT; 6 BASSMAN_IN; 7 BASSMAN_OUT; 8 AGND.

## What has been resolved

- Legacy TLE2074AIN channel-local-to-package pad ambiguity corrected in a new authoritative manifest.
- MAINBOARD selector throw assignment explicitly mapped across four cards/eight models.
- Four-slot card connector functional contact mapping documented.
- Coordinated layout/routing constraints documented.
- R0.7 network values/topology unchanged.

## What is not yet complete

- Native KiCad schematic source for both boards.
- Native KiCad PCB files with complete footprints and copper routing.
- Exact 805 socket pad/tail/mounting-hole geometry and physical pin numbering.
- Daughtercard both-face edge contact dimensions and accepted board thickness.
- Footprint/pad-number audit for every THT component.
- Completed copper route and explicit single-sided jumper list.
- KiCad ERC/DRC; current environment previously lacked `kicad-cli` and `pcbnew`.
- Verified 1:1 mirrored copper artwork, drill files, placement/assembly drawings and consolidated BOM.

No fabrication-ready claim is made. Do not fabricate from the preliminary placement generator or from the old generic 2×8 2.54 mm footprint.

## Next execution steps

1. Build native schematics and KiCad PCB source from the corrected physical manifest and MAINBOARD net map.
2. Establish the exact 805 footprint from a manufacturer drawing / measured sample; use conservative parametric footprint only for provisional layout, never final drill.
3. Place components and route the daughtercard, preserving feedback-loop geometry and THT service access.
4. Place four MAINBOARD sockets and route rails, AGND, input buffer and selector buses.
5. Run pin connectivity audits, ERC, DRC and mechanical clearance checks in KiCad.
6. Generate production outputs only after all checks pass.

## Restore rule

Resume from `ACTIVE_PROJECT_STATE.md` and this R3.40 checkpoint only. Prior restore points are historical.
