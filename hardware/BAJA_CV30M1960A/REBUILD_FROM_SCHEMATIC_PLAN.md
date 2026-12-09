# BAJA CV30M1960A — clean PCB rebuild from schematic

Date: 2026-12-10
Branch: `rebuild/baja-cv30m1960a-schematic-first`
Base: `restore/baja-master-20261209-r045-component-pcb` @ `3139ae52d4c2bee33c976e2dcbb322d983cf8a97`

## User direction — controlling
Discard the Vero/Veroboard placement as a PCB layout basis. Do not copy its strip positions, hole coordinates, component geometry, or cut map into the new PCB. It may be consulted only as historical cross-check evidence where the corrected author schematic is ambiguous. Design a genuinely new conventional single-sided THT PCB for toner transfer, routed from the electrical schematic and verified netlist.

## Stop / supersede
All R043/R044/R045 placement and autoroute candidates are superseded as layout starting points. Do not continue shifting S1/S2/P1/P2 on the old placement. Do not treat Freerouting output from those boards as progress toward the new layout. Preserve those branches only as forensic history.

## Evidence available in repository
- `R043_MASTER_NETLIST_STATUS.md`: source assets and known topology corrections; explicitly says several passive connections and the full inventory remain unclosed.
- `R043_NETLIST_REBUILD_STATUS.md`: traced blocks and unresolved items.
- `R043_PHYSICAL_PIN_CLOSURE.md`: Q1, S1 and S2 physical/electrical mapping.
- `R043_MASTER_COMPONENT_INVENTORY_DRAFT.csv`: 66 numbered references, but several values marked provisional.
- `R043_MASTER_PIN_NODE_REGISTER_DRAFT.csv`, `R043_NORMALIZED_PIN_NODE_REGISTER_DRAFT.csv`, `R043_PAD_TO_NET_ASSIGNMENT.csv`: draft pin/net data only.
- `BAJA_CV30M1960A_R043_REGISTER_DERIVED_R1.net`: register-derived export, explicitly not a native schematic export and not independently electrically verified.
- User-supplied Rev.1 schematic GIF and prototype/Vero images are in Gmail attachments; Vero files are not the PCB layout authority.

## Corrections already recorded for review
- Q1 Toshiba 2SK117 package mapping: pin 1 drain, 2 gate, 3 source (confirm purchased package).
- S1 Taiway FS 3P-1: commons 2/5/8; effect 2-1, 5-4, 8-7; bypass 2-3, 5-6, 8-9; no connection between lugs 3 and 6.
- S2 logical PRE = IC1 pin 3 node; TUBE = 4k7/4k7 divider junction; COM feeds 100n tube-filter input. Exact physical toggle model/pad map is open.
- XLR balanced line output; no phantom power.
- Omit 1M5 input shunt only if author-confirmed correction source is retained.
- Separate user correction graphic indicates mid network 33n / 5k6 / 33n and 25kB control detail; reconcile exact connections and any later approved modifications before freeze.
- Forum-derived claims about S2 PRE row G, LED 33k, LED resistor, 18–30V supply and other changes must be reconciled against original author posts. Do not apply a summary without its evidence. Existing draft inventory conflicts with some later summarized corrections; resolve, do not guess.

## Hard PCB requirements
- Conventional new PCB, not stripboard.
- Single copper layer only; no vias.
- THT parts and four socketed DIP-8 dual op-amps.
- Practical toner-transfer geometry: conservative trace/space, thermal relief, drill sizes and pad annuli; mirrored 1:1 copper PDF plus drill/placement/BOM.
- Keep signal flow physically grouped; short high-impedance input/JFET and op-amp feedback loops; separate noisy LED/power return from low-level signal return and join at a deliberate ground point.
- Use real footprints for the exact Taiway 3PDT, selected SPDT toggle, pots, jacks, XLR and DIP sockets. Do not freeze generic switch footprints.
- Board dimensions and supply voltage are not yet authoritative/frozen.

## Mandatory gates before PCB placement
1. Retrieve the actual author-corrected schematic/forum correction sources; record URLs/post IDs and images.
2. Finish the full component inventory and values, including all passive pins and polarities. Resolve inventory inconsistencies.
3. Independently derive a pin-to-net table from the corrected schematic; do not copy the existing register as truth.
4. Cross-check every endpoint against the register and prototype only as corroboration; document every mismatch.
5. Produce native KiCad schematic and run ERC; independent second pass over all IC pins, power/bias, switch states, balanced output and control terminals.
6. Only after gates 1–5 pass, assign footprints and create a fresh placement from scratch.
7. Route manually/algorithmically as a one-layer board; inspect every connection and run DRC plus netlist equivalence.
8. Export 1:1 mirrored toner-transfer PDF and drill files only after all checks pass.

## Current honest status
The repository does NOT currently contain a native `.kicad_sch` at the intended path. The current R1 netlist is derived from a draft register, not generated from a schematic. Some component values and endpoint assignments are explicitly provisional or unresolved. Therefore, a new PCB can be started from this evidence only after the electrical source reconstruction is closed; producing copper artwork before then would risk fabricating an incorrect circuit.
