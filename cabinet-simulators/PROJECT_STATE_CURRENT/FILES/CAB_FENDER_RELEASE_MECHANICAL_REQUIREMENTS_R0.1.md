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

## 6. Mechanical architecture — top-loading cards, no vertical guide-height deduction

The user's binding preference is **top-loading cards only**:
- Remove the enclosure top cover and lift an individual card vertically out of its bottom edge socket.
- The front panel, rotary selectors and other front-panel controls remain installed; card service must not require removing the front panel.
- Do not use a 500-series-style front insertion/removal arrangement for this design. That would make the front panel/guide construction unnecessarily complicated and would conflict with the preferred service method.
- No tall vertical guide rails are required. If small alignment features are used at all, they are local anti-wobble/alignment features only; do not deduct a full guide height from the 2U vertical card budget.
- Use one continuous top retention strip/bar across the installed cards. It is screwed down after the prototype configuration is validated. It prevents accidental lift-out during transport/inversion; it is not a routine card extraction mechanism.
- Cards are not hot-swappable. Disconnect power before opening the enclosure or inserting/removing a card.

### 6.1 2U vertical stack-up

Nominal external 2U height is 88.9 mm, but usable internal height must be calculated from the selected chassis, not assumed. Derive maximum PCB/card height from a dimensioned vertical section including:
1. bottom chassis sheet thickness and any folded lip/reinforcement;
2. standoff height between chassis floor and backplane PCB;
3. backplane PCB thickness;
4. edge-socket body height, seating geometry and fully mated insertion depth;
5. the lower card-edge/finger region and any required clearance;
6. usable card PCB height above the socket;
7. top retention strip thickness and screw heads;
8. top cover thickness/clearance and the vertical lift needed to disengage the card from the socket.

The backplane does **not** sit directly on the chassis floor: it is mounted on standoffs, so that stand-off height is part of the vertical stack. The edge-socket body and mating geometry also consume space. Therefore the usable card height may be less than the earlier provisional 60 mm. Do not freeze 60 mm until this stack-up is dimensioned.

### 6.2 Card insertion and retention

- The card is inserted from above and pushed fully into the edge socket. The selected socket's fully-mated position defines the seated position unless its datasheet or a mechanical test requires a separate stop.
- The edge socket/backplane provides electrical connection and defines the seated position. Do not design tall side rails to carry insertion force.
- Small alignment tabs or short guide pads may prevent lateral wobble, but they must not obstruct top extraction or become a significant vertical-height allowance.
- One shared top retention strip is the preferred retention method. It can span the cards and screw to chassis brackets/side rails. It must not press directly on components; provide a safe contact land or card-edge area.
- For prototype bench tests, the strip may be omitted while the enclosure remains stationary and cards are not exposed to handling or inversion.
- Provide a positive key/orientation feature through the connector notch, asymmetrical layout or other mechanical feature; labels alone are insufficient.
- Keep test points accessible from above where practical.
- Service procedure: power off, remove top cover, unscrew/remove common retention strip, lift the required card vertically, replace it, refit retention and cover. No front-panel removal and no hot-swap.

### 6.3 Card outline and density

- Preserve a common card-edge mating datum, insertion orientation and electrical interface across cabinet and microphone cards wherever practical.
- Prefer one common card height if it fits the 2U stack and all module families benefit from it. If microphone cards are shorter electronically, they may use a shorter active PCB region, but the common retention strip and seating datum still need a consistent mechanical contact/retention land.
- Do not create a shorter card that cannot be held safely by the shared retention strip. A short functional PCB may use a non-electrical extension/retention tab or a common-height mechanical carrier region; this is a design option, not a requirement to fill the whole board with unused copper.
- Keep common outline if practical, but do not sacrifice electrical layout or serviceability merely to force identical board dimensions. The common edge interface is more important than identical overall PCB outline.
- Slot pitch is determined by the widest components, sockets, board thickness/tolerance, airflow, access to test points and individual extraction clearance. Direct backplane mating removes individual cable harnesses, but does not justify crowding components together.
- Moderate chassis depth is acceptable. Choose it from the actual PCB depth, rear wiring bend radius, front selector clearance, PSU placement and transformer separation; do not make the enclosure deeper without a functional reason.

### 6.4 Edge connector and finish

- Select the exact edge socket from a real datasheet before designing card fingers. The socket determines board thickness, contact pitch/count, finger width/length, insertion depth, chamfer, keying/notch and pin numbering.
- Gold plating is not mandatory for the intended low insertion-cycle use. A compatible tin-based contact/PCB finish may be considered if the selected socket permits it.
- Toner transfer alone does not provide a durable edge-contact finish. Bare copper oxidizes and wears; ordinary HASL may be too uneven for some edge sockets. Confirm finish, coplanarity, thickness and contact wear with the connector datasheet.
- If the DIY PCB process cannot provide a reliable edge finish, test a coupon with the actual socket before committing the card design, or choose a connector arrangement that does not require exposed DIY edge fingers.
- Keep solder, soldermask, silkscreen and component leads clear of the contact region.

### 6.5 Backplane support and safety

- Mount the backplane on standoffs above the chassis floor; size the standoffs and fasteners for insertion force and board support.
- Provide strain relief for power, audio, selector and panel wiring.
- Keep PSU/high-current routing away from low-level microphone signal routes. Transformer location and magnetic-field coupling must be considered separately from the signal backplane.
- No hot-swap. Power must be disconnected before opening the enclosure or removing/inserting a card.

## 8. Expanded system inventory and backplane capacity — user requirements captured 2026-12-07

The mechanical and interconnect design must be sized for the intended complete cabinet/microphone simulator system, not just the first four cabinet cards. This is a capacity requirement; it does not yet freeze the exact number of physical card slots or the connector pin count.

### 8.1 Functional module inventory

- Eight cabinet/speaker simulations are planned in total, arranged as four dual-simulation cards (two selectable simulations per card). Two simulations are already implemented: Fender Twin and Fender Bassman. Six further speaker simulations are future expansion work. The initial release is limited to the current Fender pair; after that, work proceeds to the microphone module. The platform should allow the remaining six simulations to be added later, but they are not required to be populated in the first hardware build.
- Eight microphone models/positions are planned. The user wants two independently selectable microphone paths, each with its own front-panel selector and level/control arrangement. Each path must be able to select any of the eight microphone options; both paths may select the same microphone option simultaneously, including with different placement/position settings. The number of physical microphone PCBs and the distribution of microphone models across those PCBs remain to be defined. This is the next module family after the initial Fender cabinet pair is completed.
- Provide a dedicated OUTPUT board/module.
- Provide a dedicated PSU board/module and a defined mounting/clearance area for it. The mains transformer is mechanically separate and bolted to the enclosure; its location, wiring route, magnetic-field separation and safety clearances must be included in the enclosure plan.
- Reserve capacity and physical envelope for at least one further utility/expansion board whose function is not yet fixed. Do not consume all backplane capacity with the currently named modules.

### 8.2 Edge connector and backplane capacity

- The card-edge interconnect must carry all required module power rails and all module-specific signal inputs/outputs, plus required audio reference/return and any control/identification lines established by the final architecture.
- Do not size the edge connector exactly to the presently known minimum. After producing a complete per-card pin budget, add a deliberate spare-contact reserve for future signals and revisions. The reserve must be explicit in the pinout table; do not choose an arbitrary pin count before the inventory and current budget are known.
- Allocate separate contacts for power returns and audio/reference returns where the grounding architecture requires them. Do not assume one shared 0 V contact is adequate without calculating current, voltage drop and return-current paths. Duplicate rail contacts where required by current rating and connector datasheet.
- Keep high-current PSU distribution, sensitive low-level microphone signals, and switching/control lines arranged to limit coupling. The final pin assignment must consider adjacency, ground guards/returns, crosstalk, connector current ratings and simultaneous worst-case module loading.
- Use the selected socket datasheet to set actual contact count, pitch, PCB thickness, finger geometry, keying/notch and insertion requirements. Only then finalize the backplane and card-edge artwork.
- Because individual cards mate directly with the backplane, no per-card ribbon-cable or loose plug harness is required for normal module I/O. External front-panel controls and chassis connectors may still use keyed harnesses to the appropriate interface/selector board.

### 8.3 Card spacing and mechanical density

- Closely spaced slots are acceptable in principle because the edge connector/backplane removes the need to plug and unplug individual cable assemblies at every card. This is not permission to minimize spacing blindly.
- Establish minimum slot pitch from the widest component/connector on each card, card thickness and tolerance, side-guide width, insertion/removal clearance, thermal dissipation, access to test points, and the ability to remove one card without disturbing its neighbours.
- Check whether tall electrolytics, DIP sockets, trim controls or test clips project into the neighbouring-card envelope. Component placement should keep the card edges and guide zones clear.
- Keep a common card-edge interface and common insertion orientation wherever practical. The earlier 60 x 90 mm envelope is not binding: card height is specifically OPEN pending a dimensioned 2U cross-section. The number and spacing of slots are not frozen until the actual enclosure envelope is measured.

### 8.4 Selector/interface board mounted at the front-panel selector

The current pre-PCB electrical definition fixes the first-release selector architecture as follows:

- One TI TLE2071AIP single op-amp in DIP-8 is used as the unity-gain input buffer before the cabinet selector.
- The front-panel rotary switch is a mechanically ganged 2P8T break-before-make selector. Pole 1 routes the buffered input to one of eight logical cabinet circuits; pole 2 returns the selected circuit's output.
- A shared output buffer is deliberately omitted. Each cabinet circuit already has its own final active stage and 680 Ω output isolator. Adding a buffer after the selector would change the validated output-stage loading/isolation arrangement and would require renewed stability/load validation.
- The switch is mounted through the front panel using its bushing/nut. A short keyed/polarized harness connects its two commons and 16 throws to the selector/interface wiring.
- The compact input-buffer PCB may be supported by the switch only if the mechanical load is negligible. Otherwise add a panel standoff/bracket; do not hang board mass or cable load from switch terminals and solder joints.
- Use keyed/polarized connectors and strain relief for any external power, signal or control wiring.
- Validate the input buffer, selector contact resistance/capacitance, harness capacitance, switching transient/pop and crosstalk at system level. Existing R0.7 cabinet-card results do not automatically validate these new interface elements.

### 8.5 Required next design artefacts before connector selection

1. A system block diagram showing all eight logical speaker simulations on four dual-simulation cards, eight microphone options, two independent mic-selection paths, OUTPUT, PSU, transformer and the reserved expansion module.
2. A physical-card inventory mapping each function to a card/slot, including combined functions and provisional PCB envelopes; do not treat 60 × 90 mm as a frozen card size.
3. A per-card edge-connector pin budget: power rails and currents, audio inputs/outputs, returns, control/ID, test/service needs and explicit spare contacts.
4. A preliminary enclosure envelope with card stack, selector location, PSU area, transformer mounting, ventilation and cable entry.
5. A shortlist of real card-edge sockets with datasheets and Polish/EU availability. Select the socket only after the pin budget and board thickness constraints are known.

Until these artefacts exist, connector family, contact count, pitch, pin numbering, slot pitch and enclosure layout remain OPEN. The requirements above extend the earlier four-card concept; they do not alter the validated R0.7 electrical filters or their simulation results.


## 9. Corrected speaker-simulation count and 2U mechanical envelope — user clarification 2026-12-07

### 9.1 Corrected total capacity

- The target is **eight speaker/cabinet simulations**, arranged as four dual-simulation cards.
- Two simulations are in the current Fender pair: Twin and Bassman. Six further simulations are future expansion.
- The first hardware release focuses on the current Fender pair. The next development family is the microphone module; all eight speaker simulations do not need to be populated initially.
- The platform should allow later compatible dual-simulation cards to be added or swapped without redesigning the common backplane, within the defined electrical interface.
- The central cabinet selector addresses eight logical simulations across four physical cards. The current schematic definition assigns one selector position per logical circuit: positions 1–2 on card 1, 3–4 on card 2, 5–6 on card 3, 7–8 on card 4. Pole 1 routes the buffered input to the selected circuit; pole 2 returns that circuit's isolated output. This provides a complete 2P8T switching truth table; unused future positions remain open until their cards are installed.

### 9.2 2U height budget — corrected physical assumptions

- Nominal external 2U height is 88.9 mm. The internal clear height is smaller and must be taken from the chosen chassis drawing or measured sample.
- The card is removed **from above**, after removing the top cover. Front panel and its controls remain fixed.
- Do not deduct the height of full vertical card guides: tall side guides are not part of this design. Only small local alignment features may be used to prevent lateral wobble.
- Do include the chassis bottom sheet and reinforcement, backplane standoffs, backplane PCB thickness, edge-socket body and mating depth, card finger region, top retention strip, screw heads, top cover clearance and the lift distance needed to disengage the card.
- The backplane is mounted on standoffs above the chassis floor, not directly on the sheet metal. This raises the connector/card seating datum and reduces the available PCB height.
- The previous 60 mm card height is provisional and may need to be reduced. Freeze it only after a dimensioned vertical stack-up and extraction check.
- Chassis depth should be moderate and derived from the PCB depth, connector/backplane, cable bend radii, front selector, PSU and transformer separation—not enlarged without reason.

### 9.3 Common retention with different module sizes

- A single continuous top retention strip is preferred. It requires a consistent top retention/contact land on every installed card.
- Therefore, do not design microphone cards with a completely unrelated top edge that cannot engage the shared strip.
- If a microphone circuit needs less active PCB area, use a shorter active layout with a common-height mechanical tab/carrier region or a documented common top edge. This preserves one retention strip without forcing the microphone circuitry itself to occupy unused area.
- Prefer a common card outline if it fits the 2U envelope and does not waste useful layout area. A different PCB outline is acceptable only if it preserves the common edge connector datum, insertion orientation and retention interface.
- Common electrical/edge interface is mandatory; identical full PCB outlines are a preference, not an absolute requirement.

### 9.4 Top-loading service method

- Remove top cover, remove the common retention strip, then lift only the required card vertically from its socket.
- No front-panel removal, no front insertion path and no hot-swap.
- The socket defines the fully seated electrical position. Small alignment features prevent wobble only; they do not set insertion depth or carry the connector insertion load.
- Refit the retention strip and top cover after service. Disconnect power before any card handling.

### 9.5 Immediate sequence

1. Close the first Fender pair's electrical schematic and value BOM.
2. Dimension the 2U vertical cross-section including standoffs and socket stack-up; derive the maximum card height and vertical extraction clearance.
3. Select the exact card-edge socket, then freeze the mating PCB details and pinout.
4. Confirm the central 2P8T selector model and harness pinout against the eight-position truth table.
5. Complete procurement pricing/availability and the system-level input-buffer/selector validation.
6. Proceed to the microphone module after the Fender pair is closed; preserve the eight-speaker capacity as future expansion.


## 10. User clarifications — empty card positions, home-etched backplane and single buffer (2026-12-07)

### 10.1 Empty cabinet slots and selector operation

- Initial hardware populates only cabinet selector positions 1 (Twin) and 2 (Bassman). Positions 3–8 address future cards and are not intended operating positions until those cards are installed.
- Pole 1 routes the input buffer output to the selected circuit input. Selecting an absent card therefore routes the input to an open, unpopulated input.
- Pole 2 routes the selected circuit output to OUTPUT. No per-throw bleed resistors, dummy loads or shorting links are fitted. Selecting an empty position may produce silence or pick up hum/switching noise; it is not expected to damage the circuit.
- The switch is break-before-make. The initial operating procedure uses only positions 1 and 2.

### 10.2 No full-height side guides; common top retention

- No continuous vertical side-guide rails are required. The card's bottom edge socket establishes its seated electrical/mechanical datum; one common top retention bar restrains the upper end when the enclosure is assembled.
- With the cover open and the retention bar removed, cards may have some lateral play. This is acceptable during stationary, powered-off service. Do not handle or transport the chassis in this state.
- The top bar is secured to chassis structure, not to the card-edge socket or PCB. Its contact land must not press on components or solder joints.
- During normal assembled operation the card is restrained at its lower edge by the fully mated socket and at its upper edge by the retention bar. Small local alignment features are optional, not mandatory guide rails.
- Service: disconnect power, remove top cover, remove the shared bar, lift the required card vertically, reseat, refit bar and cover. No front-panel removal and no hot-swap.

### 10.3 Home-etched segmented backplane

- Do not use one full-rack-width backplane PCB. It would be unnecessarily difficult to transfer, etch, drill and inspect using the user's home toner-transfer process and small etching vessel.
- Divide the backplane into multiple smaller PCB sections. Initial partition proposal: (A) cabinet-card slots and their power/audio routing; (B) microphone slots and their low-level signal routing; (C) OUTPUT/system interface and utility connections; PSU distribution may be a separate section or a mechanically separate PSU board.
- Make the sections share a common external mechanical envelope, mounting-hole datum and card-edge socket datum wherever practical. The electrical track architecture and connector population may differ by section.
- The cabinet section can carry the four cabinet-card edge sockets. The microphone section can carry the microphone card connectors. OUTPUT/utility sections use the same mounting conventions where practical.
- Connect the separate backplane sections using short, keyed/polarized harnesses or board-to-board connectors with explicit pinout and current rating. Do not assume separate boards are electrically connected merely because their outlines align.
- Keep PSU/high-current distribution and returns away from low-level microphone signal routes. Define ground/reference links intentionally, with a star or controlled interconnect strategy.
- Exact section count and outline are provisional until the microphone and OUTPUT module schematics and rack internal layout are complete. A common mechanical PCB blank/outline is preferred if it does not force wasteful or noisy routing.

### 10.4 Selector buffer device count

- The selector interface requires one unity-gain input buffer channel only. Use one TI TLE2071AIP single op-amp in 8-pin DIP, from the same TLE207x family as the TLE2074AIN devices on the cabinet card.
- Do not use a fourth/fifth/sixth quad package on the selector board just to obtain one buffer; the three unused channels and their termination components would be needless complexity.
- TLE2071AIP pinout, decoupling, model and stability are verified separately before the selector board is released. The cabinet-card R0.7 validation remains unchanged.


## 11. User clarification — separate module-family interfaces (2026-12-07)

This section supersedes earlier generic wording in Sections 6.3, 8.2 and 9.3 wherever those sections imply a common electrical card-edge interface or an arbitrary spare-contact reserve across all module families.

- Cabinet family: one cabinet backplane PCB serves all four cabinet-card slots. Each dual-simulation card has a 12-contact logical interface, based on the present budget: +12 V ×2, −12 V ×2, power 0 V ×2, Twin IN/OUT, Bassman IN/OUT, Twin analogue return and Bassman analogue return. No additional 16-contact reserve is included.
- Microphone family: use a separate microphone backplane. Determine its connector count and pinout from the eight microphone options, two independent signal paths, selectors, levels/position controls and grounding needs.
- OUTPUT/utility family: use a separate backplane section or board and size its connector from the final circuit and control inventory.
- The three families are not required to be electrically interchangeable. Connector type, contact count, pitch and pinout may differ between families. Keep a common mechanical retention datum or mounting convention only where it reduces mechanical complexity without compromising the layout.
- Do not use four individual cabinet backplane strips. Use one manageable four-slot cabinet backplane PCB, provisionally 100 × 140 mm, with four sockets at 25 mm pitch on the 110 × 145 mm base plate. Verify the actual socket footprints and mounting holes before freezing this outline.
- The 28-contact Yamaichi PS44 proposal is withdrawn for the cabinet card. Exact 12-contact socket remains OPEN.
- Tin-plated DIY edge pads are a valid candidate to investigate, but only if the selected socket's manufacturer confirms compatibility and a physical coupon passes contact-resistance, insertion and wear checks. Do not infer tin/tin compatibility from a generic card-edge connector listing.


### 11.1 Connector-dependent card-height correction

- The previous 58 mm card-height limit and 2.2 mm vertical margin were calculated using the withdrawn Yamaichi PS44 socket. They are no longer fabrication-frozen.
- Keep 58 mm only as a provisional PCB-placement placeholder. Recalculate the vertical stack-up, insertion/extraction travel, top retention land and cover clearance after choosing the actual perpendicular vertical-card connector.
- The KYOCERA AVX 9159-7X0 tin-plated candidate is a linear/coplanar family and must not be assumed to replace the PS44 in the existing vertical card geometry.


## 12. User clarification — 5 mm top clearance and simple aluminium retention bar (2026-12-07)

- Keep at least 5.0 mm clear vertical space between the top of the installed retention bar/fastener envelope and the inside of the enclosure top cover. Do not use the former 2.0 mm allowance.
- Prefer one aluminium flat bar with slots/notches for the cabinet cards as the simplest home-fabricable first solution. Keep the mechanical datum compatible with a later three- or four-piece segmented bar; no 3D printing dependency.
- The PCB must provide a dedicated top retention land. The full bar-contact footprint plus tolerance margin must be free of copper on both faces: no traces, copper pours, pads, vias, components, test points or solder joints. Prefer exposed FR-4 (no soldermask) in the actual contact patch.
- The bar contacts only the retention land and provides gentle anti-lift/hold-down retention after the card is fully seated. It must not be used to force the card into the socket.
- Bar thickness, slot/notch dimensions, screw positions and exact retention-land dimensions remain open until the selected connector and final card spacing are known.


## 11. Shared aluminium retention bar and procurement consolidation — user clarification (2026-12-07)

- Use **one common aluminium flat bar/strip spanning all four cabinet cards** as the preferred first-build retainer. Do not design four independent retainers as the default. The bar may have shallow slots/notches aligned with the card tops; their purpose is only to limit lateral rocking and prevent accidental lift, not to clamp the cards hard or force a card into its socket.
- The bar width is deliberately **not frozen** until a readily available Polish stock size is selected. Do not assume a 20 mm-wide bar. The PCB/card layout must reserve a generous uninterrupted retention zone so a wider bar (including a 30–35 mm stock width, if that is what is practical to buy) can be accommodated without colliding with circuitry. The exact bar position and contact patch will be dimensioned from the selected stock profile and 2U stack-up.
- As a conservative PCB-layout rule, keep a **5.0 mm-wide copper/component-free strip measured inward from the relevant card edge** wherever the common retainer may overlap/contact the card. Apply this keepout on both PCB faces: no tracks, copper pours, pads, vias, components, test points, solder joints or projecting leads. This is a preliminary minimum edge keepout, not a claim that 5 mm alone defines the final bar contact width; expand it if the selected bar geometry requires more.
- Prefer a deburred/rounded aluminium bar with shallow, non-interfering card notches. It must not bear on components or solder joints. Maintain at least 5.0 mm vertical clearance from the complete installed bar-and-fastener envelope to the inside of the top cover. Preserve vertical card extraction after removing the bar.
- Procurement policy: **TME is the preferred first-source supplier** for the complete first-release basket wherever technically suitable: passives, IC sockets, connectors, terminals, electromechanical parts and ordinary hardware. Consolidate orders at TME to reduce shipping cost and supplier count. Use another Polish/EU distributor only where TME has no suitable part, no viable stock/lead time, or the available part fails the electrical/mechanical acceptance criteria. Do not accept an unsuitable substitute solely to keep the basket single-supplier; document each exception and its reason.
- Refresh stock, prices, order codes and minimum order quantities before issuing the final purchase BOM. A TME-first sourcing preference does not change the validated R0.7 circuit baseline or authorize unvalidated semiconductor substitutions.


## 13. Corrected comb-bar geometry and connector orientation flexibility — user clarification (2026-12-07)

This section supersedes any earlier interpretation that the aluminium retainer contacts a vertical face of the PCB, or that the cabinet socket must be a vertical top-entry connector.

- The preferred retainer is one **horizontal aluminium flat bar** spanning the four vertical cabinet cards. The bar lies flat (broad face horizontal) and has shallow grooves/slots cut into that broad face. The upper edge of each card enters its own groove. This is a simple comb-like anti-wobble/anti-lift guide, not a clamp pressing against the broad PCB face.
- Example only, not a frozen part: a 5 mm-thick aluminium flat bar with grooves approximately 2 mm deep; groove width is set from the measured PCB thickness plus practical assembly clearance. Final groove width/depth, bar width, position and fasteners are chosen from available Polish stock and a mechanical mock-up. Deburr all groove edges. Grooves must not bind, scrape soldermask/traces, or require force to seat a card.
- The PCB keepout is on the **top edge band of the card, measured down from its upper edge**, not a 5 mm strip along the card's vertical height and not a vertical clearance dimension. Default layout: reserve a 5 mm-wide band along the full card depth (nominally the 120 mm card dimension) free of copper, components, pads, vias, test points, solder joints and projecting leads on both faces wherever the comb bar may engage. Prefer bare FR-4 in the actual groove-contact area.
- If a full-depth 5 mm band materially harms component placement, an alternative may be evaluated: one centered engagement/keepout segment approximately 50 mm long along the card depth, with the remaining top-edge length available for components. This is an option to validate against card rocking and bar stiffness, not an automatic assumption. The selected contact segment must still have adequate copper/component clearance plus manufacturing tolerance.
- Keep the separate requirement of at least 5 mm **vertical clearance above the installed bar/fasteners to the inside of the top cover**. This is unrelated to the 5 mm-wide PCB top-edge keepout band.
- The card connector is **not constrained to a vertical top-entry orientation**. A horizontal, vertical, angled or API-500-style card-edge socket is acceptable if the card can be inserted/removable as intended, contacts mate reliably, the connector is mechanically supported, and the complete 2U stack-up/service path works. Do not reject a suitable socket solely because its mating axis is not vertical. Evaluate connector geometry by insertion direction, card support/retention, contact count/current, PCB thickness, contact finish, THT/DIY practicality and Polish availability.
- Preserve the top-loading service preference unless a connector arrangement makes it impractical; any alternative insertion direction must be explicitly checked against the front panel, enclosure cover and service access before adoption.


### 13.1 Binding insertion direction; connector mounting orientation is unrestricted — user clarification (2026-12-07)

This subsection makes the mechanical meaning of Section 13 explicit and takes precedence over any wording elsewhere that could be read as allowing a different card insertion direction.

- **Card insertion/removal direction is fixed: vertically from above, downward into the bottom-mounted card-edge socket.** The card is never inserted from the front or from the side. For removal, after the top cover and common aluminium comb bar are removed, the card is lifted vertically upward out of the socket.
- The **card-edge socket is located at the bottom edge of the card**. Its purpose is to make the electrical connection and, secondarily, to support/stabilize the lower end of the card.
- The socket's own mounting orientation is **not prescribed**. A socket described by its manufacturer as vertical, horizontal, right-angle, angled, coplanar or similar may be used, provided its actual geometry and mounting arrangement accept the card moving downward from above and allow the contacts to mate correctly.
- Therefore, do not treat “vertical-mount socket” or “horizontal-mount socket” as a design requirement or a selection preference. These labels describe the connector's mounting/mating geometry, not the required direction of card service. Evaluate the manufacturer's drawing and the assembled card/backplane arrangement.
- The upper end of the card is independently restrained by the shared horizontal aluminium comb bar and its grooves. The bottom socket provides electrical contact and lower support; the top comb bar limits lateral rocking and accidental lift. Neither part is to compensate for a misaligned or mechanically incompatible other part.
- A candidate is acceptable only if the complete assembly permits straight top-down insertion and straight upward extraction without binding, scraping the card, imposing side-load on contacts, or requiring the bar to force the card into the socket. Confirm this with the exact socket drawing, PCB thickness/finger specification, backplane mounting arrangement and a physical fit test before freezing the PCB.
- The previous flexibility statement remains valid only for **socket mounting orientation**. It does not relax the fixed top-down card insertion direction.


### 13.2 Fixed backplane and socket mounting geometry — user correction (2026-12-07)

This subsection supersedes any interpretation in Sections 13 and 13.1 that the socket may be mounted vertically, at an angle, or in another orientation on a vertical backplane.

- The cabinet backplane PCB is **horizontal** in the chassis.
- The card-edge socket is mounted **horizontally on the horizontal backplane PCB**, at the card slot position, with its card-entry slot facing upward. The socket body/contact arrangement is supported by the horizontal backplane; the card-engaging slot projects upward.
- Each cabinet card is vertical when installed. Its lower edge is inserted directly downward from above into the upward-facing slot of the socket.
- The card is removed by lifting it vertically upward after removing the top cover and shared aluminium comb retainer.
- Thus the required assembly is a horizontal backplane PCB plus an upward-facing card-edge socket plus a vertical daughtercard. Do not select a socket arrangement that requires a vertical backplane, side insertion, front insertion or angled card entry.
- “Connector type is unrestricted” means the card-edge connector family/design may be chosen freely **within this fixed mounting geometry**. It does not mean the socket mounting orientation or the backplane plane is free to change.
- The bottom socket provides electrical contact and lower-card support. The shared horizontal aluminium comb bar engages the top edge of the vertical card to limit lateral rocking and accidental lift. The retainer must not force a misaligned card into the socket.
- Before freezing a candidate, verify its manufacturer's mechanical drawing confirms horizontal mounting on the backplane PCB, upward-facing card entry, the intended card thickness/contact arrangement, and straight top-down insertion/removal. Confirm the assembled geometry with a physical fit check.


### 13.3 Final clarification — horizontal backplane and upward-facing socket (2026-12-07)

This subsection supersedes the earlier ambiguity in Sections 13.1–13.2 about connector orientation terminology. The physical arrangement is fixed as follows:

- The cabinet backplane PCB lies **flat and horizontal** in the chassis.
- The card-edge socket is mounted on the backplane in its normal horizontal mounting plane, with the **card-entry slot facing vertically upward**. The socket sits on the horizontal backplane; it is not mounted on a vertical backplane and is not tilted.
- The daughtercard stands vertically. Its bottom edge is lowered straight down into the upward-facing slot. Removal is straight upward.
- The socket body and its contact arrangement must physically support this top-entry mating arrangement. Do not select a right-angle/side-entry connector merely because its catalogue description says “horizontal”; inspect the manufacturer's drawing and 3D model.
- Connector family/type remains open, but the assembled orientation is not: horizontal backplane, upward-facing socket slot, vertical daughtercard, straight top-down insertion.
- The socket supports and electrically connects the lower card edge. The common aluminium comb bar engages the upper edge to restrain rocking/lift. The bar must never be used to force the card into the socket.
- The manufacturer's mounting-orientation terminology may call this arrangement “vertical card entry” even though the socket is mounted on a horizontal PCB. The physical drawing, not the catalogue adjective, is authoritative.
