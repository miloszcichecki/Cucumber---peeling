# MAINBOARD — 4-slot card bus and 2P8T selector map R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Status: electrical connectivity definition; connector pad numbering and PCB routing not yet released.

## Card slots

Each of the four HONGQIWEI 805 16P sockets uses one contact face for the eight active logical conductors. The opposing eight contact positions are NC. This is deliberate: it gives eight independent circuits without assuming the opposite spring contacts are internally common or introducing eight unplated through-board jumpers on the single-sided card. The selected face and physical numbering must be established from the actual connector drawing/sample before footprint release.

Active functional positions (not manufacturer pin numbers):
1. +12V
2. -12V
3. PWR_0V
4. TWIN_IN
5. TWIN_OUT
6. BASSMAN_IN
7. BASSMAN_OUT
8. AGND

All four slots use identical order. The 805 16P opposite face positions 1–8 are NC.

Actual logical net names are slot-specific in the PCB netlist:
- Slot 1: `S1_TWIN_IN`, `S1_TWIN_OUT`, `S1_BASSMAN_IN`, `S1_BASSMAN_OUT`
- Slot 2: `S2_TWIN_IN`, `S2_TWIN_OUT`, `S2_BASSMAN_IN`, `S2_BASSMAN_OUT`
- Slot 3: `S3_TWIN_IN`, `S3_TWIN_OUT`, `S3_BASSMAN_IN`, `S3_BASSMAN_OUT`
- Slot 4: `S4_TWIN_IN`, `S4_TWIN_OUT`, `S4_BASSMAN_IN`, `S4_BASSMAN_OUT`

This distinction is essential: the repeated function labels in the connector map are not common electrical nets.

## Input distribution

- Panel INPUT enters MAINBOARD and feeds U6 TLE2071AIP non-inverting unity buffer.
- U6 pin 3 = INPUT; pins 2 and 6 connected; pin 7 = +12V; pin 4 = -12V.
- R1 1.00 MΩ from INPUT to AGND.
- U6 output pin 6 connects to Pole 1 common only. It must not be tied directly to the eight card input contacts.
- No second input buffer is added to the cabinet card.

## Output selection

One mechanically ganged 2P8T break-before-make selector:
- Pole 1 common receives BUFFER_OUT from U6; throws 1–8 connect separately to the eight slot-specific card inputs.
- Pole 2 common is MAINBOARD OUTPUT; throws 1–8 connect separately to the eight slot-specific card outputs.
- The eight input nets and eight output nets are all distinct. Do not join the same functional pin across different slots; the selector must isolate every unselected card.
- There is no shared output buffer after the selector.
- Existing 680 Ω isolators remain on the cabinet daughtercard, before TWIN_OUT/BASSMAN_OUT.

| Selector position | Card slot | Model | Pole 1 throw | Pole 2 throw |
|---:|---:|---|---|---|
| 1 | 1 | Twin | Slot1 TWIN_IN | Slot1 TWIN_OUT |
| 2 | 1 | Bassman | Slot1 BASSMAN_IN | Slot1 BASSMAN_OUT |
| 3 | 2 | Twin | Slot2 TWIN_IN | Slot2 TWIN_OUT |
| 4 | 2 | Bassman | Slot2 BASSMAN_IN | Slot2 BASSMAN_OUT |
| 5 | 3 | Twin | Slot3 TWIN_IN | Slot3 TWIN_OUT |
| 6 | 3 | Bassman | Slot3 BASSMAN_IN | Slot3 BASSMAN_OUT |
| 7 | 4 | Twin | Slot4 TWIN_IN | Slot4 TWIN_OUT |
| 8 | 4 | Bassman | Slot4 BASSMAN_IN | Slot4 BASSMAN_OUT |

The first cabinet card occupies positions 1 and 2. Slots 2–4 remain empty until future cards are fitted; no artificial loads or shorting links are added.

## Power and ground

- J_PWR is a 3-position THT screw terminal: pin 1 +12V, pin 2 PWR_0V, pin 3 -12V.
- Distribute rails to all four card slots.
- AGND is a separate audio-reference bus to each card slot; do not merge it into PWR_0V on MAINBOARD.
- Do not add a MAINBOARD AGND/PWR_0V bond. The cabinet-card R68 is the configurable local bond; final system star/bond policy must be checked across all boards and chassis before harness assembly.
- U6 local bypass: 100 nF +12V to PWR_0V, 100 nF PWR_0V to -12V, 10 µF per rail at board entry. Negative bulk capacitor positive terminal to PWR_0V.

## External interfaces

- INPUT jack signal and sleeve: signal to INPUT, sleeve/shield to AGND per final chassis bond review.
- OUTPUT jack signal from Pole 2 common; sleeve/shield to AGND per final chassis bond review.
- Selector harness requires 18 signal conductors (2 commons + 16 throws); use keyed, strain-relieved connector and explicit pin table when exact switch is selected.
- Test points: +12V, PWR_0V, -12V, AGND, BUFFER_OUT, OUTPUT.

## Explicit non-decisions

- This document does not design the PSU.
- Screw-terminal exact pitch/order code is not frozen; nominal 5.08 mm remains a CAD datum.
- Connector manufacturer's physical pin numbering, active face, exact socket body/holes/tails, card thickness and edge-pad dimensions remain OPEN.
- This is not a routed PCB or fabrication package.


## Important interpretation — complete selector wiring vs. DRC-open pairs

The complete audio interface is **16 distinct slot-to-selector throw connections**, not six:
- Four card slots × two modules per card = eight selectable cabinet modules.
- Each module has one dedicated input and one dedicated output.
- Therefore each slot exposes four separate audio nets on card contacts 4–7: TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT.
- Across four slots this is 16 distinct audio nets, each connecting only to its matching selector throw.
- The selector harness has 18 signal conductors total: two pole commons plus those 16 throws.

The DRC unconnected-item report and generated wire-jumper schedule list **only the connections still open on that particular generated PCB revision**. They are not a complete selector pinout and are not a count of the eight modules. The open list changes as routing improves: for example, run #316 reported six open pad pairs, while the subsequent run #317 DRC reported five. A missing item in that list may already be connected by F.Cu copper; it must not be interpreted as a missing functional signal.

The four power/reference conductors (+12V, -12V, PWR_0V and AGND) go directly to every card slot through the edge connectors. They do not pass through the audio selector. The opposite eight spring contacts remain NC.

**Signal operation in the current approved topology:** the two poles of one mechanically ganged 2P8T break-before-make switch move together. Pole 1 routes BUFFER_OUT to the input of the selected module; Pole 2 simultaneously routes that same module's output to OUTPUT. Thus only one module receives the audio signal at a time. All installed cards receive their supply/reference rails, but the unselected modules are not processing the input signal.

A different topology in which BUFFER_OUT is distributed to all eight module inputs continuously and only outputs are selected is possible in principle, but it is **not** the current netlist. It would change the loading and isolation conditions and requires an explicit design review and approval before any netlist or PCB changes. Do not silently convert the current design to that topology.
