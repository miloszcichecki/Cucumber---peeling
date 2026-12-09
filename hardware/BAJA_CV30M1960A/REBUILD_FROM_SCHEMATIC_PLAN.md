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


## Source recovery update — 2026-12-10 00:01 CET

The actual author Rev.1 schematic was recovered from the user's Gmail attachment and visually inspected at 3934 × 1076 px:
`Baja CV30M1960A tube driven cabinet simulator rev 1 060418.GIF` (message date 2026-12-09).
The separate user correction graphic was also recovered and inspected:
`Новый точечный рисунок - копия.png` — it explicitly shows the 25kB mid control as a rheostat with wiper strapped to the MID_IN end, in parallel across IC3A_OUT and MID_IN; the 33n / 5k6 / 33n branch remains. R12 series resistor is 12k.

### Confirmed schematic-level topology to carry into the clean design
- Single +9 V supply and VBIAS reference; IC1b buffers VBIAS_RAW generated by 10k/10k divider and 1uF decoupling.
- Q1 Toshiba 2SK117 source-follower input; omit original 1M5 shunt from corrected build (author-confirmed).
- S1 true-bypass 3PDT with separate input-grounding and jack-bypass poles; no connection between lugs 3 and 6.
- IC1a gain stage; PRE selector branch is the Q1 source coupling-cap output / IC1 pin 3 node, not IC1A_OUT.
- TUBE branch is IC1A_OUT through 1uF and 4k7 into a 4k7-to-VBIAS attenuator; S2 common then goes through 100n into the speaker-response filter.
- IC3a and IC3b are unity buffers; IC4b is a unity buffer. IC4a is an active filter with 15k feedback in parallel with a 22n–6k8–22n frequency-dependent branch.
- Balanced output is IC3b direct leg and IC2b unity inverter about VBIAS; both legs use 1k and 220uF series coupling to XLR pins 2/3; pin 1 is ground. No phantom power.
- Four TL072 DIP-8 devices, pin 8 +9 V and pin 4 GND.

### Important conflict found in repository trace notes
`R043_IC1A_IC2A_S2_TRACE.md` incorrectly calls IC2a a unity follower and says pins 1 and 2 are tied. This is contradicted by the full Rev.1 drawing and by `R043_ELECTRICAL_PIN_AUDIT_STAGE1.md`: IC2a is an active shaping stage with R29=10k and C07=330p feedback from pin 1 to pin 2; pin 3 is the non-inverting input. Do NOT short IC2 pins 1 and 2. The stage1 audit is the correct interpretation for this section; the older trace note must be corrected before any KiCad schematic is generated.

### Active endpoint table status
`R043_ACTIVE_PIN_NODE_REGISTER_DRAFT.csv` currently contains 170 active terminal rows, 67 fitted references and 48 named nodes, plus the separate optional R31 1M5 restoration position (DNP by default). This is a draft endpoint register, not a native KiCad schematic export. Do not equate structural checks with electrical proof.

### Remaining blockers before new PCB placement
1. Reconcile every IC2a/IC1a passive endpoint against the full image and fix stale trace notes/register contradictions.
2. Reconcile the complete component inventory (68 source refs including optional R31) against the full drawing and correction graphic; ensure all physical passives/pot pins are represented exactly once.
3. Resolve physical models and pin maps: S2 mini-toggle, P1/P2 pots, board-side jack/XLR implementation, off-board S1 wiring and connector terminals.
4. Calculate DC operating points of XLR legs to establish C23/C24 electrolytic polarity and voltage rating; do not guess polarity.
5. Produce a new native KiCad schematic from the reconciled netlist, run ERC, then independent endpoint-by-endpoint review.
6. Only then create new footprints/placement on a blank PCB and manually route a single copper layer.

No Vero/stripboard geometry is to be used in the new PCB. The Rev.1 schematic and correction graphic are the electrical authorities; old Vero images are not the layout authority.


## Pass 2 result — 2026-12-10 00:04 CET
- Re-opened the exact original Rev.1 GIF from Gmail and visually inspected full-resolution crops of input/JFET, PRE/TUBE, VBIAS, filter and output stages.
- Recovered the user's B25k correction image directly from the attachment. It confirms the pot wiper is strapped to the right/end terminal and that the 12k series resistor follows the joined pot node.
- Ran structural validation on the active register: 172 rows, 68 refs, 48 nets, zero duplicate terminal keys, zero blank nodes, and only the intentional S1 lug9 NC singleton.
- Found a concrete electrical mismatch: the active register currently places R12 directly across IC3A_OUT and MID_IN, in parallel with P2. The correction image instead shows P2 across the 33n mid network, with a 12k series resistor after the pot's joined wiper/end node. The exact mapping of R12/R14 and the adjacent filter ladder is not yet resolved; no speculative edit was made.
- Full audit and exact conflicting assignments recorded in `SCHEMATIC_REGISTER_RECONCILIATION_PASS2.md`.
- This mismatch is a hard stop for native schematic generation/PCB placement until corrected. This is a genuine circuit-level discrepancy, not a layout issue.
