# HONGQIWEI 805 16P card-edge socket — connector decision R0.2

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Authority: user visual description and selected 16P variant; public listing cross-check.

## Selected connector

- Family: HONGQIWEI 805
- Variant: 16P
- Pitch: 3.96 mm
- Construction: card-edge socket with opposing spring contacts engaging the two faces of the daughtercard, visually described by the user as the same basic arrangement as EDAC.
- Quantity/cost reported by user: six sockets for about 66 PLN delivered and inclusive of charges (about 11 PLN each). Four are required for the four MAINBOARD card slots; two remain spare.

## Interpretation of 16P — important pin-count convention

A matching public listing for an 805-series 16P, 3.96 mm card-edge socket reports:
- overall size: 53 × 8.7 × 16.3 mm;
- mounting-hole centre distance: 46 mm;
- 16P, 3.96 mm pitch;
- phosphor-copper contacts and gold-plated spring/mating contacts.

Source: https://www.harfington.com/en-gb/products/p-1311300

Given the card-edge construction and overall dimensions, the working interpretation is **8 contact positions on one PCB face + 8 opposing contact positions on the other PCB face = 16 contact fingers total**. This is not two parallel 8-contact rows on the same PCB face. The two sides of the PCB carry separate edge pads. The exact numbering convention (whether opposite-face contacts are numbered as paired positions or sequentially) must follow the actual 805 drawing/part sample.

The user's description of spring contacts on both sides of the card is consistent with this interpretation. This is the intended connector arrangement for the design.

## PCB interface consequences

- Four identical 805 16P sockets on MAINBOARD.
- Each socket mates with a daughtercard having eight edge pads on each face.
- The eight active electrical nets are assigned across the 16 physical contact fingers as duplicated/paired face contacts only where the actual connector contact map permits; do not assume opposing spring fingers are internally common. Each PCB face contact must be wired according to its physical pad number.
- The second face is not an unused NC row by default. Both faces are part of the 16P mating interface and must be represented in the pad artwork and pin map.
- If the system still needs eight unique nets, define the 16 physical pad mapping explicitly (e.g. duplicated nets on both faces or eight nets on one face with the opposing face treated according to actual contact numbering). Do not silently duplicate rails or grounds; decide the exact mapping before routing.
- The connector footprint must include the actual through-hole solder tails and mounting holes, not just edge-pad pitch.
- Daughtercard thickness, contact engagement length, pad width/length, board-edge position and any bevel/chamfer remain to be confirmed from an authoritative 805 drawing or physical sample. Do not copy EDAC dimensions merely because the spring mechanism looks similar.

## Provisional dimensions from matching public listing (not yet fabrication authority)

- Socket envelope: 53 × 8.7 × 16.3 mm
- Mounting-hole centre spacing: 46 mm
- Contact pitch: 3.96 mm
- Contact plating described as gold-plated spring/mating contacts.

These values are a useful mechanical CAD starting point only. Confirm hole diameter, body datum, slot width/accepted PCB thickness, contact-row offset and tail pitch before releasing footprints.

## Decisions and release gates

Fixed:
- HONGQIWEI 805, 16P, 3.96 mm.
- Opposing spring-contact card-edge construction, engaging both PCB faces.
- Four sockets on MAINBOARD; six purchased, two spare (user-reported).

Open:
- authoritative pin numbering and exact contact-pad geometry;
- slot width / daughtercard thickness;
- mounting-hole diameter and exact hole coordinates relative to contact datum;
- solder-tail pitch/diameter;
- exact contact mapping for eight logical nets across 16 physical contacts.

No final footprint, routed PCB, 1:1 edge-contact artwork or fabrication release is claimed until these details are reconciled. The 2.54 mm placeholder connector is superseded.
