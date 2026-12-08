# 2U vertical stack-up and card envelope R0.2 — corrected 50 mm card height

Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Status: provisional envelope calculation; connector and chassis-specific measurements remain open.

## Binding card dimensions

- Speaker-card vertical height: **50.0 mm**.
- Speaker-card front-to-back length: **200.0 mm**.
- PCB thickness: 1.6 mm nominal.
- The 200 mm dimension follows chassis Y (front-to-back); 50 mm follows chassis Z (vertical).
- The old 58 × 175 mm and 160 × 78 mm layouts are invalid and must not be used.

## Chassis assumptions

- Standard 2U external height: 88.9 mm.
- Provisional sheet thickness: 1.2 mm top and bottom; sensitivity 1.0–1.5 mm each.
- Estimated internal clear height: 85.9–86.9 mm; nominal 86.5 mm.
- These estimates exclude local folds, returns, ribs, paint and chassis-specific features.

## Retainer assumptions carried forward

- Shared notched cross-rack aluminium comb.
- Nominal thickness in Z: 5 mm.
- Approximate front-to-back width: 30 mm.
- Nominal clearance from comb top to inside top cover: 10 mm.
- Actual bar span and notch positions must follow measured internal rack width and final card planes.
- The retainer must contact only the intended bare card-edge regions, not components, solder joints or conductors.

## Vertical budget

Using the corrected 50 mm card height:

- Card above fully seated datum: 50.0 mm.
- Retainer thickness: 5.0 mm.
- Top-cover clearance: 10.0 mm.
- Reserved above seating datum: **65.0 mm**.

Estimated remaining internal height below the seating datum:

| Internal clear height | Remainder below seating datum |
|---:|---:|
| 85.9 mm | 20.9 mm |
| 86.5 mm | 21.5 mm |
| 86.9 mm | 21.9 mm |

That remainder must accommodate the connector's vertical projection below the seating datum, MAINBOARD thickness (1.6 mm), support/bracket height, fastener heads, underside solder/lead protrusions and tolerances. It is not all available for standoffs.

## Connector dependency

The 805 16P connector remains a placeholder. Seller-level overall dimensions do not establish its vertical projection from the MAINBOARD plane to the card seating datum, insertion depth, orientation or card engagement. Measure the delivered connector or obtain a controlled drawing before freezing the stack.

Do not assume the previous 16 mm socket projection or 18 mm card seating datum is verified.

## MAINBOARD mounting

- MAINBOARD candidate outline remains 140 × 170 mm, 1.6 mm thick.
- Do not add or freeze mounting holes from the 2U external dimension alone.
- Determine support locations and height from the actual chassis floor, connector projection, solder clearance and full card stack.
- Keep support hardware clear of copper, connector tails and service access.

## Required measurements before release

1. Actual internal clear height at the MAINBOARD location.
2. Actual 805 connector projection and card seating/insertion depth.
3. Actual MAINBOARD support/bracket installed height.
4. Underside lead/solder envelope and floor clearance.
5. Final 50 × 200 mm card outline, both-face component keepouts and card plane.
6. Retainer bar position, notches, end supports and removal path.
7. Full card insertion/extraction path with all cards installed.

## Disposition

- Corrected 50 × 200 mm card envelope: binding.
- 2U vertical budget: recalculated provisionally.
- Connector vertical projection: unverified.
- MAINBOARD support/mounting coordinates: not released.
- Full mechanical fit: not passed.
- No PCB geometry or copper changed by this study.
