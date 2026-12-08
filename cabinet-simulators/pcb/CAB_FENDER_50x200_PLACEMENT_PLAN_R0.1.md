# CAB-FENDER 50 × 200 mm placement plan R0.1

Date: 2026-12-09
Branch: `cab-fender-twin-bassman`
Electrical authority: recovered physical R0.7 manifest `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`.
Mechanical authority: `CAB_CARD_MECHANICAL_ENVELOPE_R0.1_2026-12-08.md`.

## Binding coordinate system

- PCB outline: **50.0 mm installed vertical height × 200.0 mm front-to-back length**.
- KiCad X axis represents the 50 mm vertical height.
- KiCad Y axis represents the 200 mm front-to-back direction.
- X=0 is the lower insertion edge engaging the upward-facing HONGQIWEI 805 socket.
- X=45…50 mm is reserved for the common top-retainer contact band.
- Nominal laminate thickness: 1.6 mm, pending confirmation against the actual 805 socket.

## Module topology and placement strategy

The Twin and Bassman circuits remain independent electrical modules on one physical CAB-FENDER card. They are placed as two longitudinal regions along the 200 mm front-to-back axis:

- Twin: Y=7…88 mm.
- Shared boundary/power region: Y=89…111 mm.
- Bassman: Y=112…193 mm.

U1/U2 anchor the Twin region; U4/U5 anchor the Bassman region; U3 remains one physical DIP14 package at the shared boundary, with its first two amplifier sections assigned to Twin and last two to Bassman. The signal nets remain separate. Only +12V, -12V, PWR_0V and AGND are shared.

The current candidate uses THT components and keeps the full component-body field within X=7.5…44.5 mm. The insertion-edge band and top-retainer band are not available for component bodies. All values and pin-to-net assignments are taken from the physical R0.7 manifest; no filter values or topology are changed.

## Card-edge interface

J1 retains eight active F.Cu edge-finger placeholders at 3.96 mm pitch, centred at Y=100 mm on the X=0 insertion edge. The eight opposing 805 spring positions remain NC. The placeholder is not a released production footprint: exact contact numbering, pad finish, finger length/width, accepted laminate thickness, insertion depth and socket datum must be measured from the purchased connector.

## Fabrication and release constraints

- F.Cu copper only; no B.Cu tracks, vias or zones.
- THT passive and DIP components; edge fingers are exposed F.Cu contacts, not SMD components.
- No automatic reduction of board dimensions, track clearances or footprint pad sizes to force fit.
- Placement generation checks gross footprint body-box overlap and board envelope. KiCad DRC remains the authority for exact pad/courtyard clearances.
- The placement candidate contains no copper tracks and is not fabrication-ready.
- The 805 mechanical interface and complete rack/card 3D assembly remain unverified.

## Files

- Generator: `generate_cab_card_50x200.py`
- Validator: `validate_cab_card_50x200.py`
- Output: `CAB_CARD_50x200_PLACEMENT_CANDIDATE_R0.1.kicad_pcb`
- Report: `CAB_CARD_50x200_PLACEMENT_REPORT_R0.1.md`

The dedicated GitHub Actions workflow runs KiCad 9.0.9, generates the native board, checks the manifest/net assignments and board envelope, and saves a DRC diagnostic. A successful placement build is not a copper-routing or fabrication pass.
