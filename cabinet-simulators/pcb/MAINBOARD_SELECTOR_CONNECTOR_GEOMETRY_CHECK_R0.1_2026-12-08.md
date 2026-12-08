# MAINBOARD SELECTOR CONNECTOR GEOMETRY CHECK R0.1 — 2026-12-08

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Board inspected: `cabinet-simulators/pcb/MAINBOARD_VARIANT_2_PLACEMENT_BASE_R0.1_2026-12-08.kicad_pcb`
Board blob SHA inspected: `46391ba5484c29ecc7fdf943ab8dc8d28357e915`

## 1. User-approved connector hierarchy

1. **Preferred:** one 2×4 connector, two rows with four pins in each row.
2. **Fallback:** two separate four-pin connectors, placed wherever the PCB allows.
3. **Last resort:** four separate two-pin connectors, placed wherever the PCB allows.

All three options carry the same eight independent selector throws to one external physical 1P8T selector. They do not create multiple selectors and do not electrically combine any of the eight outputs.

## 2. Preferred real connector candidate

- Manufacturer: Amphenol FCI.
- Header: **75869-132LF**.
- Form: vertical, shrouded, through-hole, double row, 8 positions, 2.54 mm pitch.
- Mating half listed by manufacturer: **71600-008LF**.
- Header manufacturer-listed housing height: 9.57 mm.
- Header manufacturer-listed tail length: 3.05 mm.
- Header contact current rating: 3 A; the IDC receptacle 71600 series is listed at 1 A continuous, so treat the mated cable assembly as a 1 A-rated connection unless the exact specification says otherwise.
- IDC receptacle drawing: low-profile strain relief maximum profile height 14.8 mm; standard strain relief 16.8 mm. For N=4 positions per row, the low-profile cover's nominal width is (4×2.54+4.47)−0.08 = 14.55 mm. The drawing also shows cable entry can be oriented to either side. These are receptacle profile dimensions, not a verified total mated height above the PCB.
- The 71600 drawing identifies 71600-2YYLF as the central-key / low-profile-strain-relief family. For the 8-position version, the candidate part number is 71600-208LF. The standard 71600-008LF uses standard strain relief.
- 71600-008LF / 71600-208LF are IDC ribbon-cable receptacles for 28–30 AWG conductors.
- The manufacturer's recommended PCB hole pattern specifies Ø1.02 ±0.08 mm holes and 2.54 ±0.08 mm row/column pitch.

Sources:
- Amphenol 75869-132LF product page: https://www.amphenol-cs.com/product/75869132lf.html
- Amphenol 75869 drawing / dimensional data: https://datasheet.octopart.com/75869-132LF-Amphenol-Communications-Solutions-datasheet-13479546.pdf
- Amphenol 71600 IDC receptacle drawing, including low-profile/standard strain-relief dimensions: https://cdn.amphenol-cs.com/media/wysiwyg/files/drawing/71600.pdf
- 71600-208LF product listing and attributes: https://www.mouser.pl/pl/ProductDetail/Amphenol-FCI/71600-208LF

The 3 A rating is a connector contact rating, not a reason to route any audio signal or power trace at a particular width. PCB copper width remains determined by the actual circuit current, voltage drop and fabrication robustness.

## 3. Existing Variant 2 footprint and position

The inspected Variant 2 board already contains one provisional footprint:
- Reference: `J_SEL`
- Footprint: `FCI_75869_132LF_2x4_2.54_THT_CANDIDATE`
- Board position: X=120.0 mm, Y=86.5 mm, rotation 0°.
- Courtyard: X=110.8…129.2 mm, Y=81.4…91.6 mm.
- Courtyard envelope: **18.4 × 10.2 mm**.
- Eight pad centers: four columns at X offsets −3.81, −1.27, +1.27, +3.81 mm; two rows at Y offsets ±1.27 mm.
- Pad pitch: 2.54 mm in both directions.
- Pad diameter in candidate footprint: 1.70 mm.
- Drill in candidate footprint: 1.02 mm, matching the nominal recommended hole size in the manufacturer's drawing.

This confirms that the preferred single 2×4 connector is already represented in the current Variant 2 placement base. There is no reason to split it into two connectors before the preferred option has been fully checked.

## 4. Copper geometry implications at J_SEL

Adjacent pad center spacing is 2.54 mm. With 1.70 mm circular pad diameter, fixed pad-edge clearance is:

`2.54 − 1.70 = 0.84 mm`

This 0.84 mm pad-to-pad clearance is an unavoidable consequence of the selected 2.54 mm connector pitch and 1.70 mm pad diameter. It is below the preferred 1.00 mm pad-to-pad clearance, but it is a fixed connector land geometry, not a routed track gap.

Routing rule at J_SEL:
- Do not route any track between adjacent connector pads.
- Escape every selector signal laterally/outward from its pad before entering the wider routing corridors.
- Maintain at least 1.00 mm track width and 1.00 mm copper-edge clearance for the routed tracks and their pad escapes.
- Check track-to-pad clearances separately; do not let an autorouter squeeze tracks through the 0.84 mm fixed pad gaps.
- Keep the 1.70 mm pads unless a fully validated connector-specific alternative footprint demonstrates adequate annular ring and hand-solder robustness. Reducing the pad to 1.50 mm would mathematically create 1.04 mm pad-edge spacing, but with a 1.02 mm drill the annular ring would fall to only 0.24 mm radially; this is not adopted as a default because it reduces tolerance for hole registration and home soldering.

## 5. Board-level preliminary clearance

Using the current 140 mm board width and the current J_SEL courtyard:
- Right board edge: X=140.0 mm.
- J_SEL courtyard right edge: X=129.2 mm.
- Nominal courtyard-to-board-edge clearance: **10.8 mm**.
- Slot 4 card center plane: X=103.8 mm.
- Slot 4 card facing surface used in the mechanical study: X=104.6 mm.
- J_SEL courtyard left edge: X=110.8 mm.
- Nominal planar distance from Slot 4 facing surface to J_SEL courtyard: **6.2 mm**.

These are 2D placement distances only. They do not prove the mating IDC receptacle, cable bend, extraction tool, strain relief or cable bundle clears the rack and CAB-card insertion/removal envelope. The 71600-208LF drawing gives a 14.8 mm maximum low-profile strain-relief profile and 14.55 mm cover width for 2×4; this profile dimension must not be treated as the complete mated height without the 3D model.

## 6. Pin assignment for the preferred 2×4 connector

The current Variant 2 pad-net mapping is consistent with the physical two-row layout:

| Physical row | Header pins | Net assignment |
|---|---|---|
| Row A | 1, 3, 5, 7 | SLOT1_SIM_A_OUT, SLOT2_SIM_A_OUT, SLOT3_SIM_A_OUT, SLOT4_SIM_A_OUT |
| Row B | 2, 4, 6, 8 | SLOT1_SIM_B_OUT, SLOT2_SIM_B_OUT, SLOT3_SIM_B_OUT, SLOT4_SIM_B_OUT |

The pin map keeps the eight feeds independent until the external 1P8T selector. The external selector common remains a separate wire to MAINBOARD 2 (CAB_SELECTED); it is not one of the eight J_SEL contacts.

## 7. Netlist-to-footprint consistency check

The eight J_SEL pad assignments were independently read from both:
- `MAINBOARD_PAD_NETLIST_R0.3.csv`, and
- the actual `J_SEL` pad-net assignments embedded in the Variant 2 KiCad PCB.

All eight assignments match pin-for-pin:
- Pins 1/3/5/7 are the four SIM_A feeds for Slots 1/2/3/4.
- Pins 2/4/6/8 are the four SIM_B feeds for Slots 1/2/3/4.
- The physical footprint places pins 1/3/5/7 in one row and pins 2/4/6/8 in the opposite row.

No pad/net reassignment is needed for the preferred 2×4 candidate. This is a static consistency check only; it is not an electrical continuity test or KiCad DRC result.

## 8. Fallback connector arrangements

The two-four-pin and four-two-pin alternatives are not dimensioned in this check because no exact real part numbers and mating cable assemblies have been selected for them. They should not be substituted based on an abstract pin-count comparison alone. If needed, each fallback must be checked for:
- actual through-hole footprint and drill pattern,
- full mating connector body and cable exit,
- cable bend radius and strain relief,
- manual insertion/removal access,
- card-slot insertion keep-outs,
- wide F.Cu track escape geometry,
- availability and cost of the real mating parts.

## 9. Current engineering conclusion

**Keep the single J_SEL 2×4 connector as the preferred Variant 2 solution.** Its nominal PCB footprint is compact and already present in the placement base. The fixed pad-to-pad gap is 0.84 mm; avoid routing between pads and escape laterally.

Do not declare the connector mechanically released until the 71600-208LF low-profile mating receptacle, cable-entry direction, ribbon-cable bend and strain-relief envelope are checked against the real rack geometry. Do not declare the PCB fabrication-ready: Variant 2 still has zero routed track segments and zero vias, and no KiCad DRC or 3D assembly validation has been run.
