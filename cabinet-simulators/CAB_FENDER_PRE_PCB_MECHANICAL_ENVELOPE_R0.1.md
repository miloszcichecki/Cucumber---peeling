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

## 3. Vertical stack-up and card height — provisional pending connector geometry

The earlier stack-up used the Yamaichi PS44 socket dimensions (approximately 11.0 mm body height and 6.6 mm insertion region). That 28-contact candidate has now been withdrawn, so **those connector dimensions and the derived 58.0 mm card-height limit are not frozen**.

The reference chassis internal PCB-slot height remains 79.7 mm. The provisional allowances previously used were:

| Stack element | Provisional allowance |
|---|---:|
| Internal vertical envelope | 79.7 mm |
| Metal base plate below backplane | 1.5 mm |
| Backplane standoffs above base plate | 5.0 mm |
| Backplane PCB thickness | 1.6 mm |
| Edge-socket body and mating region | OPEN — depends on selected connector |
| Shared top retention bar | 3.0 mm |
| Screw-head/fastener allowance | 2.0 mm |
| Top-cover clearance | 2.0 mm |

The earlier 58.0 mm card height and 2.2 mm remaining margin were calculated using the withdrawn PS44 geometry and a 2.0 mm cover allowance. They are withdrawn as a height calculation. The new design reserves at least **5.0 mm clearance above the installed retention bar and its fasteners**; card height must be recalculated after the vertical socket and bar cross-section are selected.

The newly identified KYOCERA AVX 9159-7X0 tin-contact family is not yet a replacement for the stack-up: it is specified for linear/coplanar PCB mating, and its suitability for the required perpendicular vertical daughtercard/backplane arrangement has not been established. Do not use its 11 mm body length as a vertical socket-height allowance.

Once a connector suitable for the actual vertical card orientation is selected, recalculate:
- connector body height above the backplane;
- card insertion/contact depth and extraction travel;
- exact card-edge datum and fully seated position;
- top retention land position and clearance to cover;
- the resulting maximum PCB height.

Until then, keep 58 mm as a conservative placement placeholder only. Do not release the card outline or top retention geometry as fabrication-frozen.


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

## 6. Cabinet backplane and base plate

The cabinet family uses **one common backplane PCB for all four cabinet-card slots**. Do not split it into four independent one-slot strips: the four card sockets and their cabinet-family signal/power distribution belong on one manageable home-etched board.

Use:
1. One common metal base plate, nominal **110 × 145 × 1.5 mm**, fixed to the chassis floor or suitable chassis supports.
2. One cabinet backplane PCB, preliminary envelope **100 × 140 × 1.6 mm**, carrying four card-edge sockets.
3. Four socket centerlines at **25.0 mm pitch**, giving 75 mm between the first and fourth centerlines and a nominal 100 mm-wide cabinet-card bank including edge margins.
4. A separate keyed/polarized interconnect from the cabinet backplane to the system power/audio distribution or selector/interface board.
5. Standoffs between the metal base plate and backplane PCB; retain the provisional 5.0 mm height only until the exact socket footprint and solder-tail clearance are checked.

The 100 × 140 mm board is a packaging target, not a routed layout. It must accommodate four socket footprints, mounting holes, connector tails, the keyed distribution connection, clearances and practical hand-etching margins. If placement does not fit, increase the backplane outline or base plate before reducing socket spacing below the component/extraction clearance requirement.

Microphone and OUTPUT/utility functions use **separate backplane PCB sections**. They are not required to share the cabinet backplane's connector family, contact count or electrical pinout. Use short keyed/polarized interconnects between the separate backplane sections and the system distribution/interface board. Do not rely on the metal base plate for signal-ground continuity.

## 7. Cabinet edge socket and 12-contact interface

The previous Yamaichi PS44 28-contact proposal is **withdrawn**. It is unnecessarily large for the current cabinet-card interface.

### 7.1 Logical contact budget per dual-simulation card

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
| **Total required** | **12** |
| **Deliberate spare contacts** | **0** |

These are twelve electrical contacts/nets, not twelve pairs plus another reserve bank. The previous proposal for 16 spare contacts is deleted. This 12-contact budget is the cabinet-family interface for each dual-simulation card. It is not a pinout standard imposed on microphone or utility cards.

The duplicated supply and power-return contacts remain in the budget. Before freezing pin numbering, verify current sharing, contact ratings, return-current paths and adjacency to low-level audio signals. If that analysis shows a need for more contacts, revise the budget explicitly rather than adding an arbitrary reserve.

### 7.2 Connector selection and DIY contact finish

No exact cabinet socket is frozen yet. Select a real 12-contact (or electrically equivalent 12-net) socket that:
- accepts the actual card thickness, targeted at 1.6 mm;
- has a suitable through-hole/backplane mounting arrangement if practical;
- fits the 25 mm slot pitch and 2U vertical stack;
- has a contact plating system compatible with the card-edge finish we can reliably produce;
- has a datasheet defining finger geometry, insertion depth, chamfer, keying and pin numbering.

The earlier Yamaichi PS44-44D-1411 28-contact candidate is rejected for this 12-contact cabinet interface.

Tin-finished DIY edge pads remain an allowed design direction, but **compatibility is not yet proven**. A quick market scan found 12-contact, single-sided, 1.57 mm through-hole EDAC connector variants, but the listed mating contacts are gold plated; that does not establish suitability for tin-plated card fingers. A better tin/tin candidate has been identified: KYOCERA AVX 9159-7X0, including a 12-contact open-side variant (order code 009159012761916). Its datasheet explicitly permits tin-plated pads and tin-plated BeCu contacts, accepts 1.5 ± 0.15 mm PCB, and rates the 10–12 contact versions at 1.5 A/contact with 20-cycle tin-plating durability. Mouser Poland lists this exact 12-contact tin-plated variant. However, the manufacturer classifies 9159-7X0 as coplanar/linear, so it is NOT the correct orientation for our perpendicular vertical daughtercard into horizontal backplane. Do not select it for the cabinet card.

A geometrically correct family candidate is KYOCERA AVX 9159-650, vertical dual-row top-entry, available in 4–12 positions and explicitly designed for a perpendicular daughtercard inserted from above. Its 12-position version is rated 1.25 A/contact. A related 12-position orderable part is listed by DigiKey Poland, but the mating nose is gold-plated (tin is only on tails), and the connector is SMT. This conflicts with the preferred tin/tin DIY edge finish and THT preference, so it is a geometry candidate only, not selected. The exact 12-position vertical model, board footprint, contact plating, DIY solderability and mechanical stack must be confirmed before adoption. Therefore:
- do not assume gold-to-tin or tin-to-tin compatibility without the connector manufacturer's finish specification;
- prefer a socket explicitly offered with tin-plated mating contacts if a suitable 12-contact THT version can be sourced;
- otherwise compare professionally applied edge fingers or a different connector architecture;
- make a contact coupon and test insertion/contact resistance after selecting the actual socket.

Toner-transfer copper alone is not a durable contact finish. Tinning the pads is possible as a fabrication process, but the resulting thickness, flatness, adhesion, oxidation and wear must be checked against the selected socket. Do not use ordinary uneven HASL or hand-applied solder as an assumed precision edge finish.

## 8. What is now fixed for PCB entry

- 2U reference vertical envelope: 79.7 mm minimum internal PCB height, subject to the actual chassis.
- Cabinet card height placeholder: 58.0 mm, not frozen until the final vertical connector geometry is selected.
- Cabinet card depth target: 120.0 mm.
- Card thickness target: 1.6 mm at the edge interface, subject to the selected socket.
- Four cabinet slots at 25.0 mm pitch.
- One cabinet backplane PCB for all four slots, preliminary target 100 × 140 × 1.6 mm.
- Separate microphone backplane and separate OUTPUT/utility backplane section(s); their connector counts and families will be independently sized.
- Common metal base plate target: 110 × 145 × 1.5 mm.
- Cabinet-card interface: 12 required electrical contacts per dual-simulation card, with no arbitrary 16-contact reserve.
- Common top retention bar; no full-height side guides.


## 9. Remaining acceptance checks before final card-edge artwork

1. Confirm the actual chassis internal height and base-plate mounting arrangement against the chosen enclosure or fabricated chassis. The 79.7 mm figure is the design reference, not a universal property of all 2U cases.
2. Select and verify a 12-contact cabinet socket; the 28-contact PS44 proposal is withdrawn. Confirm availability, board thickness, THT footprint, current rating and exact mechanical drawing.
3. Confirm card-pad finish compatibility with the chosen socket. Tin-plated pads are permitted as a candidate, but require manufacturer compatibility evidence and a physical coupon test.
4. Verify the 120 × 58 mm component placement envelope in PCB CAD before routing. If component fit fails, increase depth first; do not exceed 58 mm height.
5. Check the single 100 × 140 mm four-slot cabinet backplane, four socket footprints at 25 mm pitch, mounting holes and distribution connector against the 110 × 145 mm base plate.
6. Define independent connector/pin budgets for microphone and OUTPUT/utility backplanes after their circuits are known.
7. Verify retention bar contact land, screw locations, cover clearance and card extraction with a 1:1 mechanical mock-up.

After these checks, the mechanical and interface definition is ready for native schematic capture and PCB placement/routing. This document does not claim that a PCB has been laid out, routed or DRC-checked.


## 10. Top retention bar — user mechanical clarification (2026-12-07)

- Reserve **at least 5.0 mm free vertical clearance above the complete installed retention-bar/fastener envelope to the inside of the top cover**. The former 2.0 mm cover clearance is rejected as too tight.
- The preferred first-build solution is one simple aluminium flat bar/strip with slots or notches machined to clear/engage the four cabinet cards. It should be manufacturable with ordinary home workshop operations; do not make a 3D-printed part a prerequisite.
- Keep the design adaptable: the single bar may later be split into three or four shorter pieces if assembly/service or machining makes that simpler. Both configurations should use the same card retention datum.
- Each card must have a defined top retention land. The bar contacts only this land, not components, solder joints, test points or connector tails.
- The PCB retention land must be **bare FR-4/copper-free**: no copper, tracks, pours, pads, vias or solder joints on either face in the complete bar-contact footprint plus manufacturing/tolerance margin. Prefer soldermask-free FR-4 in the actual contact patch. The exact land width/height and bar-notch profile remain open until the bar cross-section and card spacing are dimensioned.
- The bar is a hold-down/anti-lift restraint, not a lever to force a misaligned card into its connector. Card must be fully seated in the edge socket before the bar is secured; use only light retention force.
- Select aluminium flat-bar thickness/width, slot depth, notch width, screw positions and any insulating interface only after the actual connector/card height and 2U stack-up are frozen. Deburr and round all edges near FR-4.


## 11. Corrected common comb-bar and connector geometry — user clarification (2026-12-07)

- Common retainer geometry: one horizontal aluminium flat bar spanning the four vertical cards, lying on its broad face. Cut shallow grooves into that broad face; the upper edge of each card enters a groove. This is a comb-like anti-wobble/anti-lift feature, not a bar standing vertically against the PCB face.
- Illustrative workshop approach only: 5 mm bar thickness with roughly 2 mm-deep grooves. Groove width must be derived from the measured PCB thickness (currently 1.6 mm provisional) plus suitable insertion clearance; do not freeze dimensions from the example. Deburr/round groove edges and ensure the bar cannot scrape copper or force a misaligned card into its socket.
- PCB keepout: default to a 5 mm-wide copper/component-free band measured down from the card's **top edge**, extending along the full card depth (nominal 120 mm). Keep both faces clear of tracks, copper pours, pads, vias, components, test points, solder joints and protruding leads in the band; bare FR-4 is preferred at actual groove contact.
- Layout alternative if necessary: a single centered engagement segment about 50 mm long along the card depth, with the rest of the top-edge length available for components. Use only if mechanical testing confirms adequate anti-wobble restraint; keepout then follows the actual groove/contact segment and tolerance margin.
- Retain the distinct minimum 5 mm vertical clearance from the installed bar/fasteners to the inside of the top cover.
- Connector orientation is open: a top-entry vertical socket is not mandatory. A horizontal, vertical, angled or API-500-like card-edge connector may be used if insertion/removal, contact reliability, current rating, mechanical support, board thickness/finish and the 2U service envelope all pass. Re-evaluate the earlier AVX 9159-650 only as one candidate, not as the required geometry. Do not assume 9159-7X0 is suitable without confirming its actual mating and mounting arrangement against this revised layout.
- Re-open the connector shortlist across TME first and other Polish distributors only for documented gaps. Compare real datasheets and orderable part numbers; do not select by orientation label alone.


## 12. Fixed socket mounting arrangement — clarified 2026-12-07

- The cabinet backplane PCB is mounted flat/horizontally.
- The edge-card socket is mounted on that horizontal PCB with its card-entry slot facing upward. The socket is not mounted on a vertical backplane and is not tilted.
- The daughtercard is vertical in service and is lowered straight down by its bottom edge into the upward-facing socket. It is lifted straight up for removal after the common top comb bar is removed.
- The connector family may be selected freely, but its actual body/contact geometry must support this exact arrangement. Catalogue words such as “vertical” or “horizontal” are not sufficient: inspect the manufacturer's mechanical drawing and 3D model.
- The bottom socket supplies electrical contact and lower-card support; the shared aluminium comb bar engages the top edge and limits rocking/lift. The bar must not force a misaligned card into the socket.
- Recalculate the vertical stack-up using the selected socket's actual height above the horizontal backplane, card insertion depth, and extraction travel. The 58 mm card height remains provisional until then.

## 13. Superseding physical card interface — 2×8 (2026-12-07)

This section supersedes Section 7's former 12-contact budget. The cabinet card interface is physically 2×8. One 8-contact row is used and the other row is NC. The active row carries +12 V, −12 V, PWR_0V, Twin IN, Twin OUT, Bassman IN, Bassman OUT and separate AGND. Do not carry duplicated supply/return contacts or separate Twin/Bassman return contacts under the old 12-net budget. The connector must be checked for actual 2×8 geometry, vertical card insertion into the horizontal backplane, card thickness, contact finish, THT/home-assembly compatibility and 2U stack-up. The 2×8 grounding rules and open AGND↔PWR_0V star-point decision are defined in CAB_FENDER_2X8_INTERFACE_AND_GROUNDING_R0.1.md. Existing 12-contact dimensions/connector candidate assumptions are not a fabrication basis.
