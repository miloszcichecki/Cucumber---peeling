# CAB-FENDER — cabinet card PCB placement and ground plan R0.1

Date: 2026-12-07  
Circuit authority: R0.7 TI TLE2074AIN cascade  
Mechanical authority: current active card envelope 58 mm × 175 mm (two modules side-by-side along the 175 mm length); supersedes the obsolete 120 × 58 mm line below; common daughtercard edge datum and shared top-retainer standard applies.  
Status: **PCB input package and electrical placement constraints; routing/DRC not yet released.**

## 1. User-approved mechanical flexibility

The selected mating interface is the HONGQIWEI 805 16P card-edge socket, 3.96 mm pitch, with opposing spring contacts engaging both PCB faces. The 16P convention is eight contact positions on one face plus eight opposing positions on the other; it is not a two-row 2×8 header on one face.

For this iteration:
- use eight logical active contacts on the selected face in this order: +12 V, −12 V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT, AGND;
- leave the opposing eight contact positions NC; do not assume opposing spring contacts are internally common;
- keep the edge interface as a replaceable mechanical block at the bottom edge of the card;
- exact contact numbering/orientation, accepted PCB thickness, edge-pad width/length, bevel, plating, insertion depth, socket tail and mounting-hole geometry remain provisional until checked against the actual 805 drawing/sample;
- do not move or alter the R0.7 filter network to accommodate connector changes.

The previous generic 2×8 / 2.54 mm placeholder is superseded. The current native placement generator still carries a generic 2×8 header solely as a temporary visual/electrical placeholder; it must not be used as the final mating footprint or fabricated.

The active two-module card envelope is 58 mm × 175 mm, with Twin and Bassman circuits side-by-side along the 175 mm length. The older 120 × 58 mm line is superseded and must not constrain the current card. Keep the card vertical in service and the backplane horizontal. Preserve the shared top-retainer keepout defined by the common daughtercard standard; its final width/height is to be coordinated across all card types rather than independently set on this card.

## 2. Circuit-to-CAD source mapping

The active electrical source is `device-validation/CAB_FENDER_FULL_CASCADE_TLE2074_TI_R0.4.cir`, not the ideal E-source deck. It contains the same validated R0.7 component values, but represents the 20 active sections as TI TLE2074 Level-2 amplifier channels.

The generated component mapping is:
- 67 fitted filter resistors, excluding only the two external 100 kΩ output-load assumptions;
- 26 fitted signal film capacitors;
- five TLE2074AIN PDIP14 packages, each with four amplifier channels;
- 10 local 100 nF bypass capacitors (one from +12 V to power return and one from power return to −12 V per package);
- two 10 µF / 25 V local bulk capacitors;
- one configurable 0 Ω ground-star link;
- one temporary 2×8 interface footprint.

The three 100 kΩ shunt/load resistors at the internal LF nodes are fitted parts and remain included in the 67-resistor count. Only `R_TW_FINAL_LOAD` and `R_B_FINAL_LOAD` are external receiving-input assumptions and are excluded from the card BOM.

Machine-readable source mapping: `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv`. The CSV records each fitted passive's two nets and each IC package's actual TI DIP14 pin mapping. The CSV is a CAD input manifest, not proof of a routed PCB.

## 3. Package and pin mapping

Use five TLE2074AIN plastic DIP14 sockets. Channel-to-package allocation is fixed as follows:
- U1A Twin LF buffer; U1B Twin active HP2; U1C Twin splitter; U1D Twin inverter.
- U2A–U2D Twin MFB T1–T4.
- U3A Twin summer; U3B Twin final LP2; U3C Bassman LF buffer; U3D Bassman active HP2.
- U4A Bassman LF output buffer; U4B Bassman inverter; U4C Bassman B1; U4D Bassman B2.
- U5A Bassman B3; U5B Bassman B4; U5C Bassman summer; U5D Bassman final LP2.

For each DIP14: pin 4 = +12 V; pin 11 = −12 V. Channel pins follow TI TLE2074AIN DIP14 top-view pinout: A (OUT/IN−/IN+) = 1/2/3; B = 7/6/5; C = 8/9/10; D = 14/13/12. Verify symbol and footprint pin numbering against TI package drawing before release.

## 4. Ground and rail implementation

Use two distinct connector nets:
- `AGND`: low-level audio signal reference. All circuit nodes represented by SPICE node 0 map to AGND.
- `PWR_0V`: supply midpoint / power-return conductor.

Add R68, a 0 Ω THT link, between PWR_0V and AGND immediately inside the card's power-entry area. This is the single-point star bond for this card. Do not add any other AGND↔PWR_0V copper connection or plane merge elsewhere on the card.

All local 100 nF rail bypass capacitors and the two 10 µF bulk capacitors return to PWR_0V, not to the AGND signal-routing spine. Signal-network ground returns remain AGND. R68 is the only intentional connection between those two nets on the card. This keeps bypass-current loops local to the power-return entry while defining the analogue reference relative to the ±12 V rails.

The separate AGND conductor remains present through the card interface and must not be deleted or merged in the harness. Main Board 1 ↔ Main Board 2 audio-ground cable remains a separate system-level conductor as previously agreed. Before final system wiring, check the PSU star, chassis bond and all other board-ground bonds to ensure there is no second system-level AGND↔PWR_0V connection that would create a loop. R68 may be removed only if the final system grounding analysis explicitly locates the sole star elsewhere; do not omit it by accident.

## 5. Placement order and functional zoning

Place in signal-flow order, not by arbitrary reference-designator grouping:
1. Card interface and power entry at the bottom edge, with R68 adjacent to PWR_0V/AGND entry.
2. Twin LF chain: 47 nF / 31.0 kΩ input dipole, U1A, HP2 network/U1B, attenuation and U1C splitter.
3. Twin upper-band block: U1D inverter, U2A–U2D MFB branches, U3A summer, U3B final LP2 and 680 Ω output isolator.
4. Bassman LF block: 47 nF / 33.2 kΩ input dipole, U3C, HP2/U3D, attenuation and U4A output buffer.
5. Bassman upper-band block: U4B inverter, U4C/U4D/U5A/U5B MFB branches, U5C summer, U5D final LP2 and 680 Ω output isolator.
6. Keep the two 680 Ω output isolators close to the output contacts. Keep high-impedance input nodes away from final outputs and switching contacts.
7. Place each 100 nF capacitor immediately adjacent to its IC supply pins. Put C37/C38 bulk parts beside the rail entry/star region.

Keep parallel MFB branches compact and matched in layout where practical. Do not share a high-impedance summing node with a long connector trace. Route each summing feedback loop tightly around its op-amp pins.

## 6. Home-etch design rules — provisional until CAD DRC

- One copper layer only on the card; use THT parts and explicit wire links/jumpers for unavoidable crossovers.
- No plated vias are assumed. Every net must be reachable on the copper face or via a documented insulated wire link.
- Use 0.40 mm minimum signal track as the initial routing rule; use 0.60 mm for +12 V, −12 V and PWR_0V distribution, subject to current/temperature and etch-process checks.
- Use 0.40 mm minimum clearance as an initial conservative home-etch rule; widen around connector contacts and board edges.
- Do not use a ground pour as a substitute for deliberate AGND/PWR_0V separation. If a pour is added, it must be assigned to exactly one of those nets and respect the single R68 bond.
- Keep reference designators, values and footprint outlines on F.Fab for the separate assembly/layout print. F.SilkS is deliberately blank and is not part of the toner-transfer artwork.
- Provide accessible test pads for +12 V, −12 V, PWR_0V, AGND, TWIN_IN, TWIN_OUT, BASSMAN_IN and BASSMAN_OUT where space allows.

## 7. Release gates

Not yet completed:
- native KiCad schematic capture and ERC;
- physical placement and routed single-sided copper;
- documented jumper list and jumper wire lengths;
- PCB DRC and clearance review;
- 1:1 print scale verification;
- toner-transfer artwork, drill drawing and board outline export;
- physical connector coupon and mechanical stack-up verification.

No fabrication-ready or DRC-PASS claim is made by this R0.1 document. The current generated 160 × 78 mm placement is explicitly nonconforming to the 120 × 58 mm mechanical envelope and must be regenerated before any daughtercard copper routing.


## 8. Common daughtercard connector datum and retention

This card conforms to the system-wide mechanical contract in `COMMON_DAUGHTERCARD_EDGE_DATUM_AND_RETENTION_STANDARD_R0.1.md`. Its edge-contact start, contact sequence, seated position and top-retention land must use the same common datum as microphone, output, selector and power-interface cards. Do not set a card-specific connector setback. The complete installed card envelope must remain behind the front-panel inner plane with positive tolerance clearance. The shared continuous top retaining flat/bar must retain this card together with every other installed card without point-loading or bending the laminate.

The 58 × 175 mm outline remains the active component-placement envelope; exact edge-contact copper geometry and connector mating depth remain open until the purchased connector drawing/sample is verified. This card is not mechanically or electrically released for fabrication.
