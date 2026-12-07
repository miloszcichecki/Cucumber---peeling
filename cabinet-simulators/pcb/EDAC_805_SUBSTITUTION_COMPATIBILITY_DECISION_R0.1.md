# EDAC substitution check for the HONGQIWEI 805 16P card-edge interface — R0.2

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Scope: compare the actual advertised HONGQIWEI 805 16P geometry against the correct EDAC contact-count variant.

## Important correction to R0.1

The earlier comparison against **EDAC 306-016-521-102** used the wrong EDAC contact-count variant. The 805 listing says 16P, while EDAC's ordering code counts contact positions per the manufacturer's card-edge family convention. The matching EDAC candidate is **306-008-521-101 / 306-008-521-102**: eight positions per side of the card, sixteen physical mating contacts total. The 306-016 variant is not the correct like-for-like contact count for this 805 connector.

## HONGQIWEI 805 listing data

The Harfington listing for the 805-series 16P socket states:
- 16P;
- 3.96 mm pitch;
- overall envelope 53 × 8.7 × 16.3 mm;
- mounting-hole centre spacing 46 mm.

Source: https://www.harfington.com/en-gb/products/p-1311300

These remain seller-level values, not a controlled manufacturer drawing. The listing does not publish the exact contact-tail drawing, contact numbering, slot/card thickness tolerance, or hole diameter.

## Correct EDAC candidate: 306-008-521-102

EDAC's official 306/316/356 guide specifies:
- 3.96 mm contact pitch, single centreline row;
- contact code 521: PC tails 0.94 × 0.38 mm, tail length 3.18 mm;
- mounting option 102: Ø3.25 mm mounting holes;
- accepts card thickness 1.37–1.78 mm.

For the 8-position version, the EDAC dimensional table gives:
- A, overall length: 54.71 mm;
- B, mounting-hole centre spacing: 46.84 mm;
- C, central contact housing span: 39.57 mm;
- D, inner contact-array span: 35.86 mm;
- E, outer contact-hole span: 27.74 mm.

Manufacturer ordering guide:
https://files.edac.net/edac/content/series/og/English/EDAC%20306%20316%20356%20Series%20Card%20Edge%20Connectors%20English%20Ordering%20Guide.pdf

The 306-008-521-101 drawing confirms the same 3.96 mm contact pitch and no mounting lugs:
https://files.edac.net/edac/content/306/306-008-521-101%20-%20EDAC%20Card%20Edge%20Connector.PDF

DigiKey identifies 306-008-521-101 as 16 total positions, 8 positions per row/bay, dual-edge, 3.96 mm pitch:
https://www.digikey.com/en/products/detail/edac-inc/306-008-521-101/3740170

## Direct comparison

| Feature | HONGQIWEI 805 16P listing | EDAC 306-008-521-102 | Assessment |
|---|---:|---:|---|
| Total physical mating contacts | 16P advertised | 16 positions, dual-edge | Likely same contact-count class |
| Pitch along connector | 3.96 mm | 3.96 mm | Nominal match |
| Overall length | 53 mm | 54.71 mm | EDAC +1.71 mm |
| Mounting-hole centres | 46 mm | 46.84 mm | EDAC +0.84 mm |
| Width / body dimension | 8.7 mm | 8.71 mm | Nominal match |
| Card thickness | Not specified | 1.37–1.78 mm | Still needs physical verification |
| Contact tail geometry | Not specified | 0.94 × 0.38 mm, 3.18 mm long | Cannot confirm equivalent |
| Contact numbering / orientation | Not specified | Manufacturer drawing available | Must map before use |

## Mechanical interpretation

This is a much stronger candidate than the 306-016 part checked in R0.1. The 306-008-521-102 variant is close to the advertised 805 outer envelope and mounting-hole span. The differences are small enough to investigate as a practical replacement, but they are not zero and the Chinese listing is not a dimensioned engineering drawing.

The no-lug option **306-008-521-101** is also available in the EDAC family. It removes mounting lugs, but its no-lug drawing does not provide the same 46.84 mm mounting-hole pattern. If that option is chosen, the connector must be retained by a separate bracket, clamp, or chassis support; do not assume the old 805 mounting screws can be reused.

## PCB decision

1. Keep the existing 805 footprint and interface unchanged as the baseline.
2. Promote **EDAC 306-008-521-102** to the primary EDAC comparison candidate; do not use 306-016 as the equivalent.
3. Keep **306-008-521-101** as the no-lug alternative if a separate mechanical retainer is acceptable.
4. Before changing the board, compare the exact 805 sample against the EDAC drawing: contact positions and numbering, card slot, contact spring location, tail coordinates, tail hole size, card thickness, insertion depth, and mounting datums.
5. If the physical sample confirms the contact geometry, create a separate exact EDAC footprint and update daughtercard plus MAINBOARD/backplane as one coordinated interface change.
6. No footprint alias, fabrication release, or final edge-pad artwork is authorized by the current listing-level match alone.

## Release boundary

This R0.2 resolves the nominal pitch and identifies the correct EDAC contact-count candidate. It does not claim a fully verified drop-in replacement. The current CAB-FENDER and MAINBOARD placement PCBs remain unrouted and not fabrication-ready.
