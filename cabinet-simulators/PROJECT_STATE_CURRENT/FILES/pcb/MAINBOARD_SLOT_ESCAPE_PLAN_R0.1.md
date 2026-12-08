# MAINBOARD slot escape / selector routing plan R0.1

Status: planning only. No copper in this document is accepted as routed. Keep the 0-geometric-violation 67-segment MAINBOARD baseline until a candidate passes KiCad DRC.

## Fixed geometry and constraints
- Four HONGQIWEI 805 connectors remain at the accepted 5.04 mm row datum and 3.96 mm contact pitch.
- F.Cu only; no B.Cu tracks/zones and no vias.
- Explicit insulated THT wire links are allowed for genuine crossovers, but each must have two physical anchor pads, a net label, a wire-span note and an assembly instruction.
- Do not route a long continuous rail through an opposite-row NC contact.
- Preserve the existing R1.1–JP1.1 insulated INPUT jumper and all existing DRC0 routes.

## Slot connector signal endpoints

| Slot | Net | Slot pad / coordinate (mm) | J_SEL pad / coordinate (mm) |
|---|---|---|---|
| 1 | S1_TWIN_IN | J_SLOT1.4 / 48.02, 15.48 | J_SEL.2 / 88.00, 50.95 |
| 1 | S1_BASSMAN_IN | J_SLOT1.6 / 55.94, 15.48 | J_SEL.3 / 88.00, 53.49 |
| 1 | S1_TWIN_OUT | J_SLOT1.5 / 51.98, 15.48 | J_SEL.11 / 88.00, 73.81 |
| 1 | S1_BASSMAN_OUT | J_SLOT1.7 / 59.90, 15.48 | J_SEL.12 / 88.00, 76.35 |
| 2 | S2_TWIN_IN | J_SLOT2.4 / 48.02, 47.48 | J_SEL.4 / 88.00, 56.03 |
| 2 | S2_BASSMAN_IN | J_SLOT2.6 / 55.94, 47.48 | J_SEL.5 / 88.00, 58.57 |
| 2 | S2_TWIN_OUT | J_SLOT2.5 / 51.98, 47.48 | J_SEL.13 / 88.00, 78.89 |
| 2 | S2_BASSMAN_OUT | J_SLOT2.7 / 59.90, 47.48 | J_SEL.14 / 88.00, 81.43 |
| 3 | S3_TWIN_IN | J_SLOT3.4 / 48.02, 79.48 | J_SEL.6 / 88.00, 61.11 |
| 3 | S3_BASSMAN_IN | J_SLOT3.6 / 55.94, 79.48 | J_SEL.7 / 88.00, 63.65 |
| 3 | S3_TWIN_OUT | J_SLOT3.5 / 51.98, 79.48 | J_SEL.15 / 88.00, 83.97 |
| 3 | S3_BASSMAN_OUT | J_SLOT3.7 / 59.90, 79.48 | J_SEL.16 / 88.00, 86.51 |
| 4 | S4_TWIN_IN | J_SLOT4.4 / 48.02, 111.48 | J_SEL.8 / 88.00, 66.19 |
| 4 | S4_BASSMAN_IN | J_SLOT4.6 / 55.94, 111.48 | J_SEL.9 / 88.00, 68.73 |
| 4 | S4_TWIN_OUT | J_SLOT4.5 / 51.98, 111.48 | J_SEL.17 / 88.00, 89.05 |
| 4 | S4_BASSMAN_OUT | J_SLOT4.7 / 59.90, 111.48 | J_SEL.18 / 88.00, 91.59 |

## Slot service rails
- +12V: J_SLOT1..4 pad 1, x=36.14 mm, y=15.48 / 47.48 / 79.48 / 111.48.
- -12V: J_SLOT1..4 pad 2, x=40.10 mm, same y coordinates.
- PWR_0V: J_SLOT1..4 pad 3, x=44.06 mm, same y coordinates.
- AGND: J_SLOT1..4 pad 8, x=63.86 mm, same y coordinates.
- Each rail still needs a validated connection to the corresponding MAINBOARD supply/return trunk.

## Tested and rejected shortcut
A direct +12V vertical trace on x=36.14 mm was tested through the four connector pad centres. KiCad DRC found:
- 1 short to the no-net J_SLOT1.9 pad at (36.14,20.52) mm, plus solder-mask bridges at the equivalent NC pads;
- 6 track crossings with existing AGND, BUFFER_OUT, OUTPUT and PWR_0V copper.
This trace was removed. It must not be reintroduced.

An earlier offset-bus experiment also crossed existing copper and was reverted. No direct continuous vertical bus is currently accepted.

## Next routing sequence
1. Keep the 67-segment DRC0 baseline.
2. Develop pad escapes for the 16 selector paths in isolated local bundles; confirm pad numbering and exact path clearances before committing copper.
3. Identify unavoidable single-layer crossovers from a geometric route analysis. For each, add a real THT insulated-link footprint pair and a bill-of-materials / assembly note; never represent a wire link as a copper track.
4. Route +12V, -12V, PWR_0V and AGND as separate branches around existing trunks; test each rail separately in KiCad before combining.
5. After each batch, run KiCad DRC and preserve zero geometric violations. Report remaining unconnected items separately from DRC violations.

## Current release state
MAINBOARD is still a partially routed engineering candidate, not a fabrication release. The board outline is still provisional and the physical 805 mating footprint must be verified against the purchased connector before fabrication.
