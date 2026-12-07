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

## 6. Mechanical architecture comparison — not yet frozen

Compare at least:
A. Flat/stacked cards separated by standoffs: simple single-sided boards and wiring, but inner cards may require removing upper cards to gain access.
B. Individually removable cards in guides with a rear pluggable/backplane connection: better service access; use keyed board-to-wire or board-to-board connectors and mechanical guides so connectors do not carry card loads.
C. True PCB edge-card connector: do not assume this is suitable for toner-transfer single-sided boards. Conventional edge fingers generally require controlled plating, geometry and often a two-sided board/process. Consider only if a suitable connector and manufacturable contact process are demonstrated.

Compare four-card horizontal/flat and vertical arrangements using the real rack/enclosure dimensions, board envelopes, connector bodies, wire bend radius, standoff height, access for fasteners and cooling. No orientation is frozen by this note.

## 7. Next release work

1. Refresh exact TME stock/price for all passive values and identify the maximum number of distinct suppliers needed.
2. Build the consolidated BOM including DIP14 sockets, 100 nF rail bypasses, local bulk capacitors, keyed power/audio/switch connectors, test points, mounting hardware, standoffs/guides and fasteners.
3. Run a controlled TL074ACN alternative-device validation only if it can materially reduce total landed cost; keep TLE2074AIN as the baseline meanwhile.
4. Draw the central selector/interface schematic, including both buffers and the dual-pole switch harness.
5. Freeze connector pinouts and service access before routing the individual simulator cards.
6. Produce a single-sided toner-transfer PCB layout, count deliberate jumpers, and complete DRC/fabrication checks.
7. Keep mechanical orientation and edge-card/backplane choice open until the rack envelope and extraction/service method are compared.

This addendum records user requirements and engineering proposals; it does not supersede the R0.7 electrical baseline or the binding R1.2 cabinet-only scope/interface contract.
