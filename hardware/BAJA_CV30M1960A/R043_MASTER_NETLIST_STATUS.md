# BAJA R0.4.3 — master netlist reconstruction status

## Source-of-truth assets now present
- Full Bajaman Rev.1 schematic: `Baja CV30M1960A tube driven cabinet simulator rev 1 060418.GIF` (3934×1076).
- Corrected Vero layout: `Baja CV30M1960A speaker simulator rev 1 vero layout (1).png`.
- Vero cut map: `Baja CV30M1960A speaker simulator rev 1 vero cuts.png`.
- User-provided correction graphic for the mid-peaking network/pot section.

## Source corrections locked in
- Q1 Toshiba 2SK117: physical pin 1 D, 2 G, 3 S for the selected 2-5F1D package.
- S1 Taiway FS 3P-1: common lugs 2/5/8; effect pairs 2-1, 5-4, 8-7; bypass pairs 2-3, 5-6, 8-9.
- S1a: lug 2 = IN_SW; lug 1 = IN_JACK; lug 3 = GND.
- S1b: lug 5 = OUT_JACK; lug 4 = EFFECT_OUT; lug 6 = IN_JACK. No link between lugs 3 and 6.
- S1c: lug 8 = LED_SW; lug 7 = GND; lug 9 = NC.
- S2 PRE = IC1 pin 3 node after second 1uF coupling cap. S2 TUBE = 4k7/4k7 attenuator junction. S2 common feeds 100n tube-filter input.
- IC1a is a non-inverting gain stage; 10k || 330p feedback. PRE is its non-inverting input node.
- IC2a is an active shaping stage, not a follower.
- IC3a and IC4b are unity buffers.
- IC4a is active filter with 15k feedback and 22n–6k8–22n lower branch.
- Balanced output: IC3b buffer to XLR pin 2 through 1k/220u; IC2b unity inverter about VBIAS to XLR pin 3 through 1k/220u; XLR pin 1 ground. No phantom power.
- The Rev.1 schematic shows 1M5 input shunt, but Bajaman's author correction says omit it in final circuit. Keep it out of final netlist/BOM.
- The original schematic shows an orange LED and 1k5 series resistor; preserve this source value unless the later user-approved LED colour change is separately documented.

## Vero cut map
The uploaded cut image has cuts at:
A16, B10, D14, E8, F8, G9, H8, H12, H17, I5, J4, K8, K14, L8, M8, N8, P11, P17, Q8, R8, S8, S13, T8, U13, W8, X9, Y9, Y15, Z4, Z8, Z13.
This list is a direct visual transcription of the supplied cut map; compare it to each Vero strip endpoint when generating final pin-to-node rows.

## Trace documents
- `R043_PHYSICAL_PIN_CLOSURE.md`
- `R043_PHYSICAL_PIN_MAP.csv`
- `R043_INPUT_JFET_BYPASS_TRACE.md`
- `R043_IC1A_S2_CORRECTED_TRACE.md`
- `R043_IC3_IC4_FILTER_OUTPUT_TRACE.md`
- `R043_BALANCED_OUTPUT_TRACE.md`

## Remaining work before a fabrication netlist
1. Transcribe the bias/VBIAS generator and LED/power switching pins from full schematic.
2. Assign new reference designators to every resistor/capacitor/pot/switch in a stable signal-flow order (Rev.1 has values but no reference labels).
3. Build pin-to-node table for every part, retaining the exact TL072 DIP8 pin map.
4. Cross-check every endpoint against Vero rows and cut map, especially the four DIP8 packages and the dense lower output section.
5. Generate KiCad schematic/netlist and run electrical ERC plus visual net-by-net audit.
6. Only after that freeze footprints and route the one-sided THT PCB.

## Do not use
The old generated `BAJA_R043.net` candidate and its CSVs as fabrication data. They were made before the full original schematic and Vero image were re-opened and contain incorrect guessed connections. This status file supersedes them.

## Pin-to-node register draft generated in checkpoint restore/baja-master-20261209-1745

File: `R043_MASTER_PIN_NODE_REGISTER_DRAFT.csv`

- 86 component/pin rows.
- 48 named nodes.
- Every TL072 DIP8 pin 1–8 is represented for IC1–IC4.
- Q1 pins 1/2/3 are represented.
- S1 all nine physical lugs are represented with corrected bypass logic.
- S2 logical PRE/COM/TUBE terminals are represented; physical pads remain pending exact switch part.
- Jack/XLR, LED, LEVEL pot, bias and output-driver blocks are represented.
- Endpoint-count sanity check found one intentional singleton: S1 lug 9 / NC. All other nodes have two or more endpoints.

This is the first unified register draft, not yet the release netlist. Before generating KiCad XML/SPICE, finish the independent Vero strip-to-node endpoint audit, correct any node aliases where Vero disagrees, then freeze designators. In particular, check the IC2a active shaping network and the 25kB mid-peaking control shown in the separate user correction graphic against the latest author-approved version; the Rev.1 Vero image itself shows the fixed 33n–5k6–33n network, not an installed pot.

## Independent R03 / netlist audit — checkpoint restore/baja-master-20261209-1725

See `R043_R03_AND_NETLIST_INDEPENDENT_AUDIT.md`.

Important finding: the existing R03 KiCad file is only a copper-strip/cut transfer (no footprints, pads, component refs, net declarations or routed component connections). Its companion PDF explicitly says it is not a newly routed PCB and is not netlist verified. It is geometry/cut reference only and must not be presented as a completed PCB or used to validate the component pin map.

The 86-row draft register remains a worksheet, not a release netlist. Exact S2 and pot physical terminal assignments, capacitor polarity, complete passive inventory, and Vero strip-to-node crosswalk remain open.

## Normalized pin register generated

File: `R043_NORMALIZED_PIN_NODE_REGISTER_DRAFT.csv`

- 167 terminal rows, one physical terminal per row.
- 48 named nodes.
- No duplicate (reference, physical terminal) keys detected.
- One singleton node is present: `NC` at S1 lug 9, intentionally unconnected in bypass.
- This is a structural CSV check only. It does not validate the electrical correctness of each assignment or prove the component inventory complete.


## Component numbering checkpoint — restore/baja-master-20261209-1805

Created `R043_MASTER_COMPONENT_INVENTORY_DRAFT.csv` and `R043_COMPONENT_NUMBERING_AND_INVENTORY_AUDIT.md`.

Numbered references in the current draft: 66 total. Family counts: Q=1, IC=4, S=2, R=30, C=24, P=1, LED=1, J=3. Duplicate reference check: PASS — none. Existing sequence retained: R01–R30, C01–C24, IC1–IC4, Q1, S1–S2, P1, LED1, J1–J3.

This closes numbering for the currently reconstructed draft, not the complete source inventory. The full drawing/correction-graphic reconciliation and Vero lead-by-lead audit remain open; no manufacturing release is implied. S2 physical pads, P1 terminal orientation and C23/C24 polarity remain on hold.


## Inventory update / B25k correction

The corrected mid-peaking network from the recovered correction graphic is now integrated in the draft: R12=12k (not 15k), P2=25kB with wiper strapped to MID_IN, C12/C13=33n, R13=5k6 to VBIAS. New source note: `R043_MID_NETWORK_CORRECTION_B25K.md`. Updated component inventory has 67 unique refs with family counts Q=1, IC=4, S=2, R=30, C=24, P=2, LED=1, J=3. Duplicate reference audit: PASS. This remains a draft pending complete schematic and Vero cross-check.


## Full source inventory reconciliation — 2026-12-09

See `R043_FULL_SOURCE_COMPONENT_RECONCILIATION.md`. Full Rev.1 schematic plus B25k correction graphic reconciled to 68 numbered references: Q=1, IC=4, S=2, R=31, C=24, P=2, LED=1, J=3. R31=1M5 is retained as a traceability-only DNP reference because it appears on Rev.1 but is excluded from the final circuit per the author-confirmed correction. Active fitted inventory is 30 resistors, 24 capacitors, 4 TL072, 1 JFET, 2 switches, 2 pots, 1 LED and 3 connectors. Duplicate reference audit: PASS. Electrical netlist/Vero validation remains open.


## Normalized register structural check after R31/P2 integration

The normalized terminal register now contains 172 terminal rows across 68 unique references. Structural checks: no duplicate (reference, terminal) keys; no blank node assignments. This only checks CSV structure, not electrical correctness. R12's two terminals are now separately represented as IC3A_OUT and MID_IN. R31 is marked DNP; P2 is the B25k rheostat with wiper strap.


## Electrical pin audit — stage 1 closed, restore/baja-master-20261209-1830

Created `R043_ACTIVE_PIN_NODE_REGISTER_DRAFT.csv` (170 active terminal rows; 67 fitted references; 48 named nets) and `R043_ELECTRICAL_PIN_AUDIT_STAGE1.md`. Structural audit: zero duplicate reference/terminal keys, zero blank nodes, and only one singleton `NC` (S1 lug 9). DNP R31 has been removed from the active electrical register; it remains in the source inventory only as not fitted. Topology review covered Q1 input follower, all TL072 sections, IC2a active shaping, PRE/TUBE selection, mid-peaking B25k correction, IC4 filters/buffer, balanced output, VBIAS and LED. This is a schematic-level closure only; Vero pad/strip mapping, physical switch/pot footprints, output electrolytic polarity, ERC/DRC and PCB routing remain open.


## User PCB fabrication decision — binding

The user explicitly rejects Vero/stripboard/perfboard as the final build. Final deliverable is a newly routed, ordinary single-sided copper-trace PCB suitable for home toner-transfer and etching, THT components, DIP8 sockets for all TL072 devices, no SMD. The Bajaman Vero drawing/cut map is only a reference for checking source topology; no Vero pad/strip layout is to be carried into PCB geometry. See `R043_FINAL_PCB_REQUIREMENTS_TONER_TRANSFER.md`.

## R31 restoration option and optional jumper

- R31=1M5 is retained as a THT DNP footprint between IN_SW and GND for possible later restoration of the original source circuit.
- Added SJ1 as a separate two-pad solder jumper, open by default, also between IN_SW and GND.
- Critical electrical distinction recorded in `R043_R31_OPTIONAL_FOOTPRINT_AND_SJ1.md`: closing SJ1 is a hard short from input to ground and mutes the signal; it is NOT equivalent to fitting R31=1M5. To restore the 1M5 shunt, fit R31 and leave SJ1 open. Neither is populated/bridged by default.
- SJ1 added to master inventory.

## Next validation gates

The 170-row active schematic endpoint register is retained as a logical source table only. Next work is to freeze exact THT footprints and their physical pad numbering, then generate a proper KiCad schematic/netlist and route the single-sided copper board. S2 exact physical model, P1/P2 physical terminal orientation, jack footprints, output electrolytic polarity and all board pad assignments remain release holds. No Vero mapping is required or intended for the final PCB. No final Gerbers/PDF copper artwork claimed yet.


## R31 restoration option — physical pads retained (checkpoint restore/baja-master-20261209-1845)

R31 is an optional two-pad THT restoration position, not deleted:
- pad 1 = IN_SW; pad 2 = GND.
- Default assembly: DNP / OPEN, preserving the corrected circuit.
- Fit a 1M5 axial resistor across the pads to restore the original Rev.1 input shunt.
- Never bridge with 0R wire: that hard-shorts IN_SW to GND and is not the original circuit.
- Footprint target: two THT pads, 7.62 mm axial lead pitch, nominal 1.8 mm finished drill (verify against selected fabrication process).
- Silkscreen: "R31 RESTORE 1M5 — OPEN=MOD".
- The PCB footprint and both net assignments are mandatory even when unpopulated. BOM marks the part optional/DNP.


## User-directed R31 restoration pads integrated — 2026-12-09 18:45

R31 is no longer treated as a deleted/no-pad DNP. It is present in the active and normalized pin registers as a mandatory two-pad THT optional restoration position: pad1=IN_SW, pad2=GND. Default population is open/DNP; fit 1M5 to restore the original Rev.1 input shunt. Do not fit a 0R short, which would ground the signal. Nominal axial pitch 7.62 mm; nominal finished drill 1.8 mm pending fabrication process check. See `R043_R31_OPTIONAL_RESTORATION_FOOTPRINT.md` and `R043_R31_INTEGRATION_CHECK.md`.

Register verification: active rows=172, normalized rows=172, duplicate reference/terminal keys=0; R31 has exactly two pad endpoints. This confirms logical register integration, not yet physical placement/routing in the KiCad PCB.


## Cross-register reconciliation — restore/baja-master-20261209-1945

Normalized Q1 active node labels to Q1_G/Q1_S; corrected S2 common to FILTER_SW (C09 then connects FILTER_SW to FILTER_IN); removed unapproved SJ1 hard-short option from inventory. R31 remains the sole optional 1M5 two-pad restoration position. See R043_CROSS_REGISTER_RECONCILIATION_1945.md. This remains a logical-file correction, not a placed/routed PCB release.


## Source recheck continuation — 2026-12-09

The original component-side Vero layout and cuts images were recovered from the user's Gmail attachments and visually reopened. The 31 cut coordinates are now independently re-recorded in `R043_VERO_CUT_COORDINATES_SOURCE_RECHECK.csv`; the copper-strip intervals derived from those cut holes are in `R043_VERO_STRIP_SEGMENTS_DERIVED.csv` (57 continuous intervals, 26 rows).

The cut hole itself is excluded from both adjacent copper intervals. This is a geometry/topology transcription only.

### Do not treat the later register-derived export as a validated netlist
`BAJA_CV30M1960A_R043_REGISTER_DERIVED_R1.net` was mechanically serialized from the active CSV register. It was not generated from a native KiCad schematic, and the 172/172 comparison against the pad-assignment CSV only establishes that two CSV tables have matching keys; it does not establish correct electrical nets or actual PCB pad mapping. The THT placement draft has unassigned pads (net 0) and no routed copper. No manufacturing release.

### Next active work
1. Digitize the component-side Vero image lead-by-lead into row/column coordinates.
2. Associate each visible lead with the corrected component inventory and pin-node register.
3. Build connected components from the verified cut positions plus any explicit wire links shown in the layout.
4. Compare the resulting Vero connectivity with the corrected Rev.1 schematic; record every disagreement.
5. Only then complete the native KiCad schematic and route the one-sided THT PCB.
