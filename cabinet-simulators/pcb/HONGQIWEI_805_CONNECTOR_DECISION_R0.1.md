# HONGQIWEI 805 CARD-EDGE SOCKET — connector decision update R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Authority: user clarification 2026-12-07.

## User-specified connector family

The user identifies the cabinet-card/backplane socket as the **HONGQIWEI 805 series, 3.96 mm pitch**, sourced from AliExpress. Treat this as the preferred connector family for the cabinet card and MAINBOARD mechanical interface. This replaces the earlier 2.54 mm provisional connector datum and generic J1 socket placeholder.

A current web listing matching the description is titled “805 Series 3.96mm Pitch PCB Slot Solder Card Edge Connectors 8-72 Pin 16styles Wholesale” and is associated with HONGQIWEI Components Store on AliExpress:
- Product listing/reference: https://dipscout.com/product/805-series-3-96mm-pitch-pcb-slot-solder-card-edge-connectors-8-72-pin-16styles-wholesale-i3256805968019083
- AliExpress item identifier reported by a listing mirror: 1005006154333835
- Product family offers multiple pin-count variants; this listing alone does not establish which exact variant the user intends to buy.

## What is fixed

- Manufacturer/store family: HONGQIWEI 805 series.
- Nominal pitch: 3.96 mm.
- Application: vertical cabinet daughtercard mating with a socket on the horizontal MAINBOARD/backplane.
- This family is the design target; do not revert to 2.54 mm CONNFLY generic headers or EDAC 306 unless the user changes the decision.

## What remains OPEN — do not guess

Before freezing the PCB footprint and card contact geometry, confirm:
1. exact contact-count variant (e.g. 8P or 16P);
2. whether contacts engage one or both faces of the daughtercard, and the exact contact numbering/orientation;
3. slot width / accepted PCB thickness;
4. body dimensions, mounting-tail spacing, board-to-card insertion depth and retention geometry;
5. exact AliExpress listing/option or manufacturer drawing for the selected variant.

The current electrical card interface uses eight signal/power conductors: +12V, -12V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT and AGND. The earlier “physical 2×8” description is not automatically equivalent to a 16-contact 805 connector. Do not assume 16P means two rows of eight or that an 8P version can serve two card faces without checking the actual drawing.

## PCB consequences

- MAINBOARD must carry four identical 805-series socket footprints, with exact pin numbering mirrored consistently across all four slots.
- Daughtercard copper contact pattern, edge bevel/chamfer, thickness and insertion depth must match the chosen 805 socket drawing.
- No final edge-contact artwork, card outline or 1:1 fabrication print until the exact option and mechanical dimensions are confirmed.
- The existing 2.54 mm footprint proposal is superseded and must not be used.
- Any single-sided/home-etched limitation must be reconciled with the actual 805 contact construction. If contacts engage both card faces, define how both faces are finished and how interconnects are achieved without assuming plated through holes.

## Release status

Family and pitch: user-selected.
Exact orderable variant and mating geometry: OPEN.
Footprint: NOT FROZEN.
Fabrication artwork: BLOCKED pending variant/drawing confirmation.
