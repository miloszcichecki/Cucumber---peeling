# HONGQIWEI 805 16P card-edge socket — connector decision R0.3

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Authority: user-selected 805 16P / 3.96 mm variant and the electrical interface contract in the controlled PCB manifests.

## Selected connector

- Family: HONGQIWEI 805
- Variant: 16P
- Pitch: 3.96 mm
- Construction: card-edge socket with opposing spring contacts engaging both faces of the daughtercard.
- Quantity ordered by user: four sockets total; one for each of the four MAINBOARD card slots. Any older statement that six were purchased is superseded and incorrect.

## Electrical interpretation — resolved for this revision

The 16P socket is treated as **eight contact positions on one PCB face plus eight opposing positions on the other face**. These are sixteen physical spring contacts, not two 8-contact rows on the same PCB face.

The controlled electrical interface is fixed as follows:
- One selected PCB face carries the eight active logical conductors in this order: +12V, -12V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT, AGND.
- The eight opposing-face positions are explicitly NC in this revision.
- Opposing spring contacts are not assumed internally common.
- No active net is duplicated onto the opposite face.
- This is consistent with the daughtercard manifest validator and MAINBOARD pad-netlist validator. The physical manufacturer pin numbers and which face is selected remain unverified.

This resolves the earlier wording that implied both faces must carry active nets. Both faces are represented in the mechanical/electrical connector model; only the selected face is electrically populated in this revision.

## Provisional public-listing dimensions — not fabrication authority

A matching public listing reports:
- socket envelope: 53 × 8.7 × 16.3 mm;
- mounting-hole centre distance: 46 mm;
- 3.96 mm contact pitch;
- phosphor-copper contacts and gold-plated spring/mating contacts.

Source: https://www.harfington.com/en-gb/products/p-1311300

These values are a CAD envelope cross-check only. They do not establish hole diameter, body datum, exact contact numbering, slot width, accepted PCB thickness, spring contact offset, tail pitch/diameter, solder-tail geometry, insertion depth, edge-pad length/width, bevel or plating specification.

## PCB interface consequences

- Four identical 805 16P sockets are placed on MAINBOARD.
- Each daughtercard has eight active edge contacts on the selected face and eight opposing NC positions.
- All four slots use the same logical order and orientation.
- The daughtercard J1 and MAINBOARD J_SLOT1–J_SLOT4 footprints remain explicit placeholders until the actual connector drawing or physical sample is measured.
- Do not infer the physical contact numbering from the public listing or from the generic 2×8 / 2.54 mm placeholder.
- Do not generate final edge-contact artwork, drill files or production mechanical drawings from the provisional dimensions.

## Fixed and open items

Fixed:
- HONGQIWEI 805, 16P, 3.96 mm.
- Opposing-face card-edge mating construction.
- Eight active logical nets on one selected face; opposing eight contacts NC.
- Four MAINBOARD sockets; two of six purchased sockets remain spare.

Open:
- authoritative manufacturer pin numbering and selected-face orientation;
- accepted daughtercard thickness and slot width;
- exact contact-pad geometry, engagement length and bevel;
- mounting-hole diameter and coordinates relative to the body/contact datum;
- solder-tail pitch, diameter and geometry;
- physical sample fit and retention/chassis stack-up.

No final mating footprint, routed PCB, 1:1 edge-contact artwork or fabrication release is claimed until these mechanical details are verified.
