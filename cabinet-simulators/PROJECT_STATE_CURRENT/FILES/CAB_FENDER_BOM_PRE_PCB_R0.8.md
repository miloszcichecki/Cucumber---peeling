# CAB-FENDER — pre-PCB BOM R0.8

Status: electrical value/quantity list closed for the first Twin + Bassman dual-simulation card and its central input-buffer/selector board. This is **not yet a fully priced purchasing basket or fabrication BOM**: exact connector, selector, edge-socket, chassis and PSU part numbers depend on mechanical/interface closure.  
Active branch: `cab-fender-twin-bassman`.  
Circuit authority: R0.7 validated Twin/Bassman cascade and `CAB_FENDER_PRE_PCB_SCHEMATIC_DEFINITION_R0.1.md`.

## 1. Active ICs

| Refdes | Part | Qty | Package | Board / function |
|---|---|---:|---|---|
| U1–U5 | Texas Instruments TLE2074AIN | 5 | 14-PDIP, THT, quad JFET op-amp | Dual-simulation card; 20 active sections for Twin + Bassman |
| U6 | Texas Instruments TLE2071AIP | 1 | 8-PDIP, THT, single JFET op-amp | Selector/interface board; common unity-gain input buffer |

**Total: 5 × TLE2074AIN (14-PDIP) + 1 × TLE2071AIP (8-PDIP).** Use five DIP14 sockets and one DIP8 socket. The validated cabinet cascade uses 20 TLE2074AIN sections; U6 is a separate single-amplifier system input buffer and is not included in the cabinet-only R0.7 device validation.

Preferred procurement candidate: [DigiKey Poland — TI TLE2074AIN](https://www.digikey.pl/en/products/detail/texas-instruments/TLE2074AIN/1676874). Listing snapshot checked 2026-12-07: 334 in stock; 17.57 PLN net / 21.61 PLN gross each at quantity 1. Five TLE2074AIN units would be approximately 108.05 PLN gross before shipping at that snapshot. The correct orderable plastic-DIP A-grade part is TLE2071AIP (not TLE2071AIN); it needs a separate current Polish/EU stock and price check. TI lists a dedicated PSpice macro-model, SLOJ112, which must be imported/converted and tested in ngspice before the selector buffer is marked simulated. Refresh stock and price before order. The TI Level-2 macro-model in the repository is the simulation reference for the five TLE2074AIN packages. The separate TI TLE2071/TLE2071A PSpice model SLOJ112 must be imported/converted and validated for the TLE2071AIP selector buffer.

TME alternative: [TI TL074ACN, 14-DIP THT](https://www.tme.eu/pl/details/tl074acn/wzmacniacze-operacyjne-tht/texas-instruments/). It is **not** an approved drop-in substitute. It requires separate device-level AC, transient/headroom, stability, noise and supply-current validation.

## 2. Fitted filter-card resistors — 67 total

All fitted filter-card resistors: axial THT metal-film, 1%, nominal 0.25 W minimum. Use an ordinary 1% family such as Yageo MFR-25FBF52 or an electrically/mechanically equivalent series. No hand selection and no 0.1% precision requirement.

| Nominal value | Qty |
|---:|---:|
| 464 Ω | 1 |
| 549 Ω | 1 |
| 680 Ω | 2 |
| 768 Ω | 1 |
| 825 Ω | 1 |
| 909 Ω | 1 |
| 1.74 kΩ | 1 |
| 2.21 kΩ | 2 |
| 2.61 kΩ | 1 |
| 2.64 kΩ | 1 |
| 3.09 kΩ | 1 |
| 4.42 kΩ | 1 |
| 5.11 kΩ | 2 |
| 5.56 kΩ | 1 |
| 6.19 kΩ | 1 |
| 7.87 kΩ | 1 |
| 8.66 kΩ | 1 |
| 9.09 kΩ | 1 |
| 9.53 kΩ | 1 |
| 10.0 kΩ | 10 |
| 10.5 kΩ | 1 |
| 10.9 kΩ | 1 |
| 11.5 kΩ | 1 |
| 11.8 kΩ | 1 |
| 12.4 kΩ | 1 |
| 13.8 kΩ | 1 |
| 14.3 kΩ | 1 |
| 15.0 kΩ | 2 |
| 16.2 kΩ | 1 |
| 16.5 kΩ | 1 |
| 16.9 kΩ | 1 |
| 18.7 kΩ | 1 |
| 19.8 kΩ | 1 |
| 20.5 kΩ | 1 |
| 20.9 kΩ | 1 |
| 24.9 kΩ | 2 |
| 26.7 kΩ | 1 |
| 30.9 kΩ | 1 |
| 31.0 kΩ | 1 |
| 31.6 kΩ | 1 |
| 33.2 kΩ | 1 |
| 34.0 kΩ | 1 |
| 35.7 kΩ | 1 |
| 38.3 kΩ | 1 |
| 63.4 kΩ | 2 |
| 75.0 kΩ | 2 |
| 97.6 kΩ | 1 |
| 100 kΩ | 4 |

The two 680 Ω resistors are the individual Twin and Bassman output isolators and remain on the cabinet card. The 100 kΩ loads at the outputs in the SPICE deck represent external receiving-input assumptions; they are not fitted shunt resistors.

## 3. Additional selector/interface resistors — 1 total

| Refdes | Value | Qty | Type / purpose |
|---|---:|---:|---|
| R1 | 1.00 MΩ | 1 | THT metal-film, 1%, 0.25 W; input impedance from input node to analogue 0 V |

**Total fitted resistors across the first cabinet card and selector/interface board: 68.** This comprises 67 R0.7 filter-card resistors plus one 1 MΩ input-impedance resistor. No per-throw output bleed resistors are fitted; positions without a populated card are intentionally unused and may produce silence or an undefined/noisy output if selected.

## 4. Signal capacitors — 26 total

All filter-card signal capacitors: film THT, ±5%.

| Value | Qty | Candidate | Listing snapshot |
|---:|---:|---|---|
| 10 nF | 20 | KEMET R82EC2100AA50J, 100 VDC, 5 mm pitch | [TME](https://www.tme.eu/pl/details/r82ec2100aa50j/kondensatory-foliowe-tht/kemet/) |
| 22 nF | 4 | TDK B32529C0223J000, 63 VDC, 5 mm pitch | [TME](https://www.tme.eu/en/details/b32529c0223j000/tht-film-capacitors/tdk/) |
| 47 nF | 2 | TDK B32529C0473J000, 63 VDC, 5 mm pitch | [TME](https://www.tme.eu/pl/details/b32529c0473j000/kondensatory-foliowe-tht/tdk/) |

Stock snapshots checked 2026-12-07:
- KEMET 10 nF: 12,676 in TME; 1.32 PLN gross each at quantity 1, approximately 0.74 PLN gross from quantity 10.
- TDK 22 nF: 7,130 in TME.
- TDK 47 nF: 2,238 in TME; 1.26 PLN gross each at quantity 1, approximately 0.70 PLN gross from quantity 10.

Refresh all stock and prices before order. These are the validated R0.7 signal-capacitor values and quantities.

## 5. Supply decoupling and local bulk capacitors

| Item | Qty | Minimum specification | Allocation |
|---|---:|---|---|
| 100 nF bypass capacitors | 12 | THT ceramic or film, ≥25 V, ordinary tolerance | One from +12 V to 0 V and one from 0 V to −12 V at each of six IC packages (five quad TLE2074AIN + one single TLE2071AIP) |
| 10 µF bulk capacitors | 4 | THT electrolytic, 25 V minimum | One per rail on each of the two PCBs (cabinet card and selector/interface board) |
| DIP14 sockets | 5 | THT, 14-pin, turned-pin or good dual-wipe type | One per TLE2074AIN |
| DIP8 socket | 1 | THT, 8-pin, turned-pin or good dual-wipe type | One per TLE2071AIP buffer |

For the negative-rail bulk capacitor, connect its positive terminal to analogue 0 V and its negative terminal to −12 V. Verify polarity in the schematic and PCB. Place each 100 nF capacitor close to the corresponding IC supply pins. The 10 µF parts provide local board-level bulk decoupling; final value may be adjusted after supply impedance/current testing, without changing the audio filter network.

## 6. Switching, connectors and mechanical/electromechanical parts — function fixed, exact part numbers open

| Item | Qty | Required function / acceptance criteria | Status |
|---|---:|---|---|
| Rotary selector | 1 | Mechanically ganged 2P8T, break-before-make/non-shorting, suitable for low-level audio; front-panel mount | Exact model and terminal numbering open |
| Selector harness connector pair | 1 pair | Keyed/polarized; carries both poles' commons and 16 throws (18 signal contacts minimum, plus any required shield/return contacts) | Pinout/connector open |
| Cabinet-card edge socket | 4 | One per cabinet slot on a single four-slot cabinet backplane; 12 required logical contacts per dual-simulation card; compatible with DIY card-edge finish | Exact 12-contact model open; former 28-contact PS44 candidate withdrawn |
| Backplane PCB sections | 3 families / as required | One four-slot cabinet backplane; separate microphone backplane; separate OUTPUT/utility section(s). Connector counts and pinouts are family-specific, not interchangeable | Cabinet target 100 × 140 mm; mic/utility dimensions and all interconnects open |
| Panel INPUT connector | 1 | Rack-panel mounted, compatible with chosen system-level input format | Exact type open |
| Panel OUTPUT connector | 1 | Rack-panel mounted, compatible with chosen system-level output format | Exact type open |
| Power connector(s) | As required | Keyed/polarized and rated for total rail current and return current | Exact family/pinout open |
| Test points | As required | THT accessible pads/posts for rails, 0 V, module inputs/outputs and diagnostic nodes | Exact part/quantity open |
| Standoffs, screws, retention strip | As required | Backplane support, PCB mounting and common top retention | Mechanical dimensions open |
| PSU board and transformer | 1 set | Regulated/verified ±12 V system supply; transformer mechanically separate and bolted to chassis | Separate PSU design/BOM open |

Do not choose generic edge fingers before choosing the mating socket. Freeze socket, board thickness, contact count/pitch, finger dimensions, chamfer, keying, insertion depth and pin numbering as one coordinated interface.

## 7. Current procurement position

- Filter-card resistor values and quantities are closed against the R0.7 active netlist: 67 parts.
- Interface resistor: 1 × 1.00 MΩ input-impedance resistor.
- Total first-release fitted resistor count: 68 (67 filter-card + 1 input).
- Signal capacitor values and quantities are closed: 26 parts.
- System IC count is corrected to five quad packages plus one single amplifier: five on the cabinet card plus one on the selector/interface board.
- Decoupling and socket quantities are now included: 12 × 100 nF, 4 × 10 µF and five DIP14 sockets plus one DIP8 socket.
- The 1% resistor / 5% film-capacitor purchasing philosophy is retained. The R0.7 Monte Carlo passed at these ordinary tolerances; do not impose precision grades.
- The listed TME film capacitors are concrete candidates. The TLE2074AIN remains the preferred validated device, with a Poland-localized DigiKey listing.
- Exact stock/price for every resistor value has **not** yet been confirmed as one consolidated Polish basket. Do not describe the BOM as fully priced or order-ready until that check is complete.
- Exact selector, edge connector, jacks, power connector, PSU, transformer, hardware and test-point part numbers remain open pending interface/mechanical decisions.

## 8. Exclusions and change control

- Two external 100 kΩ output loads in the SPICE deck are measurement assumptions, not fitted parts.
- The future six cabinet simulations, eight microphone models, two independent microphone selectors, dedicated OUTPUT module, PSU module and utility/expansion module are system-capacity requirements, not parts to buy for the first Twin/Bassman build.
- Do not substitute TL074ACN or another op-amp without a separate validation.
- Do not alter R0.7 filter values or topologies based on procurement convenience.


### 6.1 Revised cabinet edge interface and backplane partition (2026-12-07)

- The cabinet card uses 12 required electrical contacts, with no arbitrary 16-contact spare reserve. The 28-contact Yamaichi PS44 candidate is withdrawn.
- One cabinet backplane PCB carries all four cabinet-card sockets at 25 mm pitch; preliminary board envelope 100 × 140 mm on the 110 × 145 mm base plate.
- Microphone and OUTPUT/utility functions use separate backplane PCB sections and independently sized edge connectors/pinouts.
- Cross-family connector interchangeability is not required. Exact cabinet socket and compatible edge-pad finish remain open; tin-plated DIY fingers require datasheet confirmation and coupon testing.

### Connector research note

KYOCERA AVX 9159-7X0 is a possible 12-contact tin/tin edge interface because its datasheet specifies tin-plated BeCu contacts and tin-plated mating pads, 1.5 ± 0.15 mm PCB thickness, 1.5 A/contact for 10–12 contacts, and 20 tin-plated mating cycles. It is not approved yet: its linear/coplanar geometry may not fit the perpendicular vertical-card backplane architecture. Do not assign a part number to the purchase BOM until orientation, footprint, mounting and retention are checked.


### Mechanical hardware allowance — top retention (2026-12-07)

- Include one aluminium flat bar/strip as the preferred first-build common card retainer, with slots/notches for the four cabinet cards. Allow an alternative split into three or four shorter pieces using the same retention datum.
- Reserve at least 5.0 mm clearance above the complete bar/fastener envelope to the top-cover underside.
- Each card requires a copper-free bare-FR4 retention land on both faces at the bar contact; no traces, pours, pads, vias, components, test points or solder joints in the land/keepout.
- Exact flat-bar dimensions, notches, screws and surface treatment are open pending connector and card-layout freeze.


### Procurement consolidation rule — user clarification (2026-12-07)

- TME is the preferred first-source supplier for the complete first-release BOM, including passives, IC sockets, connectors, terminals, electromechanical parts and ordinary mounting hardware, wherever the exact part meets the project's electrical and mechanical requirements.
- Build the purchasing basket around TME to reduce the number of shipments. Add a second Polish/EU supplier only for a documented exception: no suitable TME listing, unavailable stock/lead time, or a TME part that fails the required specification.
- Do not substitute an electrically/mechanically unsuitable part merely to preserve a one-supplier order. In particular, keep the validated TLE2074AIN baseline unless an alternative passes the required validation.
- The common cabinet-card retainer is one aluminium flat bar/strip spanning all four cards, preferably with shallow anti-wobble notches. Its width is not yet fixed; leave a generous card-top keepout and do not design around an assumed 20 mm bar. Reserve at least a 5 mm copper/component-free strip from the relevant card edge on both faces, expanding it when the actual stock bar/contact geometry is selected. Exact bar dimensions and hardware remain open.
- Before release, consolidate all exact order codes, quantities, current Polish stock, prices, minimum order quantities and supplier exceptions into one purchasing table. Refresh availability/prices at order time.


### Corrected retainer and connector requirements — user clarification (2026-12-07)

- The cabinet cards are retained by one horizontal aluminium flat bar spanning the four cards. Shallow grooves are cut into its broad face; each vertical card's upper edge enters one groove. Example only: 5 mm bar thickness and approximately 2 mm groove depth. Actual groove width is set from measured PCB thickness plus assembly clearance; no bar dimensions are frozen yet.
- Default PCB keepout is a 5 mm-wide band measured down from the card's top edge and extending along the full card depth. Keep both faces free of copper, tracks, pours, pads, vias, components, test points, solder joints and projecting leads in that band. If placement requires it, evaluate a centered approximately 50 mm-long engagement segment instead, but only after checking anti-wobble performance.
- Keep the separate 5 mm vertical clearance above the installed bar/fasteners to the enclosure cover; this is not the PCB edge-band dimension.
- The card-edge socket is not required to be vertical/top-entry. Horizontal, vertical, angled and API-500-style card-edge arrangements are all candidates if the card inserts/removes cleanly and the connector meets electrical, mechanical, finish and service constraints.
- TME remains first-source for connector and hardware selection; use another Polish/EU distributor only where TME has no technically suitable available part.

## 9. Superseding physical interface correction — 2×8 (2026-12-07)

The earlier 12-contact card-interface line in Sections 6 and 7 is superseded. The agreed physical interface is 2×8 contacts: one 8-contact row is used; the other 8-contact row is NC. The used row carries +12 V, −12 V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT and a separate AGND conductor. No duplicated rail contacts and no separate Twin/Bassman ground contacts are assigned. The AGND↔PWR_0V bond point remains OPEN pending full system ground-path analysis. The 2×8 correction does not change the R0.7 filter circuit BOM or validated component values. See CAB_FENDER_2X8_INTERFACE_AND_GROUNDING_R0.1.md. Connector part number, footprint and pin numbering remain unfrozen.

## 10. PCB implementation addendum — temporary 2×8 geometry and ground-star link (2026-12-07)

The card PCB may proceed without a selected mating socket. Use a replaceable generic 2×8 contact placeholder at 2.54 mm pitch/row spacing; these dimensions are CAD-only and do not freeze the purchased connector, edge-finger width, plating, chamfer or insertion depth. One row carries +12 V, −12 V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT and AGND; the other row is NC. The card outline and R0.7 network are not to be reshaped for later connector changes.

Add one configurable 0 Ω THT link R68 between PWR_0V and AGND at the card power-entry star point. It is a grounding link, not one of the 67 fitted R0.7 filter resistors. Signal-network returns use AGND; local 100 nF rail bypasses and the two cabinet-card 10 µF bulk capacitors return to PWR_0V. R68 is the only intentional PWR_0V↔AGND bond on this card. Check the complete system PSU/chassis/board grounding before final harness assembly to ensure there is no second star bond. See CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md and CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv.
