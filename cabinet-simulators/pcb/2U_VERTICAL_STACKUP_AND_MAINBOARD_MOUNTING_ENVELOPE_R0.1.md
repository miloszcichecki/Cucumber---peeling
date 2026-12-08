# 2U vertical stack-up and notched card-retainer envelope R0.2 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Purpose: provisional mechanical sizing from standard 2U rack height and the user's clarified notched aluminium card-retainer geometry.
Status: **engineering envelope only; not a chassis-specific fit approval**.

## 1. User-directed geometry

- Standard rack height: 2U = **88.9 mm external**.
- First-pass sheet thickness: **1.2 mm** top and bottom; sensitivity checked from 1.0 to 1.5 mm each.
- Daughtercard vertical dimension: **58.0 mm**, unchanged.
- Common aluminium retainer is a **notched cross-rack comb/flat bar**, not a narrow strip.
- Bar thickness: **5 mm**.
- Bar width: approximately **30 mm**.
- Bar length: across the rack width, from left side to right side; exact cut length is the measured internal span between its supports, not the nominal external rack width.
- Bar has notches aligned with the daughtercard planes. The notches restrain lateral rocking and prevent cards lifting out of the MAINBOARD sockets.
- Nominal clearance between the top face of the bar and inside of the top cover: **10 mm**.
- MAINBOARD remains horizontal; daughtercards remain vertical, 58 mm in chassis Z and 175 mm front-to-back in chassis Y.
- Cards are inserted downwards and extracted upwards after opening the top cover and removing the retainer bar.

For the stack calculation, the 5 mm bar thickness is treated as its vertical Z dimension and the approximately 30 mm width as its front-to-back Y dimension. Confirm the final bar orientation against the actual chassis assembly drawing before manufacture.

## 2. Available internal height

Estimated clear internal height is external 88.9 mm less top and bottom sheet thickness:

| Sheet thickness, each | Estimated clear height |
|---:|---:|
| 1.0 mm | 86.9 mm |
| 1.2 mm | 86.5 mm |
| 1.5 mm | 85.9 mm |

This ignores folded returns, cover overlap, ribs, paint, local chassis features and manufacturing tolerances. It is not a guaranteed usable height.

## 3. Vertical stack budget

Assuming the bar's lower face is positioned at the upper card edge and the card's 58 mm vertical dimension is measured from the fully seated card-edge contact datum:

- Daughtercard above its fully seated socket datum: 58.0 mm
- Retainer bar thickness in Z: 5.0 mm
- Nominal clear gap from bar top to top-cover inside: 10.0 mm

Total reserved above the socket seating datum: **73.0 mm**.

Remaining height below the socket seating datum, down to the inside floor:

| Sheet thickness, each | Clear height | Remainder below socket seating datum |
|---:|---:|---:|
| 1.0 mm | 86.9 mm | 13.9 mm |
| 1.2 mm | 86.5 mm | 13.5 mm |
| 1.5 mm | 85.9 mm | 12.9 mm |

That remainder must accommodate the connector's vertical projection below the card seating datum, MAINBOARD PCB thickness (1.6 mm), support/bracket height, fastener heads and tolerances. It is **not** all available for standoffs.

The 30 mm bar width is a horizontal plan dimension and does not add to the vertical stack budget.

## 4. 805 socket vertical-envelope risk

The available seller listing reports an overall 805 16P body envelope of approximately 53 × 8.7 × 16.3 mm, but does not define a controlled orientation/datum drawing. Therefore the vertical projection of the socket is unknown.

Two bounding examples show why the connector must be measured:

- If the socket's vertical projection is 8.7 mm, the nominal 13.5 mm remainder leaves only **3.2 mm** for MAINBOARD thickness, support and all other vertical allowances combined. Since the PCB alone is 1.6 mm, only 1.6 mm remains for support before tolerances.
- If the socket's vertical projection is 16.3 mm, the nominal stack exceeds the available 13.5 mm by **2.8 mm even before adding MAINBOARD thickness or supports**.

These are conditional examples, not claims about the actual connector orientation. The delivered connector or a controlled drawing must establish its vertical projection from the socket seating plane to the card seating datum.

## 5. Notched retainer construction and fit

The bar is a cross-rack member with one notch at each card plane. Its functions are:
1. Limit lateral rocking of each card.
2. Prevent accidental upward movement that could unseat the card-edge contacts.
3. Keep the four cards aligned without relying on the top cover to clamp them.

Geometric constraints:
- Bar length is determined by the actual clear inside rack width and its end-support geometry. Do not equate this with the 482.6 mm nominal 19-inch front-panel width.
- Bar width is approximately 30 mm in the front-to-back direction.
- Bar thickness is 5 mm.
- Notch centre positions must follow the actual four card-plane X coordinates, including the final MAINBOARD placement and card pitch.
- Notch throat width must be based on measured 1.6 mm PCB thickness plus a deliberate assembly clearance. Do not make the notch an interference fit.
- Notch depth, profile, corner radius and engagement height must be set from the card's upper edge/component keepout and the required upward retention. They are not yet dimensioned.
- The bar must contact only the intended bare PCB edge/retention region, not components, solder joints, exposed conductors or the card's active circuitry.
- End supports must transfer loads to chassis side structure or dedicated brackets, not to the top cover and not through unsupported PCB areas.
- Bar must be removable after opening the cover, without requiring the front panel to be removed.
- Once the bar is removed, each card must lift vertically without snagging.

Do not cut the bar or freeze notch coordinates until the card top-edge keepout and actual card-plane positions are verified.

## 6. Consequence for MAINBOARD mounting

Do **not** add conventional tall standoffs or freeze mounting-hole coordinates from the 2U external dimension alone.

The provisional vertical mounting target is:
- keep MAINBOARD as low as practical while maintaining insulation and safe clearance to the chassis floor;
- evaluate low-profile supports or formed side brackets if a conventional standoff stack does not fit;
- place supports only where actual PCB copper, component bodies, connector tails and service access permit;
- transfer retainer loads into chassis supports, not into the top cover or card components;
- maintain a common, coplanar seating datum across all four sockets.

No mounting holes or copper changes are made by this study.

## 7. MAINBOARD mounting-point status

The current MAINBOARD R0.3 PCB is 140 × 170 mm, 1.6 mm thick and has zero NPTH mounting holes. The NPTH drill export is empty.

A four-point non-collinear support layout remains the baseline concept to evaluate, but no coordinates are released. The PCB's left-edge copper corridor and right-middle selector/harness keepout must be respected. The mounting pattern must be derived from the actual chassis floor/rails and support hardware, not from an assumed generic rack hole pattern.

## 8. Required measurements before final mechanical release

1. Measure the actual connector vertical projection from MAINBOARD plane to card seating datum.
2. Confirm socket body/tail orientation and actual component envelope using the delivered 805 sample.
3. Confirm actual internal height at the MAINBOARD location, including cover returns and folded chassis features.
4. Choose low-profile support/standoff or bracket system and measure installed height.
5. Establish chassis floor datum and available support locations.
6. Measure clear inside rack width and decide bar end-support geometry.
7. Confirm bar's 5 × 30 mm cross-section, notch throat/depth/profile and card-edge engagement.
8. Verify each card's top-edge component keepout and actual slot centreline.
9. Check full card insertion/removal path and retainer removal path with four cards installed.
10. Only then place MAINBOARD mounting holes, generate NPTH drill output and release the retainer drawing.

## 9. Release disposition

- Standard 2U external height assumption: **88.9 mm**.
- Assumed clear internal height: **85.9–86.9 mm**, nominal 86.5 mm.
- 58 mm daughtercard vertical dimension: **preserved**.
- Retainer: **5 mm thick × approximately 30 mm wide × measured rack-interior span**, with four notches aligned to card planes.
- Top-cover clearance: **10 mm nominal above bar**.
- Remaining below socket datum: **12.9–13.9 mm**, nominal 13.5 mm.
- Connector vertical projection: **unverified; critical fit dependency**.
- Bar notch geometry and end supports: **not yet dimensioned**.
- MAINBOARD mounting coordinates / holes / support height: **not released**.
- Full 2U mechanical fit: **not yet passed**.
- PCB geometry, copper and electrical topology: **unchanged**.
