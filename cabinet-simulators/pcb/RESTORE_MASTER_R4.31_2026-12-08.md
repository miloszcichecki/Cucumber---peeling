# RESTORE MASTER R4.31 — CAB insertion envelope / 14 mm placement target

Date: 2026-12-08  
Repository: `miloszcichecki/Cucumber---peeling`  
Branch: `cab-fender-twin-bassman`

## Preserved PCB candidate
- `MAINBOARD_VARIANT_2_TOPSIDE_CAP_CANDIDATE_R0.3_2026-12-08.kicad_pcb`
- Blob SHA: `9983284ebdcfcbdf30cfb34b6891d6157768b923`
- 38 footprints, 155 pads, 20 F.Cu segments, 0 vias, 0 zones.
- Top-side laydown THT candidate for C5/C6 retained.
- No new tracks or jumpers were added in this checkpoint.

## New mechanical rule
- Target maximum full assembly height in each actual CAB-card insertion corridor: 14.0 mm above MAINBOARD component-side surface.
- This is not a blanket height cap across MAINBOARD.
- Taller parts may be placed outside the insertion corridors only if their full 3D envelopes clear components on both faces of the CAB card.
- The corridor width and swept volume must be derived from actual CAB-card PCB outline, both-side component envelopes, edge connector/mating socket, movement and tolerances. Do not invent a generic corridor width from the slot centre plane alone.

## Slot reference axes
- Slot 1 X=24.0 mm
- Slot 2 X=50.6 mm
- Slot 3 X=77.2 mm
- Slot 4 X=103.8 mm
- Pitch 26.6 mm
- MAINBOARD 140×170 mm; nominal PCB thickness 1.6 mm.

## C5/C6
- Preferred mounting remains top-side THT laydown.
- Nominal body height 11.5 mm, below the 14 mm target.
- Plan-view body X envelope 25.8…45.4 mm; nearest edge is 1.8 mm from Slot 1 centre plane. This is not proof of clearance to the CAB card or its components.
- Do not revert to underside mounting without first establishing that top-side laydown cannot fit. If underside is required, measure the complete copper-side stack and insertion path.

## Wire links
- Last resort only. First try component relocation/rotation, fanout remap and alternative F.Cu routing.
- Aim for zero links; six is an emergency ceiling, not a target.
- No wire links have been implemented in this candidate.

## Audit document
- `MAINBOARD_CARD_INSERTION_ENVELOPE_AUDIT_R0.1_2026-12-08.md`
- Describes the 14 mm target, slot axes, known component envelopes and required mechanical verification.

## Release status
- Partial routing only; 20 F.Cu segments.
- No KiCad parser/DRC, connectivity/airwire validation, Gerber/plot review, complete 3D card-stack check or physical toner-transfer test is claimed.
- Not a fabrication release.
