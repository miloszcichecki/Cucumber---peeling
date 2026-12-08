# Connector procurement decision — HONGQIWEI 805 16P — R0.3

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Decision authority: user's confirmed procurement constraint.

## Frozen procurement choice

**Use the Chinese HONGQIWEI 805 16P card-edge socket. Do not design the project around EDAC as a purchasable substitute.**

The EDAC 306-008-521-102 comparison is retained only as a dimensional reference. It is not a procurement candidate for this build because the user cannot source the part physically in Poland. Do not spend further design effort on an EDAC conversion unless the user reopens that decision.

Listing used for the selected 805:
https://www.harfington.com/en-gb/products/p-1311300

Seller-listed values:
- 16P;
- nominal 3.96 mm contact pitch;
- body envelope approximately 53 × 8.7 × 16.3 mm;
- mounting-hole centre spacing approximately 46 mm.

These values are provisional until checked against the exact delivered connector. The listing is not a controlled manufacturer drawing.

## PCB design rule

- Retain the HONGQIWEI 805 interface as the sole selected connector family.
- Do not alias an EDAC footprint to the 805 footprint.
- Do not change the mechanical design to suit an EDAC part.
- The four MAINBOARD slot positions and daughtercard interface must use the same actual 805 sample geometry.
- Any future CAD footprint must be based on the physical HONGQIWEI sample or a complete drawing from its seller/manufacturer, not on EDAC dimensions.

## Remaining physical measurements before fabrication

Measure the actual delivered 805 socket and record:
1. Contact-tail centre coordinates and row/face arrangement.
2. Contact numbering viewed from the mating side and the board side.
3. Tail cross-section and required plated-hole diameter.
4. Mounting-hole diameter and exact coordinates relative to the contact datum.
5. Card slot width and accepted daughtercard thickness.
6. Contact spring position, engagement length and insertion depth.
7. Body envelope and required clearance for the mounting screws.

Then make a 1:1 mechanical coupon and verify insertion/retention before releasing edge-contact copper and drill files.

## Current board status

CAB-FENDER R0.7 and MAINBOARD four-slot files are native KiCad placement builds, not routed production boards. Their present connector footprints remain placeholders. No fabrication release is claimed.

## EDAC comparison archive

EDAC 306-008-521-102 has nominally matching 3.96 mm pitch and similar external dimensions, but is not selected and is not required for the project:
https://files.edac.net/edac/content/series/og/English/EDAC%20306%20316%20356%20Series%20Card%20Edge%20Connectors%20English%20Ordering%20Guide.pdf
