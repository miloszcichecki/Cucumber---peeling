# CAB-FENDER — EDAC 306-006-521-102 candidate audit R0.1

Date: 2026-12-07  
Branch: `cab-fender-twin-bassman`  
Status: **NOT SELECTED — useful mechanical candidate, contact-finish and quantity blockers remain.**

## Candidate identity

- Manufacturer: EDAC
- Exact order code: `306-006-521-102`
- Family: EDAC 306 card-edge connector
- 12 total positions, arranged as 6 contacts per face (dual-edge)
- 3.96 mm (0.156 in) pitch
- Accepts 1.37–1.78 mm PCB thickness
- Through-hole PC tails, single central termination row
- Top-opening card slot; mounting holes Ø3.25 mm
- Datasheet drawing: https://files.edac.net/edac/content/306/306-006-521-102%20-%20EDAC%20Card%20Edge%20Connector.PDF
- Mouser Poland product page: https://www.mouser.pl/pl/ProductDetail/EDAC/306-006-521-102
- DigiKey product record: https://www.digikey.com/en/products/detail/edac-inc/306-006-521-102/1291636

## Fit against the current cabinet-card interface

The current card interface requires 12 electrical contacts. The candidate has 12 total positions, but they are split across both card faces: six contacts on each face. It is therefore not a single-face, 12-contact connector. Pin assignment and edge-pad artwork would have to be explicitly dual-sided.

The card itself remains a single-copper-layer, home toner-transfer PCB. The connector's mating contact is specified as gold plated (DigiKey lists 10 microinch / 0.25 µm contact finish). The available drawing/specification does not establish that the manufacturer approves ordinary home-tinned card-edge pads as the mating surface. The project's acceptance rule requires explicit finish compatibility; appearance or generic gold-plating data is not sufficient.

## Decision

Do not freeze this part into the PCB or purchasing BOM yet.

Reasons:
1. Dual-sided six-plus-six contact arrangement must be reconciled with the actual one-copper-layer card routing and both-face pad construction.
2. Gold mating contact does not prove compatibility with DIY tinned copper pads; the required tin/tin acceptance condition is not met by the evidence currently available.
3. The four-slot backplane requires four sockets. The user's Mouser listing was reported as having only two available, so it cannot presently satisfy the four-position build quantity without a confirmed replenishment/alternate source.
4. Mechanical stack-up, mounting-hole footprint and card insertion/removal still need a 1:1 mock-up against the horizontal backplane and top retention bar.

## Next acceptance test

Only reconsider this exact part if all of the following are resolved:
- EDAC or an authoritative connector specification confirms the permitted mating card-pad finish (or the design adopts a professionally finished card-edge contact process).
- Four units can be procured with acceptable lead time and delivered price.
- The dual-sided 6+6 pin map is documented and routed without relying on plated-through holes or a second copper layer.
- A physical connector/card coupon passes insertion, retention and contact-resistance checks.

Until then, keep the card-edge socket and footprint marked OPEN. Do not generate final 1:1 copper artwork for this footprint.
