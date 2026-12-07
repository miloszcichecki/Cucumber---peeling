# CAB-FENDER — release, procurement and mechanical requirements addendum R0.1

Date: 2026-12-07
Branch: cab-fender-twin-bassman
Status: requirements captured; proposals below are not yet fabrication-frozen.
Applies to: cabinet simulator cards and their central selector/interface.

## 1. Preserve the validated electrical baseline

- Keep R0.7 Twin/Bassman component values and passed AC, transient, passive-tolerance, loop-gain and capacitive-load results.
- Do not replace the validated TLE2074 model/device on the basis of availability alone. Any op-amp substitution requires a separate device-level AC, transient/headroom, stability, noise and supply-current validation.
- Keep ordinary 1% THT metal-film resistors and 5% THT film capacitors as the normal procurement target; do not impose precision grades without a demonstrated need.

## 2. Quad-op-amp sourcing correction (2026-12-07 snapshot)

The earlier BOM cited DigiKey France for TLE2074AIN. A current Poland-localized DigiKey listing was found:
- TI TLE2074AIN, 14-PDIP, through-hole, active part.
- DigiKey Poland listing: 334 pcs shown in stock; listed 17.57 PLN net / 21.61 PLN gross each at qty 1.
- URL: https://www.digikey.pl/en/products/detail/texas-instruments/TLE2074AIN/1676874
- This removes the assumption that France is the only immediately visible source, although it is not a TME listing and stock/prices must be refreshed before order.

TME alternative found:
- TI TL074ACN, 14-DIP THT; listing showed 965 pcs in stock and approx. 5.33 PLN gross at qty 1 (stock/price snapshots vary by page).
- URL: https://www.tme.eu/pl/details/tl074acn/wzmacniacze-operacyjne-tht/texas-instruments/
- This is not a drop-in procurement substitution for the validated TLE2074 implementation: TL074ACN is materially slower and has higher offset/supply current (TME data: 3 MHz, 13 V/us, 7.5 mV, 1.4 mA versus TLE2074AIN family data around 10 MHz, 45 V/us, 250 uV, 0.73 mA/channel-quartet supply figure). It may be tested as a cost/availability alternative, but must not be adopted without full revalidation.

Procurement priority:
1. First seek to consolidate passives, connectors, sockets, terminals and hardware at TME.
2. Keep the validated TLE2074AIN as the preferred electrical baseline; compare a single secondary order from DigiKey Poland if necessary.
3. Do not select TL074ACN merely to save the shipping charge until it passes the relevant circuit-level validation.

## 3. Signal routing and central selector board

The binding system architecture remains a central mechanically ganged 2P8T break-before-make selector. Position mapping must remain identical on both poles:
- Pole 1: common buffered input to the selected cabinet-module input.
- Pole 2: selected cabinet-module output to the common output stage.
- Only one cabinet module may be connected at a time.

The new physical implementation requirement is to place the common input buffer and common output buffer on the central selector/interface board, subject to confirming that the output buffer does not invalidate the validated 680-ohm output isolation/load assumptions. Cabinet-specific filters and feedback components remain on their own module/card.

Conceptual signal flow:
INPUT connector -> input buffer on selector board -> pole 1 -> selected cabinet module -> pole 2 -> output buffer on selector board -> OUTPUT connector.

Keep the rotary switch external/front-panel mounted if that improves service access. Provide a keyed, polarized connector/harness between the switch and selector board; document pole commons and throws unambiguously. The harness must preserve paired pole mapping and break-before-make behaviour.

## 4. Card-level interconnect provision

Each dual-module card must expose:
- one keyed/polarized power connection for +12 V, 0 V and -12 V;
- separate signal input and signal output for module A;
- separate signal input and signal output for module B;
- signal ground/reference connections as required by the unbalanced audio interface;
- accessible labelled test points for rails, 0 V, each module input/output and selected internal diagnostic nodes.

Use keyed, pluggable screw-terminal or equivalent polarized connectors where practical. Connector pitch, current rating, wire gauge, insertion orientation and mating part numbers must be frozen together; do not mix incompatible terminal-block families. Keep the external input/output connectors on the central interface board unless enclosure constraints dictate otherwise.

## 5. PCB and serviceability constraints

- DIY fabrication target: single-sided copper, toner-transfer process.
- Through-hole passive components and DIP14 sockets are preferred. ICs must be socketed where practical for replacement.
- A small number of deliberate wire links/jumpers is acceptable; avoid a routing strategy that requires many jumpers.
- Provide mounting holes and keep-outs for screws/standoffs/rails on every PCB; holes must not collide with traces, components, connectors or socket extraction paths.
- Include test-point pads that can be probed without removing adjacent boards.
- Do not declare the PCB fabrication-ready until copper clearance, annular rings, drill sizes, connector access, mounting geometry and DRC are checked for the actual toner-transfer process.

## 6. Mechanical architecture — top-loading card cage is preferred, pending dimensional verification

User's preferred direction (2026-12-07):
- Four separate vertical cards inserted and removed from above after removing the enclosure's top cover, using the common 60 x 90 mm card format defined below.
- Cards sit in simple side guides/slots fixed to the enclosure or a small card cage; the guides provide alignment and take mechanical loads.
- At the bottom (or lower rear edge) each card mates with a fixed backplane using a suitable card-edge socket. The connector is electrical, not the primary structural support.
- To service one card, disconnect power, remove the top cover, release any simple retention bar, and lift only the required card vertically. No need to remove neighbouring cards.
- Keep signal and power paths short by placing the backplane/selector interface close to the card connectors. This also avoids a bundle of long individual flying leads.

Standard card format confirmed by user (2026-12-07):
- All cards in this modular system use the same nominal PCB envelope: 60 mm card height (vertical insertion direction) x 90 mm card depth/length.
- The same mechanical format is intended not only for the four cabinet-simulator cards, but also for future selector, microphone and other expansion cards. Treat this as the common card standard; do not create separate card formats without an explicit reason.
- All cards use the same edge-connector position, orientation and mating geometry. Exact finger count/pitch and connector family remain open until a specific socket is selected from its datasheet.
- The card is pushed fully home into its edge socket. The socket's fully-mated position defines insertion depth; no separate bottom stop or additional depth limiter is required unless the selected connector datasheet or mechanical test shows one is needed.
- Side guides are deliberately minimal: their job is only to prevent lateral wobble and keep the card aligned with the socket. They are not intended to set insertion depth or carry connector insertion force.
- A single continuous top retention strip/bar may span all cards. It can be secured with ordinary screws; tool-free or frequent release is not required.
- During prototype bring-up and the first validation period, the retention strip may be omitted while the enclosure remains stationary and the cards are not exposed to handling or inversion. The top cover can be placed over the assembly during stationary tests; it need not serve as the card retainer.
- After the complete device has passed validation and the card configuration is considered final, fit and screw down the common retention strip, then close and fasten the enclosure. Thereafter card access is expected only for repair or modification.
- Side guides/enclosure supports, rather than the edge contacts, should take lateral handling loads. The card-edge socket provides electrical contact and the final seated position.
- Mandatory service rule: disconnect the power source before opening the enclosure or inserting/removing any card. No hot-swap operation is supported. Energized measurements with the enclosure open are an exceptional service/debug procedure for a competent operator, not a normal operating or card-handling mode.
- The retention strip is intended as a final mechanical transport/inversion safeguard, not as a routine card extraction mechanism.

Edge contacts and finish:
- Gold plating is NOT a mandatory requirement. The intended use is low insertion-cycle count: cards are installed during assembly/service and are not expected to be frequently hot-swapped.
- Evaluate a card-edge socket with tin-plated contacts and PCB fingers with a compatible, suitably smooth tin-based finish. Do not assume bare exposed copper from toner transfer is a durable contact finish: copper oxidizes and repeated insertion can abrade it.
- HASL/tin-lead or lead-free hot-air leveling may be too uneven for some fine-pitch edge sockets; verify contact coplanarity, board thickness, pad dimensions, insertion force and finish compatibility with the actual connector datasheet.
- If an inexpensive chemical tin finish or other practical finish is used, verify its compatibility and storage/oxidation limitations. Gold may remain an optional premium solution, not a design requirement.
- A toner-transfer single-sided PCB can define the contact geometry, but toner transfer alone does not provide a reliable plated contact surface. Keep soldermask, silkscreen, solder and component leads clear of the contact zone. Confirm whether the selected board shop/process can finish the edge fingers; if DIY-only, test a coupon and mating connector before committing all cards.
- Select the exact connector first, then freeze pitch, number of contacts, board thickness, finger width/length, edge setback/chamfer if required, insertion depth, keying/notch and pin numbering. Never design generic fingers and search for a socket afterwards.

Mechanical support and service:
- Use two side guides per card where possible, plus a simple top retention bar or captive fastener to prevent vibration/lift-out. Guides should be removable or accessible without dismantling the entire stack.
- Provide a positive orientation/keying feature so a card cannot be inserted backwards or into the wrong slot. Do not rely on labels alone.
- Provide finger-safe clearance and a safe procedure: power off before card removal; no hot-swap assumption.
- Keep test points accessible from above while cards are installed if possible.
- Mount the backplane securely and provide strain relief for external power, audio and switch wiring.

Alternatives retained for comparison:
A. Stacked boards on standoffs: simplest and cheapest, but extracting a lower board requires removing boards above it; retain only as fallback.
B. Side-guide top-loading cards with backplane edge sockets: preferred concept because it combines short interconnects with individual card removal.
C. Individual cards with keyed wire harnesses: electrically straightforward, but increases cable count, routing volume and assembly work; use only if a suitable card-edge connector/finish proves impractical.

Four-card orientation:
- Compare the actual enclosure layout and dimensions before freezing slot pitch. Include card width/height, connector body and insertion depth, finger area, guide thickness, top-cover opening, extraction clearance, wire bend radius, selector/backplane location, ventilation and mounting access.
- Do not assume horizontal vs vertical arrangement by intuition alone; produce a dimensioned mechanical envelope and compare total volume and service access.
- No board outline or slot pitch is frozen until the enclosure's usable internal dimensions and exact connector family are known.

## 7. Next release work

1. Refresh exact TME stock/price for all passive values and identify the maximum number of distinct suppliers needed.
2. Build the consolidated BOM including DIP14 sockets, 100 nF rail bypasses, local bulk capacitors, keyed power/audio/switch connectors, test points, mounting hardware, standoffs/guides and fasteners.
3. Run a controlled TL074ACN alternative-device validation only if it can materially reduce total landed cost; keep TLE2074AIN as the baseline meanwhile.
4. Draw the central selector/interface schematic, including both buffers and the dual-pole switch harness.
5. Freeze connector pinouts and service access before routing the individual simulator cards.
6. Produce a single-sided toner-transfer PCB layout, count deliberate jumpers, and complete DRC/fabrication checks.
7. Keep mechanical orientation and edge-card/backplane choice open until the rack envelope and extraction/service method are compared.

This addendum records user requirements and engineering proposals; it does not supersede the R0.7 electrical baseline or the binding R1.2 cabinet-only scope/interface contract.
