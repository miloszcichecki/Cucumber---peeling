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
- Modular vertical cards inserted and removed from above after removing the enclosure's top cover, all using the common 60 x 90 mm card format defined below. The final card count is governed by the expanded system inventory in Section 8, not by the initial four-card prototype.
- Cards sit in simple side guides/slots fixed to the enclosure or a small card cage; the guides provide alignment and take mechanical loads.
- At the bottom (or lower rear edge) each card mates with a fixed backplane using a suitable card-edge socket. The connector is electrical, not the primary structural support.
- To service one card, disconnect power, remove the top cover, release any simple retention bar, and lift only the required card vertically. No need to remove neighbouring cards.
- Keep signal and power paths short by placing the backplane/selector interface close to the card connectors. This also avoids a bundle of long individual flying leads.

Standard card format confirmed by user (2026-12-07):
- The earlier 60 mm card height x 90 mm depth/length is a provisional envelope, not a released dimension. The system is intended for a 2U rack enclosure; therefore the usable internal vertical height must be calculated after allowing for the bottom backplane, edge-socket body, PCB seating, guides, top retention, enclosure skins and card extraction clearance. Reduce card height if required.
- Prefer a common card interface and repeatable mechanical format for cabinet, microphone, selector and expansion modules, but do not force every module to use an identical PCB outline if doing so wastes 2U space or creates unnecessary complexity. Keep the card-edge mating datum and electrical interface common wherever practical.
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
- Compare the actual enclosure layout and dimensions before freezing slot pitch. Include the complete expanded card inventory, card width/height, connector body and insertion depth, finger area, guide thickness, top-cover opening, extraction clearance, wire bend radius, selector/backplane location, ventilation, PSU and transformer separation, and mounting access.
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

The user accepts a compact PCB carrying the common input and output buffers if the component count remains small. Preferred concept for evaluation:

- The rotary selector is mounted through the front panel using its bushing/nut. Its solder terminals are electrically connected to a compact PCB carrying the minimum buffer and support components.
- The PCB may be soldered to the selector terminals, but the selector bushing/PCB solder joints must not be the sole mechanical support for a board with meaningful mass or external cable loads. Add a small panel standoff, bracket, or other mechanical support if required.
- Use short, controlled signal paths between selector contacts and buffer inputs/outputs. Keep the two selector poles' position mapping identical and preserve break-before-make switching.
- Any external signal, power or control wiring leaving this small board must use keyed/polarized connectors or secured wiring with strain relief. Do not leave loose unsleeved leads.
- Verify that the added buffers preserve the validated 680-ohm output isolation assumption, output loading, noise performance and stability. The existing R0.7 cabinet-card validation does not automatically validate this new shared interface stage.
- Compare this selector-mounted board against a small separately mounted interface PCB near the selector. Choose based on mechanical support, serviceability, wiring length and noise—not convenience of soldering alone.

### 8.5 Required next design artefacts before connector selection

1. A system block diagram showing all six speaker simulations, eight microphone options, two independent mic-selection paths, OUTPUT, PSU, transformer and the reserved expansion module.
2. A physical-card inventory mapping each function to a 60 x 90 mm card (including any combined functions) and giving the resulting slot count.
3. A per-card edge-connector pin budget: power rails and currents, audio inputs/outputs, returns, control/ID, test/service needs and explicit spare contacts.
4. A preliminary enclosure envelope with card stack, selector location, PSU area, transformer mounting, ventilation and cable entry.
5. A shortlist of real card-edge sockets with datasheets and Polish/EU availability. Select the socket only after the pin budget and board thickness constraints are known.

Until these artefacts exist, connector family, contact count, pitch, pin numbering, slot pitch and enclosure layout remain OPEN. The requirements above extend the earlier four-card concept; they do not alter the validated R0.7 electrical filters or their simulation results.


## 9. Corrected speaker-simulation count and 2U mechanical envelope — user clarification 2026-12-07

### 9.1 Corrected total capacity

- The target is **eight speaker/cabinet simulations**, not six.
- They are planned as **four dual-simulation cards**, with two independently selectable speaker simulations on each card.
- Two simulations are already present in the current Fender work: Twin and Bassman.
- Six further speaker simulations are future expansion, not part of the immediate release.
- The initial hardware effort remains focused on completing and implementing the current Fender Twin/Bassman pair. The next development family after that is the microphone module.
- The platform should support adding further dual-simulation cards later, or replacing a card with another compatible card. The user does not require all eight simulations to be populated from day one.
- The selector architecture must ultimately allow selection among all eight speaker simulations. The existing 2P8T selector concept may be suitable for an eight-choice bank, but its exact role and pole/contact requirements must be checked against the full signal-routing architecture, including the two simulations per physical card. Do not assume one 2P8T switch alone automatically selects the correct input and output of all eight circuits without a complete switching truth table.

### 9.2 2U rack height is the controlling mechanical constraint

- The enclosure target is 2U rack format. Nominal external 2U height is 88.9 mm; usable internal height is smaller and must be measured from the selected enclosure/chassis drawing or actual sample.
- The previous 60 mm vertical card height is **not frozen**. It is only a provisional target and may need to be reduced.
- Produce a dimensioned vertical cross-section including: chassis bottom, backplane PCB, edge-socket body and mating depth, card bottom/finger region, usable active PCB height, guide rails, top retention bar, top cover and the clearance needed to lift a card out.
- The card's vertical insertion/removal path must fit through the top opening. Check whether a full-height card can be lifted far enough to disengage the edge socket before it hits the top cover or other hardware.
- The edge connector may sit on a narrow lower backplane strip, but the connector body and PCB seating geometry must be included in the height budget; do not count only the PCB outline.
- A moderate enclosure depth is acceptable. Do not make the chassis deeper than needed, but choose depth only after accounting for the 90 mm provisional card depth, connector/backplane, rear-panel wiring bend radius, front-panel selector clearance, PSU area and transformer separation.

### 9.3 Common interface versus identical card outline

Compare two compatible approaches before fixing the mechanics:

A. **Common card format:** all cabinet and microphone cards share the same PCB outline and edge connector location. This simplifies spare cards, guides, backplane and future replacement, but the outline must fit the 2U height.

B. **Common electrical/mechanical interface with more than one PCB outline:** all cards share the same edge-contact datum, pin assignment conventions and insertion direction, while some cards may be shorter or use a different depth if the 2U packaging or component layout benefits. This offers flexibility but must not create incompatible mechanical insertion or ambiguous slot assignment.

Preferred direction: preserve one common card-edge interface and insertion datum; keep the PCB outline common if it fits without compromising the 2U envelope. Do not insist on a 60 mm card height if the dimensioned stack-up proves it too tall.

### 9.4 Modular population and future replacement

- The chassis/backplane should be designed for the intended future module count, but initial assembly may populate only the Fender pair and the modules needed for the first working system.
- Future dual-simulation cards should be replaceable without redesigning the backplane, provided their power, signal, grounding and control requirements stay within the defined interface.
- Do not reserve one physical slot per speaker simulation if two simulations can reliably share one card and one selector-controlled module interface.
- Establish whether each dual-simulation card has its own local selector or whether a central selector addresses all eight logical simulations. Compare switch complexity, signal loading, control wiring and user operation before choosing.
- The two microphone paths are independent functional channels. Their selection and level controls must remain independent even if microphone simulation circuits share physical cards.

### 9.5 Immediate design sequence

1. Close the current Fender Twin/Bassman electrical and physical implementation scope without designing all future speaker cards now.
2. Draw a system-level block diagram for eight logical speaker simulations, four dual-simulation card positions, two independent microphone paths with eight options each, output stage, PSU and separately mounted transformer.
3. Draw a 2U vertical cross-section and derive the maximum card height from the actual chassis and connector stack-up.
4. Decide whether the common card outline can fit; if not, retain the common edge interface and reduce card height or use a documented shorter outline.
5. Define how the selector addresses eight logical speaker simulations across four physical cards; produce a switching truth table before selecting the switch.
6. Continue with the microphone module after the current Fender pair is closed. Keep future speaker-card circuits as planned expansion, not as a blocker to the current release.
