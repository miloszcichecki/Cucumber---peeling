# CAB-FENDER — DIY PCB fabrication and card-edge connector constraints R0.1

Date: 2026-12-07
Branch: cab-fender-twin-bassman
Status: binding user requirements; connector selection remains OPEN.
Scope: first Fender Twin + Bassman dual-simulation card and its backplane.

## 1. Binding PCB fabrication method

- The daughtercard and backplane are intended to be fabricated at home by toner transfer and chemical etching.
- **Copper is present on one PCB face only.** No double-sided copper boards, no plated-through holes, and no design that depends on plated vias.
- The card PCB is single-sided copper even if components are installed on both faces.
- Through-hole components may be mounted on either face where placement benefits; component-side placement is not restricted to one face.
- Electrical transitions between routes that cannot remain on the copper face use simple soldered wire links/jumpers or component leads. Keep the number of links modest and document each one in the assembly drawing.
- No hidden second copper layer, via stitching, or reliance on soldermask/industrial board finishes.
- Prefer THT passives and DIP ICs in sockets. Keep the R0.7 validated electrical topology and values unchanged.
- Track width, clearance, pad annular ring and drill sizes must be chosen for the actual toner-transfer process, home drill accuracy and etching tolerance—not generic industrial PCB defaults.
- Provide accessible test points and clear polarity/orientation markings.

## 2. Component placement on two faces

- Components may be mounted on either face of the single-sided laminate.
- This is a placement freedom, not permission to put copper tracks on both faces.
- Before placement is frozen, define which face is the copper/solder face and which is the main component face. If a THT component is mounted on the copper face, its body and lead-forming must be checked against soldering access, neighbouring card clearance and the top-comb keepout.
- DIP14 sockets and tall components must be arranged so they do not foul the neighbouring card at the planned slot pitch. A 1:1 cardboard/laminate mock-up is required before freezing the card pitch.
- The 5 mm top-edge comb-bar keepout already defined in the mechanical envelope remains in force on both faces.

## 3. Edge connector contact-count policy

The current electrical pin budget is 12 required contacts per Twin + Bassman card:
- +12 V ×2
- −12 V ×2
- power 0 V ×2
- Twin IN, Twin OUT
- Bassman IN, Bassman OUT
- analogue return Twin
- analogue return Bassman

Connector selection policy:
1. Prefer exactly 12 positions if mechanically and electrically suitable.
2. A 14-position connector is acceptable if the 12-position option is unavailable or not meaningfully cheaper/better; two contacts may remain unused.
3. A 16-position connector is acceptable on the same basis; up to four contacts may remain unused.
4. Do not select a larger connector merely to obtain arbitrary future reserves. Any unused positions must be shown as NC in the pinout and must not be tied to ground or power.
5. Compare actual single-unit price, minimum order quantity, shipping, availability in Poland/EU, contact finish, current rating and mounting geometry. Do not use list price alone.
6. Re-check the duplicated rail/return current-sharing budget against the exact selected contact rating before freezing the pinout.

## 4. Contact finish — no professional PCB plating

- Professional hard-gold PCB fingers are explicitly rejected for this home-built card.
- Do not design around an assumption that ordinary HASL or hand-applied solder is a precision card-edge finish.
- Home-tinned edge pads may be investigated only if the selected socket manufacturer explicitly permits tin-plated card pads and the actual DIY process can produce a flat, adherent, repeatable contact surface.
- Bare copper is not an acceptable released contact finish because oxidation and wear can make contact resistance unstable.
- If a compatible, economical tin-contact socket cannot be sourced, stop treating DIY card-edge fingers as mandatory and compare a different separable connector architecture that can be soldered at home.
- A contact coupon and physical insertion/contact-resistance test are mandatory before selecting any home-tinned edge-pad solution. Do not release the card artwork based on an untested assumption.

## 5. Connector geometry remains fixed

The mechanical arrangement is not changed by the fabrication update:
- Backplane is horizontal and flat.
- Socket sits on the horizontal backplane with its card-entry slot facing upward.
- Daughtercard is vertical and is lowered straight down into the socket, then lifted straight up for service.
- Connector manufacturer's dimensional drawing and 3D model must prove this exact mating geometry. Catalogue labels such as “vertical” or “horizontal” are not sufficient.
- No hot swap; power is disconnected before card insertion/removal.
- The existing top aluminium comb bar and its 5 mm top-edge keepout remain binding.

## 6. Connector research notes — not selected

- EDAC 333/305 catalogue variants found in common distribution listings are generally gold-plated at the mating contacts. They are not approved for home-tinned card fingers without explicit manufacturer confirmation.
- **Promising exact-size candidate: EDAC 357-012-420-202.** Distributor specifications identify it as 12 contacts (2 × 6), dual-readout, 3.96 mm pitch, 5.08 mm row spacing, through-hole solder tails, top-opening, and tin contact finish; it accepts 1.37–1.78 mm daughtercards. The manufacturer drawing gives a 12.01 mm body height and 46.79 mm overall length. This geometry appears compatible with the fixed top-entry arrangement and the nominal 1.6 mm card.
- Important finish caveat: EDAC's generic 357-series page describes the normal series finish as gold on the mating area and tin on tails, while the 357 ordering guide says contact codes beginning with 4 denote overall tin-lead plating. The exact 420 code is listed by DigiKey as tin, but some distributors incorrectly/ambiguously list the same part as gold. Before selection, obtain written confirmation from EDAC or a distributor that the actual supplied 357-012-420-202 has tin/tin-lead mating contacts (not gold) and clarify whether the finish contains lead.
- DigiKey EU shows the 357-012-420-202 as orderable with a 25-piece manufacturer pack at about €2.17 each before VAT; no stock and manufacturer lead time shown as 9 weeks. That MOQ makes the apparent unit price less attractive for a single prototype. A 1-piece local/EU source and exact availability still need checking.
- The 357 family ordering guide allows dual-row contact counts including 12, 14 and higher. If 12-position 420-202 is unavailable or MOQ is prohibitive, investigate 357-014-420-202 and 357-016-420-202; do not assume those variants are stocked or cheaper.
- E-tec ECC family documentation lists 4–120 contact counts and a 1.57 mm card, but the identified finish is gold over nickel in the contact area; it does not solve the home-tinned contact requirement.
- KYOCERA AVX 9159-7X0 has tin-contact variants but the known family configuration is coplanar/linear, not yet proven compatible with the required perpendicular vertical daughtercard into horizontal backplane.
- KYOCERA AVX 9159-650 is a perpendicular top-entry family but its known mating contact is gold plated and it does not meet the preferred DIY tin/tin contact requirement.
- This EDAC candidate is not yet selected. Do not freeze the footprint, finger artwork or card height until exact finish, availability, mechanical drawing and a physical contact coupon are verified.

## 7. Release gates

Before the cabinet card is called fabrication-ready:
1. Select an orderable 12-, 14- or 16-position socket with verified top-entry geometry and compatible contact finish.
2. Verify its datasheet dimensions, PCB thickness range, contact spacing, pin numbering, current rating, mounting-hole/lead layout and availability.
3. Freeze the exact 12-net pinout plus any NC contacts.
4. Make and test a contact coupon if home-tinned card fingers are used.
5. Complete component placement on both faces while preserving single-sided copper.
6. Complete routing, wire-link schedule, drill drawing and toner-transfer design rules.
7. Perform electrical ERC/DRC-equivalent checks, continuity checks and a physical fit test. Do not claim industrial DRC or fabrication release without the corresponding CAD checks.
8. Preserve the validated R0.7 simulation baseline; any electrical topology/value change requires revalidation.


## 8. Procurement priority and single-piece sourcing — user decision 2026-12-07

Binding purchasing order:
1. TME, Poland.
2. Any other supplier physically operating/selling in Poland.
3. EU distributor.
4. China or import outside the EU only as a last resort, after total landed cost is compared.

- Prefer buying one or a few pieces. Do not select a part whose apparent low unit price depends on buying a full manufacturer pack, bag or reel.
- Check minimum order quantity, order multiple, manufacturer pack quantity, shipping, VAT/duties and actual availability before comparing unit prices.
- A single-piece listing is preferred even if its unit price is somewhat higher than a bulk pack, provided the total delivered cost is lower.
- Component placement preference: fit all components on one face wherever practical. The opposite face is allowed only for a small number of components when a single-face layout would otherwise be unreasonable or electrically/mechanically inferior. Do not use two-face placement as the default density strategy.

## 9. Connector sourcing snapshot — 2026-12-07 (not a purchase approval)

### 9.1 TME, Poland

- No suitable 12-position, top-opening, THT card-edge socket with confirmed overall tin mating contacts and single-piece ordering was found in the TME catalogue snapshot.
- TME lists TE Connectivity 8-5530843-6 / TME symbol 855308436-TEC: 12 positions, THT, 3 A, 2.54 mm pitch, gold-plated contacts; however TME currently displays a minimum order quantity of 17. It fails both the contact-finish preference and single-piece criterion. Do not select it.
- TME's EDAC card-edge family page lists several gold-plated parts, but no matching 12/14/16-position overall-tin top-entry THT variant was identified.

### 9.2 Exact 12-position EDAC candidate

- EDAC 357-012-420-202 remains the best electrical/mechanical match identified: 12 contacts, dual row, 3.96 mm pitch, 5.08 mm row spacing, top opening, THT solder tails, nominal 1.57 mm card; drawing shows 12.01 mm body height and 46.79 mm overall length.
- EDAC's 307/357 ordering guide states that overall-tin contacts are specified by changing the first digit of the contact code from 5 to 4. Therefore code 420 is the intended overall-tin variant of the 520 contact geometry. The manufacturer drawing for the exact 420-202 part confirms its pin/tail geometry.
- DigiKey identifies 357-012-420-202 as tin-contact, but lists a manufacturer standard pack of 25, no stock and approximately 9-week factory lead. This fails the user's single-piece preference unless a distributor can break the pack.
- Farnell's Ireland catalogue shows the exact 357-012-420-202 as quantity 1 orderable at approximately €7.75, but its product metadata incorrectly/contradictorily describes gold-plated contacts. Do not order until Farnell confirms in writing that the supplied item is the 420 overall-tin variant, not a 520 gold-contact substitute. A Poland-localized Farnell listing for the exact overall-tin variant has not been confirmed.
- Some other distributors also publish contradictory finish data for 420-code variants. The manufacturer's ordering guide plus exact manufacturer drawing take precedence, but supplier confirmation of the delivered finish is still a release gate.

### 9.3 14- and 16-position fallbacks

- EDAC 357-014-420-203 appears in distributor catalogues as a 14-position dual-row tin-finish part, but some listings classify it as board-edge/straddle-mount rather than the required THT top-entry socket. Do not assume it fits the horizontal backplane/top-entry geometry without its exact drawing.
- EDAC 357-016-420-202 is listed by Mouser UK/Italy as orderable in quantity 1, with approximately £10.28 / €12.22 single-piece pricing, but their displayed metadata calls the contact finish gold despite the 420 code. It is not approved until finish and exact mounting drawing are reconciled.
- EDAC 357-014-460-203 and 357-012-460-203 have inconsistent distributor data for plating and mounting style. Do not select based on reseller summaries alone.
- 14 or 16 contacts remain fallback counts only. Do not choose them merely because an individual listing looks easier to order.

### 9.4 Decision gate

Before ordering any candidate, confirm with the supplier using the complete manufacturer part number:
1. actual mating-contact finish (overall tin versus gold on mating area / tin on tails);
2. exact manufacturer drawing and mounting option;
3. order quantity 1 permitted and no hidden manufacturer-pack minimum;
4. current availability, lead time and delivered price to Poland.

No connector, footprint, card-edge artwork or card-height dimension is frozen by this sourcing snapshot.


## 10. Pause checkpoint — connector search handed back to user (2026-12-07)

Status: **PAUSED — waiting for user to identify/find the previously purchased AliExpress connector.** This is a sourcing/mechanical-selection pause only. The validated electrical R0.7 baseline and all completed simulation results remain unchanged.

### 10.1 User's latest clarification (binding)

- User has previously purchased exactly two suitable card-edge sockets/connectors for an AP500 system from AliExpress.
- The mating/contact surface was visibly bright, shiny silver-coloured, similar in appearance to chrome or nickel; it was definitely **not gold**.
- User recalls that the surface did not show the same oxidation behaviour they associate with ordinary tin, but does not know the actual coating or substrate.
- Do not infer the plating chemistry from appearance. Possible finishes may include nickel or another silver-coloured contact finish; exact manufacturer material/coating must be identified from the part marking, listing, drawing or supplier confirmation.
- The user accepts a suitable non-gold contact finish. Gold is not a requirement and should not be treated as necessary.
- The functional goal is a durable, corrosion-resistant mating interface for repeated manual card insertion/removal, with stable electrical contact. Verify contact suitability from manufacturer data where possible; appearance alone is not proof of corrosion resistance or contact life.
- User will independently search AliExpress for the previously purchased connector and may provide a link, screenshot, product name or photograph later.

### 10.2 Mechanical preference reaffirmed

- Prefer an EDAC-style card-edge socket / card-edge connector with a guided slot that receives the PCB edge. This is materially preferred over small pin-and-hole board-to-board connectors such as Harwin M20.
- Reason: the socket guides the card during vertical insertion/removal, is easier to mate, and reduces the risk of bending or damaging small exposed pins during alignment.
- Harwin M20 is **rejected as the preferred architecture** for this card. Do not revive it as the default low-cost solution.
- Preserve the existing arrangement: socket on horizontal backplane with entry slot facing upward; vertical daughtercard lowered into and lifted out of the slot; upper comb bar supports the card. No hot swap.

### 10.3 Revised connector search and acceptance order

Search connector contact counts in this exact order:
1. 12 positions
2. 14 positions
3. 16 positions
4. 18 positions
5. 20 positions

Use the smallest count that meets the 12-net electrical requirement and mechanical criteria. Do not select more contacts merely for speculative reserve capacity.

Procurement:
- Target price: **no more than PLN 20 for one socket**, ideally substantially less.
- Prefer one- or two-piece ordering, especially AliExpress if no economical Polish/EU source exists.
- Compare actual delivered cost to Poland, including shipping, VAT/import charges where applicable, MOQ and quantity breaks.
- China/AliExpress is permitted as a last resort; it is now an explicitly accepted search route because the user previously sourced this type there in two-piece quantity.

Technical acceptance:
- EDAC-style guided card-entry socket, not small exposed alignment pins.
- Correct top-entry / vertical daughtercard into horizontal backplane geometry.
- THT mounting on the backplane.
- Suitable mating-contact finish **other than gold** is acceptable. Candidate silver-coloured finish may be nickel or another coating; confirm exact material and suitability where possible.
- Card thickness range must accept the planned nominal 1.6 mm PCB.
- Obtain dimensional drawing and contact/pinout information before footprint freeze.
- Confirm rated insertion cycles, contact resistance/current rating, and corrosion/environmental claims where manufacturer information exists.
- Keep the single-sided DIY PCB, component placement, 5 mm top-edge keepout and comb-bar constraints unchanged.

### 10.4 Resume instructions

When the user returns with an AliExpress candidate:
1. Identify exact product/part number and distinguish the socket from any matching card-edge plug.
2. Check contact count, pitch, row spacing, card thickness, top-entry geometry, THT tail arrangement, body dimensions and pin numbering against the mechanical arrangement.
3. Identify the actual mating-contact finish; do not call it nickel/chrome solely from its silver appearance.
4. Check whether one or two pieces can be ordered and calculate realistic delivered cost to Poland.
5. Compare against EDAC 357 candidates and the required order 12 → 14 → 16 → 18 → 20.
6. Only then freeze connector footprint, pinout assignment, card height and backplane socket position.
7. Resume the physical component mapping and single-sided placement plan without changing or re-running the validated R0.7 electrical baseline unless an electrical change is required.

Do not restart the cabinet simulations, do not change the validated Twin/Bassman filter values, and do not claim a connector, footprint, PCB layout or fabrication release has been selected/completed during this pause.

## 11. Superseding 2×8 interface clarification (2026-12-07)

This section supersedes the earlier 12-net/12-contact pin budget in Sections 3 and 6. Required physical interface: 2×8 contacts; one 8-contact row used, the other row entirely NC. Active row: +12 V, −12 V, PWR_0V, Twin IN, Twin OUT, Bassman IN, Bassman OUT and separate AGND. Do not use the former duplicated rails or two separate per-simulation analogue returns. Preserve separate AGND and PWR_0V conductors through the harness; determine their one intentional bond point only after tracing the PSU, both main boards, input/output sleeves, cable shields and chassis bond. Connector and pin numbering remain OPEN; do not generate final card-edge artwork from the superseded 12-contact connector research.
