# CAB-FENDER J1 edge-contact decision R0.2

Date: 2026-12-08
Status: electrical contact count/pitch retained as a single-sided placeholder; final connector mechanics still require physical verification.

## Why the card has eight edge fingers, not sixteen

The controlling CAB-FENDER physical netlist assigns eight active contacts to J1:

| J1 pad | Net |
|---:|---|
| 1 | +12V |
| 2 | -12V |
| 3 | PWR_0V |
| 4 | IN_TWIN |
| 5 | TW_JACK |
| 6 | IN_BASS |
| 7 | BASS_JACK |
| 8 | AGND |

J1 pads 9–16 are explicitly NC in the controlled netlist. The daughtercard is required to be fabricated with F.Cu copper only, with no B.Cu tracks or copper features. Therefore the present single-row, eight-finger arrangement is intentional: it carries all eight required nets on the one permitted copper face. Do not add a second active row on B.Cu or invent eight additional signals.

## Current geometric match to the MAINBOARD socket placeholder

The MAINBOARD 805 placeholder has two rows of eight THT contacts. The contact pitch along each row is 3.96 mm; row spacing is 5.04 mm. Its row-1 pad centres span X = -13.86 to +13.86 mm relative to the socket centre.

The CAB-FENDER J1 footprint is centred at X=29.00 mm on a 58 mm-wide card. Its eight active finger centres are:
15.14, 19.10, 23.06, 27.02, 30.98, 34.94, 38.90 and 42.86 mm.
This is the same 3.96 mm pitch and the same 27.72 mm first-to-last centre span. Finger pad size is provisionally 2.80 × 5.50 mm; the pads reach the card edge at Y=175.00 mm by design.

Thus the eight active fingers remain exactly as drawn: one row of eight copper fingers on the F.Cu face of the daughtercard. They enter between the two spring rows of the 16-contact socket. One spring row touches the F.Cu fingers; the opposite spring row presses against the bare reverse side of the single-sided laminate and is electrically unused. The second row is not a missing card contact row and must not be populated with additional copper fingers or signals.

With the MAINBOARD placeholder footprint rotated +90 degrees, socket pins 1-8 form the row at X = socket centre +2.52 mm; pins 9-16 form the opposite row at X = socket centre -2.52 mm. The CAB-FENDER F.Cu face is oriented toward +X so J1.1-8 mate with socket pins 1-8 in the matching 3.96 mm sequence. All four cards use the same face orientation. The generated validation script checks the eight finger count, 3.96 mm pitch, 5.04 mm spring-row spacing, matching net order and unused opposite row.

## Items still requiring confirmation against the actual purchased 805 connector

- Manufacturer drawing / exact order code and contact numbering viewed from the mating side.
- Which physical spring row is socket pins 1–8 when viewed in the installed orientation.
- Whether the connector accepts the 1.6 mm card thickness and the proposed 5.5 mm insertion length.
- Required finger width, length, copper thickness, gold plating, nickel underplate, mask opening, chamfer/bevel and edge tolerances.
- Mechanical insertion datum and retaining geometry.

Do not infer these from the generic 3.96 mm / 5.04 mm placeholder dimensions alone. The 805 footprint remains a placeholder until the exact purchased part is verified.

## DRC handling

The eight copper-to-edge findings at J1 are expected for exposed edge fingers that intentionally terminate at the board edge. They must be handled by a narrowly scoped edge-finger rule/exception for J1 only, not by globally relaxing board-edge clearance. All other edge-clearance findings remain errors.
