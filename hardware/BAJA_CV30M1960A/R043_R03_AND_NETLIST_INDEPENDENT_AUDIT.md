# BAJA R0.4.3 — independent audit of R03 transfer and pin/node draft

Checkpoint: `restore/baja-master-20261209-1725`

## 1. R03 transfer PCB file inspected

Library source: `BAJA_CV30M1960A_VERO_TRANSFER_R03.kicad_pcb` (5.3 kB), paired with:
- `BAJA_CV30M1960A_COPPER_1to1_MIRRORED_R03.pdf`
- `BAJA_CV30M1960A_DRILL_TEMPLATE_1to1_R03.pdf`

The KiCad file contains:
- a 55.88 × 73.66 mm Edge.Cuts rectangle;
- straight horizontal copper-strip segments on B.Cu at 2.54 mm row pitch;
- gaps representing strip cuts;
- no component footprints, no pads, no reference designators, no net declarations, no vias, and no electrical connectivity data.

The PDF itself explicitly labels the output as a mirrored Vero transfer and says it is not a newly routed PCB and must be checked before etching. The KiCad file also carries the text `SOURCE TRANSFER - NOT NETLIST VERIFIED`.

**Conclusion:** R03 is a stripboard copper/cut transfer, not a component PCB layout and not an electrically verified route. It cannot be used as evidence that any component-to-pad connection or netlist entry is correct. Keep it only as a geometry/cut reference.

## 2. Master pin/node CSV audit

The current `R043_MASTER_PIN_NODE_REGISTER_DRAFT.csv` is a useful first pin/node worksheet, but it is not yet a complete pin-level netlist.

Specific limitations found:
1. Many passive components are represented as two terminal pairs, but some multi-terminal devices are split across unrelated rows; this is readable as a worksheet, not as a normalized machine-importable netlist.
2. S2 physical lug numbering remains unresolved because the exact SPDT part/footprint has not been selected.
3. Potentiometer terminal numbering and viewing orientation are not tied to an exact manufacturer's drawing.
4. XLR capacitor polarity is intentionally unresolved; do not generate polarized footprints or order electrolytics until the DC bias is established.
5. The draft's resistor/capacitor designators are provisional. They must be reconciled against the source graphic and then frozen once, without duplicates.
6. The draft is missing an explicit component inventory completeness check against every visible passive in the full Rev.1 schematic and Bajaman's correction image.
7. No independent Vero strip-to-node crosswalk has been completed. The old cut list alone is not enough: each lead must be located on a numbered strip, and every copper cut must be checked for the intended isolation.

## 3. Topology checks that can be retained

The following functional pin relationships are consistent across the reconstructed schematic traces and TL072 DIP-8 pinout:
- Each TL072 section A: pin 1 OUT, pin 2 IN−, pin 3 IN+.
- Each TL072 section B: pin 7 OUT, pin 6 IN−, pin 5 IN+.
- TL072 pin 8 = +9V and pin 4 = GND in the original single-supply design.
- IC1b pin 6/7 are the VBIAS follower feedback/output node.
- IC3a pin 1/2 are the IC3a follower node.
- IC4b pin 6/7 are the IC4b follower node.
- S1 Taiway FS 3P-1 lug/common arrangement is retained only for that exact selected switch series/model; verify the PCB footprint's physical view/orientation before routing.
- XLR has no phantom power circuit.

These are functional relationships, not a claim that all component endpoint assignments have passed Vero verification.

## 4. Required next validation sequence

A. Build a complete component inventory directly from the full Rev.1 schematic and the author's correction graphic.  
B. Normalize every component to explicit pin rows: e.g. `Rxx.1 -> NODE_A`, `Rxx.2 -> NODE_B`, `ICx.1 -> NODE`, `S1.1 -> NODE`.  
C. Independently transcribe the Vero image into a strip map: row ID, hole/column, component lead, strip continuity, and cut locations.  
D. Cross-check every schematic node against the Vero connected components. Record mismatches; do not silently repair them by guessing.  
E. Produce a machine-readable netlist only after A–D.  
F. Then create a genuine component PCB with THT footprints, DIP-8 sockets, copper tracks, drill file, and manufacturing PDFs. Run KiCad ERC/DRC and inspect the rendered board.

## 5. Release status

- Schematic topology reconstruction: partial.
- Complete component inventory: not yet proven.
- Full pin-to-node netlist: not yet verified.
- Vero-to-netlist cross-check: not yet complete.
- Component PCB: not yet created.
- Fabrication PDFs: not yet release-ready.

No fabrication claim is made in this checkpoint.
