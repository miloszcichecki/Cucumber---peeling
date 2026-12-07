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
- EDAC 357-041-421-158 is a tin-contact, through-hole, top-opening card-edge connector and accepts 1.37–1.78 mm cards, but the located part is 82 positions (2 × 41) at 3.96 mm pitch. This is far larger than the 12/14/16-position requirement and is not a practical candidate for the current card.
- E-tec ECC family documentation lists 4–120 contact counts and a 1.57 mm card, but the identified finish is gold over nickel in the contact area; it does not solve the home-tinned contact requirement.
- KYOCERA AVX 9159-7X0 has tin-contact variants but the known family configuration is coplanar/linear, not yet proven compatible with the required perpendicular vertical daughtercard into horizontal backplane.
- KYOCERA AVX 9159-650 is a perpendicular top-entry family but its known mating contact is gold plated and it does not meet the preferred DIY tin/tin contact requirement.
- These are research leads only. No connector is selected and no card-edge footprint or card height may be frozen from them.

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
