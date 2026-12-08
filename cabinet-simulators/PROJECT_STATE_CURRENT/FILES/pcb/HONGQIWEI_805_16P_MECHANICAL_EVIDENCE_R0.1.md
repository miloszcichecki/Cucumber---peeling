# HONGQIWEI / 805 16P connector — evidence review R0.1

Date: 2026-12-07  
Scope: identify what can and cannot be frozen for CAB-FENDER and MAINBOARD PCB mechanics.

## Evidence found

A current vendor listing for an 805-series 16-position card-edge socket reports:
- 16 positions;
- 3.96 mm pitch;
- overall body approximately 53 × 8.7 × 16.3 mm;
- mounting-hole centre distance approximately 46 mm.

Source: Harfington, “Card Edge Connector Blue Socket 16 Pin Solder Eyelet 3.96mm Pitch”:
https://www.harfington.com/en-gb/products/p-1311300

A second regional listing repeats the same 16P dimensions:
https://www.harfington.com/en-ca/products/p-1311300

These are seller-level dimensional claims, not a manufacturer-controlled drawing or a complete mechanical datasheet.

## What this evidence permits

- Treat 53 mm nominal body length and 46 mm mounting-hole spacing as provisional envelope values for a CAD clearance study.
- Treat 3.96 mm as the nominal position pitch.
- Retain the previously agreed 805 16P card-edge connector family as the mechanical concept.

## What remains unverified — do not freeze or fabricate

The available listing text does NOT establish:
- exact PCB thickness accepted by the spring contacts;
- card-edge contact width, length, bevel, plating or insertion depth;
- exact contact numbering/orientation viewed from the mating side;
- whether the 16 positions are eight opposed contact pairs or another contact construction;
- solder-tail pitch, row offset, tail diameter, tail shape or hole diameter;
- mounting-hole diameter, tolerance and datum from the connector centreline;
- manufacturer and exact orderable part number.

Therefore it is still unsafe to create a production footprint, edge fingers, drill file or final board outline from the listing dimensions alone. The provisional 53 × 8.7 mm body and 46 mm hole spacing can be used only as keepout/clearance placeholders.

## CAD consequence

1. Keep the existing generic J1 and MAINBOARD 805 footprints explicitly marked PLACEHOLDER.
2. Do not assign final electrical contact numbering to physical pads yet.
3. Do not route or generate fabrication artwork around an assumed pin-tail pattern.
4. Obtain the exact supplier drawing or one physical sample and measure it before freezing the footprint.
5. Once available, create a 1:1 connector coupon and verify insertion, contact wipe, board thickness and hole alignment before committing the full PCB.

## References

- Harfington 805 16P listing: https://www.harfington.com/en-gb/products/p-1311300
- Harfington regional listing: https://www.harfington.com/en-ca/products/p-1311300
