# HONGQIWEI 805 16P vs EDAC 305-016-556-202 — mechanical comparison R0.1

Date: 2026-12-07
Status: source comparison only; HONGQIWEI mechanical compatibility is NOT confirmed.

## HONGQIWEI 805 16P listing evidence

The HONGQIWEI Components Store / 805-series listing describes:
- 805 card-edge connector family;
- 3.96 mm contact pitch;
- variants from 8 to 72 contacts / multiple styles;
- 16P variant is marketed as a 2×8 / 16-pin card-edge connector.

The accessible listing does not publish a dimensioned mechanical drawing for the exact HONGQIWEI 805 16P style. In particular, it does not establish:
- opposing-row spacing;
- exact contact spring position relative to the card datum;
- accepted PCB thickness;
- housing overall length/height;
- solder-tail pattern, diameter and pitch;
- mounting-hole dimensions and offsets;
- insertion depth, contact point or card-edge bevel requirement.

Source: https://dipscout.com/product/805-series-3-96mm-pitch-pcb-slot-solder-card-edge-connectors-8-72-pin-16styles-wholesale-i3256805968019083
The page identifies HONGQIWEI Components Store and 3.96 mm pitch, but is a marketplace listing/price tracker, not a manufacturer drawing.

## EDAC comparison candidate

EDAC part **305-016-556-202** is a genuine dual-row 16-position card-edge connector and a useful dimensional reference:
- 16 positions, two rows;
- 3.96 mm contact pitch;
- 3.56 mm row spacing;
- accepts 1.37–1.78 mm PCB thickness;
- overall length dimension 54.71 mm;
- overall height dimension 11.68 mm;
- contact point dimension 2.29 mm in the drawing;
- Mouser Poland product listing reports nominal 1.57 mm board thickness and 5 A current rating.

Sources:
- EDAC dimensional drawing: https://www.mouser.pl/datasheet/3/290/107/305_016_556_202_EDAC_Card_Edge_Connector.pdf
- Mouser Poland product page: https://www.mouser.pl/pl/ProductDetail/EDAC/305-016-556-202

## Comparison decision

The EDAC 305-016-556-202 is the correct *style class* to compare against (dual-row 16-position, 3.96 mm pitch), but it is NOT proven to be a drop-in replacement for the HONGQIWEI 805 16P.

The current placeholder CAD assumption of 3.96 mm row spacing is not supported by the EDAC drawing; EDAC 305 specifies 3.56 mm row spacing. The placeholder body envelope 53 × 8.7 mm is only an approximate visual block and must not be used to release the tail footprint or mounting holes.

Do not copy the EDAC tail layout onto the HONGQIWEI footprint, and do not claim the HONGQIWEI will accept a PCB designed to the EDAC card-slot thickness until the Chinese part is measured.

## Required closure using the ordered HONGQIWEI sample

When the four 805 16P sockets arrive, measure or photograph with a ruler/caliper:
1. exact body length and height;
2. center-to-center spacing of the two contact rows;
3. contact pitch along each row;
4. card slot width / accepted PCB thickness;
5. spring contact point location and insertion depth;
6. solder-tail pitch, row spacing, diameter and stagger;
7. mounting holes, if present;
8. which contact face is to be used as the active face and its pin numbering.

Then build a 1:1 paper/PCB coupon and verify insertion, contact wipe, card retention and no mechanical interference before freezing the MAINBOARD and daughtercard connector footprints.

## Current decision

- User may proceed with ordering four HONGQIWEI 805 16P sockets for the four cabinet-card positions.
- MAINBOARD 805 footprints remain replaceable/provisional until the actual sockets arrive and are measured.
- EDAC 305-016-556-202 is a reference option, not an approved substitute.
