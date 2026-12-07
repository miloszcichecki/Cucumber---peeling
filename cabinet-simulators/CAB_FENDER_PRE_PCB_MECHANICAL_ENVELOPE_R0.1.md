# CAB-FENDER — pre-PCB mechanical envelope R0.1

Date: 2026-12-07  
Branch: `cab-fender-twin-bassman`  
Status: **dimensioned engineering proposal for PCB entry; connector mating finish and final chassis purchase remain acceptance checks.**  
Applies to: first Fender Twin/Bassman dual-simulation card and its cabinet backplane.

## 1. Design intent and orientation

- 2U, 19-inch rack enclosure.
- Cabinet cards are vertical and top-loaded. Each card is inserted downward into a card-edge socket mounted on a horizontal backplane PCB section.
- Card service is from above: disconnect power, remove top cover, unscrew/remove the shared top retention bar, then lift the selected card vertically. No front-panel removal and no hot-swap.
- No full-height side guide rails. The bottom card-edge socket establishes the seated datum; the shared top bar restrains the upper card edge.
- All THT components on a cabinet card are to be placed on the same face where practical. The opposite face remains clear of component bodies to permit close slot pitch and simplify service.
- The four cabinet slots are reserved physically, although only slot 1 is populated in the first hardware build. Slot 1 carries Twin + Bassman; positions 3–8 of the central selector remain unused until later cards are installed.

## 2. 2U reference envelope

Use the published METCASE M5920035 2U x 19-inch x 367 mm enclosure drawing as a **dimensional reference only**, not as a purchase commitment:

| Dimension | Reference |
|---|---:|
| External height | 88.0 mm |
| External width | 482.6 mm |
| External depth | 367.5 mm |
| Internal PCB-slot width | 378.5 mm |
| Internal PCB-slot height | 79.7 mm |
| Front-to-rear usable internal depth | 358.6 mm |

The 79.7 mm internal PCB-slot height is the controlling vertical envelope for this proposal. If a different chassis is selected or fabricated, its measured internal vertical clearance must be at least 79.7 mm or the card height must be recalculated. Do not use nominal 88.9 mm 2U height as the internal clearance.

Reference drawing: METCASE M5920035, engineering drawing issue 2 (2025-02-07), Detail B. The manufacturer's product page also lists 88 x 482.6 x 367.5 mm and provides 2D/3D CAD files.

## 3. Vertical stack-up and card height

The candidate card-edge socket is Yamaichi PS44, 2.54 mm pitch, 1.6 mm card thickness. The catalogue drawing gives approximately 11.0 mm socket body height and a 6.6 mm card-contact/insertion region. These are used as conservative layout dimensions pending confirmation against the exact order code and a physical sample.

| Stack element | Allowance |
|---|---:|
| Internal vertical envelope | 79.7 mm |
| Metal base plate below backplane | 1.5 mm |
| Backplane standoffs above base plate | 5.0 mm |
| Backplane PCB thickness | 1.6 mm |
| Card-edge socket body above backplane | 11.0 mm |
| Shared top retention bar | 3.0 mm |
| Screw-head/fastener allowance | 2.0 mm |
| Top-cover clearance | 2.0 mm |
| **Remaining exposed card height above socket body** | **53.6 mm** |

Card PCB height includes the portion that enters the socket. With 6.6 mm insertion/contact engagement, the theoretical total PCB height is approximately 60.2 mm. Apply a practical tolerance/service margin and set the **maximum card PCB height target to 58.0 mm**.

Check:
- exposed card above socket body = 58.0 − 6.6 = 51.4 mm;
- total occupied height = 1.5 + 5.0 + 1.6 + 11.0 + 51.4 + 3.0 + 2.0 + 2.0 = 77.5 mm;
- remaining vertical margin = 79.7 − 77.5 = 2.2 mm.

The top retention bar must contact only a dedicated bare PCB retention land, never components, solder joints or test points. The card can be lifted out after the top cover and bar are removed; the 6.6 mm engagement length is the minimum vertical disengagement travel, and the open top provides that travel.

**Mechanical target: card height 58.0 mm maximum**, measured from the bottom card edge to the top retention land. Do not increase it without revising the stack-up.

## 4. Card depth and outline target

The electrical card contains five DIP14 sockets, 67 filter resistors, 26 signal capacitors, local decoupling and two complete filter circuits. A 90 mm depth envelope is unnecessarily restrictive for practical THT placement and test access.

Set the pre-layout envelope target to:

- **Cabinet card PCB: 120.0 mm (front-to-rear depth) × 58.0 mm (vertical height).**
- PCB thickness at the edge interface: 1.6 mm nominal, subject to the selected socket's tolerance.
- Reserve a clear 8 mm-wide top retention land.
- Reserve the bottom card-edge contact region and key/notch area strictly to the selected socket drawing.
- Keep component bodies, trim access and test points inside the 120 × 58 mm outline. A final small outline adjustment is permitted during placement if required, but the 58 mm height limit is fixed by the 2U stack-up.

The 120 mm depth is a PCB-placement envelope, not a claim that the component placement has already been routed. The next PCB-layout step must verify all 98 fitted signal components, DIP sockets, mounting clearances and test access inside this outline before routing.

## 5. Cabinet card spacing and retention

- Target cabinet-card slot pitch: **25.0 mm**.
- Four card positions therefore occupy 75 mm between the first and fourth slot centerlines; reserve a 100 mm-wide cabinet-card bank including edge margin.
- The 1.6 mm card is inserted with all component bodies on the same face. Keep maximum component projection to approximately 12 mm from the PCB face; the opposite face is kept clear. This leaves nominal clearance to the next card's back face at 25 mm pitch.
- Keep a clear strip along the upper edge for the common retention bar; no component, trim pot or test clip may enter that strip.
- Use local anti-wobble features only if the physical prototype demonstrates a need. They must not become tall side guides or obstruct vertical extraction.
- The retention bar is fixed to chassis structure, not to the backplane PCB or connector solder tails.

## 6. Segmented cabinet backplane and base plate

Do not make one large home-etched cabinet backplane PCB.

Use:
1. One common metal base plate, nominal **110 × 145 × 1.5 mm**, fixed to the chassis floor or suitable chassis supports.
2. Four separate, identical, single-slot backplane PCB strips, nominal **25 × 140 × 1.6 mm**, one per future cabinet-card slot.
3. One card-edge socket per strip.
4. One keyed/polarized interconnect from each strip to the cabinet power/audio distribution board or harness.
5. Standoffs of 5.0 mm between the metal base plate and each backplane PCB strip.

This keeps each home-etched backplane section small and replaceable. The four strips mount side-by-side at 25 mm slot pitch on the common metal base plate. Their external mounting datum and connector orientation are identical. The distribution harness/board is separate; do not rely on mechanical contact or the metal base plate for signal-ground continuity.

The 25 × 140 mm strip is a packaging target. Confirm the socket terminal footprint, mounting holes and keyed harness footprint fit before artwork. If the chosen socket footprint needs more than 25 mm strip width, widen all four strips equally and recalculate the cabinet bank width.

## 7. Edge socket candidate and interface budget

Candidate family: **Yamaichi PS44**, 180-degree through-hole card-edge connector, 2.54 mm pitch:
- accepts nominal 1.6 mm PCB;
- 3 A rated contact current;
- 500 mating cycles stated for the specified board thickness;
- gold-over-nickel socket contacts;
- 28-contact variant listed with approximately 56.77 mm overall length.

Candidate order-code pattern for the 28-contact / 14-pair solder-dip version is PS44-44D-1411. Treat this as a candidate, not an order-ready part number, until Yamaichi/distributor confirms the exact code, current drawing and availability.

### 7.1 Logical pin budget per dual-simulation card

| Function | Contacts |
|---|---:|
| +12 V duplicated | 2 |
| −12 V duplicated | 2 |
| Power 0 V duplicated | 2 |
| Twin input | 1 |
| Twin output (after its 680 Ω isolator) | 1 |
| Bassman input | 1 |
| Bassman output (after its 680 Ω isolator) | 1 |
| Analogue signal return, Twin | 1 |
| Analogue signal return, Bassman | 1 |
| **Used contacts** | **12** |
| **Reserved contacts in a 28-contact connector** | **16** |

The 16 spare contacts are intentional expansion margin; allocate them later to extra returns/guards, module identification, diagnostics or future control signals. Do not silently consume them during routing.

The two duplicated contacts per supply rail are a conservative distribution arrangement. At the present five-TLE2074 card load, the connector's stated 3 A/contact rating is far above expected current; final pin allocation still requires a rail-current and return-path check for all four populated cards.

### 7.2 Critical DIY edge-finger acceptance check

The PS44 socket uses gold-plated contacts. The card-edge PCB finish and thickness must be compatible with the actual contact system. Toner-transfer copper alone is not an acceptable finished mating surface. Before freezing the card fingers:
- obtain written confirmation that the selected socket permits the proposed card-pad finish, or select a connector compatible with a tin-finished DIY edge;
- otherwise use professionally fabricated gold fingers for the card edge while retaining DIY fabrication for the rest of the board, or choose a non-edge connector interface;
- make and test a small contact coupon with the actual socket before committing the full card PCB.

Do not draw final card-edge pads from a generic footprint or assume HASL/tinned copper is acceptable without confirmation.

## 8. What is now fixed for PCB entry

- 2U reference vertical envelope: 79.7 mm minimum internal PCB height.
- Cabinet card maximum height: 58.0 mm.
- Cabinet card depth target: 120.0 mm.
- Card thickness target: 1.6 mm at the edge connector.
- Four cabinet slots, 25.0 mm pitch.
- Common top retention bar; no full-height side guides.
- Common metal base plate target: 110 × 145 × 1.5 mm.
- Four identical small backplane strips: 25 × 140 × 1.6 mm, one slot per strip.
- Logical per-card pin budget: 12 used + 16 reserved in a 28-contact candidate interface.

## 9. Remaining acceptance checks before final card-edge artwork

1. Confirm the actual chassis internal height and base-plate mounting arrangement against the chosen enclosure or fabricated chassis. The 79.7 mm figure is the design reference, not a universal property of all 2U cases.
2. Confirm exact PS44 order code and current mechanical drawing; verify the socket can be sourced.
3. Confirm card-pad finish compatibility with DIY fabrication or select a professional edge-finger finish / alternate connector.
4. Verify the 120 × 58 mm component placement envelope in PCB CAD before routing. If component fit fails, increase depth first; do not exceed 58 mm height.
5. Check the four 25 × 140 mm backplane strips, their keyed harnesses, mounting holes and connector tails against the metal base plate in a mechanical drawing.
6. Verify retention bar contact land, screw locations, cover clearance and card extraction with a 1:1 mechanical mock-up.

After these checks, the mechanical and interface definition is ready for native schematic capture and PCB placement/routing. This document does not claim that a PCB has been laid out, routed or DRC-checked.
