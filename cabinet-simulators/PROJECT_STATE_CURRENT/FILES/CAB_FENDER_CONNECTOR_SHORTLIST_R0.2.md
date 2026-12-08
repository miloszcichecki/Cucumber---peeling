# CAB-FENDER — connector shortlist R0.2

Date: 2026-12-07  
Branch: `cab-fender-twin-bassman`  
Status: engineering shortlist only; no connector footprint is frozen.

## Design constraints

- 12 required electrical contacts per dual-simulation card.
- Single-sided copper daughtercard, THT assembly, no plated vias.
- Card is vertical in service and is lowered into an upward-facing socket on the horizontal backplane.
- Home-tinned edge pads are not released unless the socket manufacturer explicitly permits them and a coupon passes contact-resistance/insertion testing.
- Prefer TME as the first source.
- 14 or 16 contacts are acceptable if the exact 12-contact version is unavailable; unused contacts must remain NC.

## Candidate A — EDAC 306-006-521-102

- 12 positions total, arranged 6 contacts per face (dual-edge).
- 3.96 mm pitch; accepts 1.37–1.78 mm card.
- Through-hole tails; top-opening card slot.
- Gold-plated mating contact; Mouser listing was reported by the user to have only two pieces available.
- Sources:
  - EDAC drawing: https://files.edac.net/edac/content/306/306-006-521-102%20-%20EDAC%20Card%20Edge%20Connector.PDF
  - Mouser Poland: https://www.mouser.pl/pl/ProductDetail/EDAC/306-006-521-102
  - DigiKey product attributes: https://www.digikey.com/en/products/detail/edac-inc/306-006-521-102/1291636

**Decision: not selected.** It is a dual-sided 6+6 contact system, not a single-face 12-contact interface. Its gold mating surface does not establish approval for home-tinned copper pads. The reported quantity of two is below the four sockets required for the cabinet backplane.

## Candidate B — CONNFLY THT single-row precision socket, TME ZL307-1X16

- Manufacturer part: DS1002-03-1*16131.
- TME symbol: ZL307-1X16.
- 16 contacts in one row, 2.54 mm pitch.
- Straight THT female socket, turned contacts, gold plated.
- 7 mm body height; 3 mm solder tails.
- TME page snapshot 2026-12-07: 2,362 in stock; 9.66 PLN gross each at quantity 1.
- Product page: https://www.tme.eu/pl/details/zl307-1x16/listwy-i-gniazda-kolkowe/connfly/ds1002-03-1-16131/
- Manufacturer drawing: https://www.tme.eu/Document/0c4f19fe5084c917b65b68fd289c5935/DS1002-03.pdf

This is a single-row THT socket candidate for a one-face 12-contact card interface, with four positions left NC. It avoids DIY card-edge plating if used as a pin/socket pair.

## Candidate B mating pin — CONNFLY TME ZL211-20KG

- Manufacturer part: DS1022-1*20RDF1-1.
- TME symbol: ZL211-20KG.
- 20 contacts, single row, THT, 90-degree male pin header, 2.54 mm pitch.
- TME page snapshot 2026-12-07: 11,006 in stock; 0.95 PLN gross per unit at quantity 10.
- Product page: https://www.tme.eu/pl/details/zl211-20kg/listwy-i-gniazda-kolkowe/connfly/ds1022-1-20rdf1-1/
- Manufacturer drawing: https://www.tme.eu/Document/ec4575d5c7e819d6ef3334ae72e95ce1/DS1022.pdf
- Drawing shows nominal 0.64 × 0.64 mm square pins (±0.05 mm).

**Status: prototype-only candidate, not approved mating pair.** The female ZL307 drawing and male ZL211 drawing must be checked for actual pin/socket dimensional compatibility. The male part is 20 positions and would need to be cut to 16 or fewer; inspect the cut end and confirm the resulting segment remains mechanically sound. Do not assume compatibility solely because both parts are from CONNFLY and use 2.54 mm pitch.

## Required mechanical/electrical coupon before freeze

1. Obtain one ZL307-1X16 and one ZL211-20KG.
2. Check male pin dimensions against the female socket's accepted pin size using manufacturer drawings or written confirmation.
3. Build a 1:1 horizontal-backplane / vertical-card coupon with 12 active contacts and four NC positions.
4. Verify straight-down insertion/removal, retention force, card rocking, clearance to the aluminium top comb, and solder-joint stress.
5. Measure contact resistance before and after repeated insertion/removal.
6. Confirm current-sharing for the duplicated +12 V, −12 V and 0 V contacts.
7. Only then freeze the socket footprint, card contact pattern, 16-position pin map and vertical stack-up.

Until this coupon passes, connector and PCB edge/interface geometry remain OPEN. Do not issue final toner-transfer artwork for this interface.

## 7. Superseding interface requirement — 2×8 (2026-12-07)

The earlier 12-contact / 14-contact / 16-contact shortlist is no longer the active electrical contact budget. The required physical arrangement is 2×8, with one 8-contact row used and the second 8-contact row left NC. The active row has seven power/audio lines plus one separate AGND conductor: +12 V, −12 V, PWR_0V, Twin IN, Twin OUT, Bassman IN, Bassman OUT, AGND. A candidate connector must physically provide this arrangement or a documented mechanically equivalent 2×8 arrangement. The previously listed single-row 1×16 and 12-contact dual-edge candidates are not approved equivalents. Connector geometry, contact finish, THT mounting, board thickness and pin numbering remain OPEN.


## 8. Search in Polish distribution — non-gold 2×8 option (2026-12-07)

### Result: no verified 16-contact *card-edge slot* with non-gold mating contacts found

Search covered Polish TME, Farnell Poland, Micros, Kabeltechnika and specialist listings. The exact requested combination (female card-edge socket, at least 16 contacts arranged 2×8, non-gold mating surface, THT/robust pitch suitable for a toner-transfer board) was not verified as an orderable stock item. Do not silently substitute a gold-plated card-edge part.

Relevant exclusions:

- TE Connectivity 284865-5 at TME is a genuine edge connector but only 5 contacts, RAST 2.5; not enough contacts.
- TE Connectivity 2-1393531-9 at TME is a 16-position MTA-156 female wire connector, not a card-edge slot; the page does not establish a non-gold finish.
- EDAC 333 series is a genuine 3.96 mm card-edge family, but the mating area is gold plated; tails are tin plated. It fails the no-gold requirement.
- Amphenol 10046972-001LF is listed as 16-position, 2-row card-edge but is described as Gold/Tin plated; it does not meet the no-gold requirement.
- Common 2×8 IDC ribbon-cable sockets at Polish shops are explicitly selectively gold plated; not acceptable as a non-gold candidate.

### Practical fallback if the user accepts a conventional 2×8 plug/socket instead of card-edge

**TELEGÄRTNER DIN 41622 B16 female, part 100023251 (J00041A0915)**

- Polish source: Kabeltechnika lists it as a 16-contact female B16 socket, DIN 41622, at 45.59 PLN net / 56.08 PLN gross in the search snapshot.
- Farnell Poland lists the same part number as 16 contacts, 2 rows, silver-plated contacts (listing labels it “Header”; verify mating gender/variant with supplier before ordering).
- Telegärtner compatibility table identifies 100023251 as the 16-contact female counterpart to male A16 100023262.
- Contact finish is silver, not gold. This is a conventional DIN 41622 multipole connector, **not** a card-edge slot; its envelope, mounting, mating half and cable termination differ from the current vertical card-in-slot concept.
- Links: https://www.kabeltechnika.pl/grupa/40/zlacza-wielostykowe.html ; https://pl.farnell.com/en-PL/telegartner/100023251/din-41622-conn-header-16pos-2/dp/5132512 ; compatibility table: https://www.telegaertner.com/fileadmin/pdms_files/DINSteckverbinder_100132407_DE_Web.pdf

**Recommendation:** keep the existing temporary 2×8 footprint placeholder while the PCB is developed. Do not change the footprint to DIN 41622 without an explicit mechanical redesign. If a non-gold card-edge socket is mandatory, the realistic route is a custom/industrial source request for a tin- or silver-plated mating contact version, not assuming that tin-plated solder tails mean tin-plated mating contacts.
