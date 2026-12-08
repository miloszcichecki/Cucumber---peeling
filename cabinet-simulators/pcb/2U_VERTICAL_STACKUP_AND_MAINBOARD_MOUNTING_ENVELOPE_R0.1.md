# 2U vertical stack-up and MAINBOARD mounting envelope R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Purpose: provisional mechanical sizing from standard 2U rack height and user-approved retainer/cover clearances.
Status: **engineering envelope only; not a chassis-specific fit approval**.

## 1. User-directed assumptions

- Standard rack height: 2U = **88.9 mm external**.
- Chassis top and bottom sheet: assume **1.2 mm each** for first pass.
- Sensitivity range: sheet thickness **1.0–1.5 mm** each.
- Daughtercard vertical dimension: **58.0 mm**, unchanged.
- Common aluminium retaining flat bar: **5.0 mm vertical envelope**.
- Clearance from top of retainer bar to inside of top cover: **10.0 mm nominal**.
- MAINBOARD remains horizontal; daughtercards remain vertical, 58 mm in chassis Z and 175 mm front-to-back in chassis Y.
- Cards are inserted downwards and extracted upwards after top cover and retainer removal.

The 5 mm is treated as the bar's vertical height for this calculation. Its other cross-section dimension, alloy, fixing method and exact contact geometry remain unspecified.

## 2. Available internal height

Internal clear height is estimated as external 88.9 mm less top and bottom sheet thickness:

| Sheet thickness, each | Estimated clear height |
|---:|---:|
| 1.0 mm | 86.9 mm |
| 1.2 mm | 86.5 mm |
| 1.5 mm | 85.9 mm |

This ignores folded returns, cover overlap, ribs, paint, local chassis features and manufacturing tolerances. It is not a guaranteed usable height.

## 3. Vertical stack budget

The card, retaining bar and top clearance consume:

- Daughtercard above its fully seated socket datum: 58.0 mm
- Retaining bar vertical envelope: 5.0 mm
- Nominal clear gap from bar to top-cover inside: 10.0 mm

Total reserved above the socket seating datum: **73.0 mm**.

Remaining height below the socket seating datum, down to the inside floor:

| Sheet thickness, each | Clear height | Remainder below socket seating datum |
|---:|---:|---:|
| 1.0 mm | 86.9 mm | 13.9 mm |
| 1.2 mm | 86.5 mm | 13.5 mm |
| 1.5 mm | 85.9 mm | 12.9 mm |

That remainder must accommodate the connector's vertical projection below the card seating datum, MAINBOARD PCB thickness (1.6 mm), standoffs/support brackets, fastener heads and tolerances. It is **not** all available for standoffs.

## 4. 805 socket vertical-envelope risk

The available seller listing reports an overall 805 16P body envelope of approximately 53 × 8.7 × 16.3 mm, but does not define a controlled orientation/datum drawing. Therefore the vertical projection of the socket is unknown.

Two bounding examples show why the connector must be measured:

- If the socket's vertical projection is 8.7 mm, the nominal 13.5 mm remainder leaves only **3.2 mm** for MAINBOARD thickness, standoff and all other vertical allowances combined. Since the PCB alone is 1.6 mm, only 1.6 mm remains for the support stack before tolerances — effectively too tight for a conventional standoff.
- If the vertical projection is 16.3 mm, the nominal stack exceeds the available 13.5 mm by **2.8 mm even before adding the MAINBOARD thickness or standoff**. That orientation would not fit this assumed stack.

These are conditional calculations, not a claim that either dimension is the actual vertical socket height. The delivered connector or a manufacturer drawing must establish it.

## 5. Consequence for MAINBOARD mounting

Do **not** add conventional tall standoffs or freeze mounting-hole coordinates from the 2U external dimension alone.

The provisional vertical mounting target is:
- keep the MAINBOARD as low as practical while maintaining insulation and safe clearance to the chassis floor;
- evaluate low-profile supports or formed side brackets if a conventional standoff stack does not fit;
- place supports only where actual PCB copper, component bodies, connector tails and service access permit;
- do not let the retaining bar transfer card insertion loads into the top cover;
- do not let the retainer bar or fasteners obstruct vertical card extraction when released.

No mounting holes or copper changes are made by this study.

## 6. Retainer-bar placement

The 5 mm bar is provisionally located above the card upper edge, with 10 mm nominal clearance to the inside of the top cover. It should prevent upward card movement while seated, but must be removable independently after opening the cover.

The bar must not:
- press directly on components, solder joints or exposed conductors;
- touch the chassis cover;
- force cards sideways or twist the edge sockets;
- obstruct removal of an individual card once the bar is removed.

A nonconductive contact strip or insulating end supports may be considered later, but no material substitution is approved here. The actual bar cross-section and fixing method remain to be dimensioned.

## 7. MAINBOARD mounting-point status

The current MAINBOARD R0.3 PCB is 140 × 170 mm, 1.6 mm thick and has zero NPTH mounting holes. The NPTH drill export is empty.

A four-point non-collinear support layout remains the baseline concept to evaluate, but no coordinates are released. The PCB's left-edge copper corridor and right-middle selector/harness keepout must be respected. The mounting pattern must be derived from the actual chassis floor/rails and support hardware, not from an assumed generic rack hole pattern.

## 8. Required measurements before final mechanical release

1. Measure the actual connector vertical projection from the MAINBOARD seating plane to the card seating datum.
2. Confirm socket body/tail orientation and actual component envelope using the delivered 805 sample.
3. Confirm actual internal height at the MAINBOARD location, including cover returns and folded chassis features.
4. Choose the low-profile support/standoff or bracket system and measure its installed height.
5. Establish the chassis floor datum and available support locations.
6. Confirm bar cross-section, fixing method, contact surface and 10 mm cover clearance.
7. Check the full card insertion/removal path and retainer removal path with four cards installed.
8. Only then place MAINBOARD mounting holes, generate NPTH drill output and validate the assembly.

## 9. Release disposition

- Standard 2U external height assumption: **88.9 mm**.
- Assumed clear internal height: **85.9–86.9 mm**, nominal 86.5 mm.
- 58 mm daughtercard vertical dimension: **preserved**.
- 5 mm retainer bar and 10 mm top-cover clearance: **provisional user-directed envelope**.
- Remaining below socket datum: **12.9–13.9 mm**, nominal 13.5 mm.
- Connector vertical projection: **unverified; critical fit dependency**.
- MAINBOARD mounting coordinates / holes / standoff height: **not released**.
- Full 2U mechanical fit: **not yet passed**.
- PCB geometry, copper and electrical topology: **unchanged**.
