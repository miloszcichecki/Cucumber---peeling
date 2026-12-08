# CABINET SIMULATOR — MASTER RESTORE POINT

**Restore key:** CABINET-PCB-RP-2026-12-08-R1  
**Last consolidated:** 2026-12-08  
**Latest routing-stack correction:** `8b961b9634ad69ec306120c7756090114ab37839` (native one-copper-layer KiCad stack enforced in both generators, both Freerouting wrappers and the single-sided validator).
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Working branch:** `cab-fender-twin-bassman`  
**Restore-point first commit:** `d0d1da200ef40e9fe3474cfa284ebc56ae64c251`  
**Latest engineering fix committed after the first restore point:** `9a6acf244811a20f68b62b70dd40e27ba60fc38b` (CAB-FENDER single-layer router guard removed so Freerouting can be tested; strict F.Cu-only/no-via import rejection remains in place).  
**Restore-point purpose:** single entry point for resuming MAINBOARD + CAB-FENDER PCB engineering without rediscovering decisions across the repository.

> Start every continuation by reading this file first. Do not restart the design from scratch, do not overwrite frozen geometry, and do not claim fabrication readiness until the release gates below pass.

---

## 1. Project scope and immediate priorities

This workstream is the Cabinet Simulator hardware: one MAINBOARD/backplane and plug-in daughtercards, currently CAB-FENDER (Twin + Bassman speaker-response simulation). The immediate priorities are:

1. Finish MAINBOARD geometry, routing, electrical checks and mechanical stack-up.
2. Finish CAB-FENDER routing on a strictly single-sided board.
3. Verify the common 805 card-edge interface against the actual purchased connector.
4. Consolidate all manufacturing evidence and only then prepare fabrication outputs.

Do not confuse this workstream with the separate Fender Twin Reverb AB763 analog amplifier-simulator project. That amplifier project has its own SPICE/netlist archive and is not the PCB task being resumed here.

No board in the current state is approved for fabrication.

## 2. Binding system-wide mechanical rules

### 2.1 Daughtercard orientation

All daughtercards stand vertically and are inserted downward from above. Their PCB planes are:
- perpendicular to the enclosure floor;
- perpendicular to the front panel;
- parallel to the enclosure side walls.

Viewed from the front, only the narrow card edges are visible. Cards are removed upward with the front panel installed. They are not hot-swappable.

MAINBOARD lies flat on the enclosure floor. Its edge sockets accept the lower edges of the vertical daughtercards.

### 2.2 Common connector datum and retaining bar

All card sockets must lie on one common straight line and share the same:
- connector orientation and mating datum;
- insertion depth and card-edge contact datum;
- card-plane alignment.

All cards must be parallel to one another and to the enclosure side walls.

A continuous removable top retaining bar/flat spans the card bank and acts as a withdrawal stop, not as a clamp. Use broad, smooth or compliant contact lands and enough clearance that the retainer cannot bend or crush the PCB laminates.

The seated card envelope — components, hardware, leads and solder joints included — must remain behind the front panel inner plane F0 with positive clearance. Apply the same standard to CAB-FENDER, microphone cards, mic selector, output/interface and power cards if they are plug-ins, plus future cards.

### 2.3 Card spacing — corrected calculation

The user's required **free clearance between the facing laminate surfaces** of adjacent daughtercards is 25.0 mm. Card thickness is 1.6 mm.

Therefore the socket/card centreline pitch is:

`25.0 + 0.8 + 0.8 = 26.6 mm`

For four cards, the first-to-fourth centreline span is:

`3 × 26.6 = 79.8 mm`

Do not add the 53 mm connector length to this pitch. Connector body width is relevant only to local footprint, pad and routing keepouts. Do not repeat the earlier incorrect calculation that added connector width to the card-bank pitch.

### 2.4 Single-sided manufacturing constraint

For both boards:
- F.Cu copper only;
- no B.Cu tracks or zones;
- no plated vias;
- any unavoidable crossover must be an insulated THT wire jumper, with reference, endpoints, length and assembly note recorded.

Do not silently relax this rule to make an autorouter succeed.

## 3. MAINBOARD — frozen candidate geometry

**Candidate outline:** 140.0 × 170.0 mm. This is within the user's preferred 140 × 170 mm envelope; it is not proven to be the absolute minimum.

Four 805 socket centres, all at Y=137.0 mm and rotated 90°:
| Slot | X (mm) | Y (mm) | Rotation |
|---|---:|---:|---:|
| J_SLOT1 | 24.0 | 137.0 | 90° |
| J_SLOT2 | 50.6 | 137.0 | 90° |
| J_SLOT3 | 77.2 | 137.0 | 90° |
| J_SLOT4 | 103.8 | 137.0 | 90° |

Adjacent socket-axis pitch = 26.6 mm. First-to-fourth span = 79.8 mm. The 805 53 mm long axis follows the lower card edge along MAINBOARD Y.

Do not enlarge or split MAINBOARD without first reporting the exact constraint, proposed dimensions and alternatives for the user to decide. Optimize the whole component and routing envelope; connectors do not have to be centred on the board.

**Current generator:** `cabinet-simulators/pcb/generate_mainboard_placement.py`  
**Controlling geometry record:** `cabinet-simulators/pcb/MAINBOARD_CARD_BANK_GEOMETRY_R0.2.md`

The latest successful CI run generated a MAINBOARD placement with 21 footprints, 23 nets, 67 F.Cu segments and zero vias. It passed the single-sided validator and KiCad DRC reported **0 geometric DRC violations**, but still reported **36 unconnected pads/items**. The report shows the remaining work is principally the four shared supply/ground distribution paths, the input/bias link, and the 16 slot-specific input/output connections between the four card sockets and J_SEL. The current report and route notes are committed in the PCB folder.

The 140 × 170 mm candidate geometry is therefore confirmed as a generated KiCad placement and partial route, not a fully connected or fabrication-ready board.

### MAINBOARD netlist baseline

File: `cabinet-simulators/pcb/MAINBOARD_PAD_NETLIST_R0.1.csv`

Each of four slots has 16 socket contacts:
- pins 1–8: +12V, -12V, PWR_0V, slot-specific TWIN input, slot-specific TWIN output, slot-specific BASSMAN input, slot-specific BASSMAN output, AGND;
- pins 9–16: NC / electrically unused opposite spring row.

Other defined items include U6 input buffer, J_PWR three-way power input, J_INPUT, J_OUTPUT, J_SEL 2P8T selector harness, TP1–TP6 and local bypass capacitors. Connector pin numbering remains provisional until checked against the actual 805 part.

MAINBOARD has not yet passed full route completion, KiCad DRC, selector harness verification, or chassis mechanical fit.

## 4. CAB-FENDER — frozen card architecture

**Board outline:** 58 × 175 mm. Do not revert to 58 × 120, 120 × 58, or 160 × 78 proposals.

Two independent signal columns:
- Twin: X=2.5…25.0 mm, Y=7…140 mm;
- Bassman: X=33.0…55.5 mm, Y=7…140 mm;
- central seam nominally 8 mm;
- U3 is one shared physical DIP14 at the boundary, with its Twin and Bassman pins assigned to their respective channels;
- shared supply region contains C37/C38/R68.

Electrical baseline:
- five TLE2074AIN PDIP-14 packages;
- 112 unique references in the physical manifest (68 R, 38 C, 5 IC, 1 connector);
- Twin and Bassman signal paths must remain independent;
- only +12V, -12V, PWR_0V and AGND are shared where the controlled netlist specifies;
- separate input/output signals for Twin and Bassman;
- do not change the five DIP14 package mapping or merge signal paths.

Controlling manifest:
`cabinet-simulators/pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`

The physical manifest audit and module-partition audit passed in CI:
- 112 unique references assigned exactly once;
- five TLE2074AIN DIP14 packages map pins 1–14 exactly once;
- Twin/Bassman paths remain independent;
- only supply rails and ground/reference are shared;
- U3 remains one physical DIP14;
- separate IN_TWIN/TW_JACK and IN_BASS/BASS_JACK contacts are retained.

These are manifest/partition checks, not proof of completed PCB routing or fabrication readiness.

## 5. J1 and HONGQIWEI 805 mating interface — critical frozen decision

### 5.1 CAB-FENDER J1 is exactly one row of eight fingers

J1 has exactly eight physical edge fingers on the daughtercard F.Cu face. The eight nets, in order, are:

| J1 pad | Net |
|---:|---|
| 1 | +12V |
| 2 | -12V |
| 3 | PWR_0V |
| 4 | IN_TWIN |
| 5 | TW_JACK |
| 6 | IN_BASS |
| 7 | BASS_JACK |
| 8 | AGND |

No second copper row is to be added to the daughtercard. Do not invent J1.9–16 or eight extra signals.

The MAINBOARD socket has 16 spring contacts in two rows of eight. One spring row contacts the eight F.Cu fingers; the opposing spring row presses against the bare reverse-side laminate and remains electrically unused. This is intentional and correct. Eight card fingers mating to a 2×8 socket is not a missing-contact error.

### 5.2 Provisional dimensions

- CAB-FENDER width: 58 mm.
- J1 centre X: 29.00 mm.
- Eight finger centres: 15.14, 19.10, 23.06, 27.02, 30.98, 34.94, 38.90, 42.86 mm.
- Finger pitch: 3.96 mm.
- First-to-last centre span: 27.72 mm.
- Finger pad size: provisionally 2.80 × 5.50 mm.
- Fingers reach the card edge at Y=175.00 mm.
- MAINBOARD 805 placeholder: 2×8 contacts, 3.96 mm pitch within each row, 5.04 mm row spacing (nominal mechanical value around 5.08 mm).
- CAB-FENDER F.Cu face is intended to face the active socket spring row; exact installed row and pin numbering must be confirmed on the physical part.

### 5.3 Selected connector procurement

Use the Chinese **HONGQIWEI 805 16P** socket. Do not design around EDAC as a purchasable substitute; user cannot source EDAC physically in Poland. EDAC 306-008-521-102 is retained only as a dimensional reference, not a procurement candidate.

Seller listing recorded in the project:
`https://www.harfington.com/en-gb/products/p-1311300`

Seller-listed values (provisional, not a controlled manufacturer drawing): 16P, nominal 3.96 mm pitch, body approximately 53 × 8.7 × 16.3 mm, mounting-hole centres approximately 46 mm.

Before fabrication, measure the delivered 805 sample:
1. Contact-tail centre coordinates and row/face arrangement.
2. Contact numbering from mating side and board side.
3. Tail cross-section and required plated-hole diameter.
4. Mounting-hole diameter and exact coordinates relative to contact datum.
5. Card slot width and accepted 1.6 mm card thickness.
6. Spring position, engagement length and insertion depth.
7. Body envelope and screw clearance.
8. Required finger width/length, copper thickness, plating, mask opening, bevel/chamfer and edge tolerances.

Then make a 1:1 mechanical coupon and verify insertion/retention. The generic placeholder dimensions alone do not release the connector for production.

### 5.4 DRC treatment

Eight copper-to-edge findings at J1 are expected because the exposed fingers intentionally terminate at the card edge. Handle only J1 with a narrowly scoped edge-finger exception/rule. Do not globally relax board-edge clearance. All other edge-clearance findings remain errors.

## 6. CAB-FENDER current routing state

Last placement report recorded:
- 112/112 references placed;
- 75 F.Cu tracks;
- 0 vias;
- 38 direct same-net local links;
- 11 local escapes/detours;
- longer signal runs, power distribution and AGND trunks still open.

The local routing script covers short pad-to-pad links only. It is not complete routing.

The latest successful CI run executed:
- physical manifest audit — PASS;
- Twin/Bassman partition audit — PASS;
- MAINBOARD netlist audit — PASS;
- CAB-FENDER placement generation — completed;
- 75 local F.Cu links — completed;
- Freerouting wrapper — on run 290 it reported **NO ROUTE IMPORTED** because of its own premature one-copper-layer guard; no real routing pass had been attempted. That guard has now been removed in commit `9a6acf244811a20f68b62b70dd40e27ba60fc38b`. The new run 291 (`47951735796`) is currently executing to test actual single-layer DSN export/routing. Its result is not yet known. Strict post-import checks still reject any via or non-F.Cu track and preserve the original board on failure.
- Single-sided validation — PASS for CAB-FENDER and MAINBOARD (no vias, no non-F.Cu tracks/zones);
- MAINBOARD partial known-net routing — PASS: 67 F.Cu segments including one documented THT jumper.

Latest KiCad DRC results from run 289:
- CAB-FENDER: **8 geometric violations**, all eight are J1 edge fingers at the board edge with actual 0.000 mm clearance against a nominal 0.500 mm rule; these are the intentionally exposed edge fingers. It also reports **174 unconnected pads**. No other violation type appears in this report excerpt. These eight findings still need a narrowly scoped J1 exception; they are not to be hidden by a global clearance relaxation.
- MAINBOARD: **0 geometric DRC violations**, **36 unconnected pads/items**. This confirms placement/track geometry is clean under current KiCad rules, but electrical routing is incomplete.

Do not report CAB-FENDER as routed. Next engineering task is to replace the wrapper's premature one-layer abort with a routing strategy that genuinely preserves F.Cu-only/no-via construction, or route manually/deterministically. Any imported result must be checked for track layer, vias, shorts, clearances and remaining unconnected nets.

## 7. Mechanical front-panel envelope and retention

The card-front envelope must remain behind front-panel inner plane F0 with positive clearance when seated. Include component bodies, connector body, hardware, component leads and solder joints in the envelope — not just the bare PCB outline.

All card sockets share one datum; card lower edges must seat to a common depth. The continuous top retainer prevents upward withdrawal but does not clamp the cards. Retainer contact must be broad/smooth/compliant and not bend the laminate.

Open mechanical work:
- dimensioned F0-to-socket stack-up;
- card front datum C0;
- exact insertion depth;
- chassis mounting-hole coordinates;
- retainer position, clearance and contact-land geometry;
- actual connector body/fastener clearance;
- verification that all seated component envelopes clear F0.

The mechanical standards are binding, but the complete dimensioned chassis fit has not been demonstrated.

## 8. CI failure record and immediate repair

**Workflow:** CAB-FENDER KiCad placement build  
**Successful run:** `47951389922` (run 290), job `147090090907`  
**Head commit tested:** `3efd0540445e46c2eb2605cbf5a9b806db800cad`  
**Result:** overall CI success. The generation/validation/routing/DRC stage passed and generated sources were committed. Artifact `cab-fender-kicad-placement`, ID `16119066603`, created 2026-12-08 00:11:36Z, expires 2027-03-08.  
**Generated-files commit:** `c186e7406f32a711969e03ce17b76bbc7de91cf3`.

Exact first failure:
`RuntimeError: J_SLOT1 row spacing: -5.040 != 5.040 mm`

The script assumed a positive X sign for the row separation. KiCad's actual footprint orientation produced the same correct 5.04 mm magnitude with negative sign. This was a validator sign bug, not evidence that the connector row spacing was wrong.

Exact second failure after correcting the sign:
`RuntimeError: J_SLOT1.4 net does not match CAB J1.4`

This was also a validator bug: it incorrectly expected identical net labels across two separate PCBs. The daughtercard net names intentionally differ from the slot-specific MAINBOARD names. The explicit functional mapping is recorded above.

Validator repair history:
- `6bb4123ca46ceecf95db5e19bf6e850698ff8d85`: compare row-spacing magnitude using `abs(x1-x2)`.
- `3efd0540445e46c2eb2605cbf5a9b806db800cad`: validate explicit card-to-slot functional net mapping instead of literal cross-board net-name equality.

Both changes preserve the exact one-row-of-eight card fingers and unused opposite spring row.

The first validator repair then exposed a second false failure: `J_SLOT1.4` was compared by literal net-name equality with CAB `J1.4`. These names are intentionally different across the daughtercard/backplane boundary: CAB uses card-level names (`IN_TWIN`, `TW_JACK`, `IN_BASS`, `BASS_JACK`), while MAINBOARD uses slot-specific names (`S1_TWIN_IN`, `S1_TWIN_OUT`, `S1_BASSMAN_IN`, `S1_BASSMAN_OUT`, etc.). This is a functional mapping, not a short or missing contact.  

**Second repair committed:** `3efd0540445e46c2eb2605cbf5a9b806db800cad`. The validator now checks an explicit per-slot function map: pins 1/2/3/8 remain +12V/-12V/PWR_0V/AGND; pin 4 maps IN_TWIN to Sx_TWIN_IN; pin 5 maps TW_JACK to Sx_TWIN_OUT; pin 6 maps IN_BASS to Sx_BASSMAN_IN; pin 7 maps BASS_JACK to Sx_BASSMAN_OUT. It still checks 8 active positions, 3.96 mm pitch, 5.04 mm row spacing, and NC opposing row.  

**Confirmed:** CI run `47951389922` passed the card-edge validator for all four slots. Log output explicitly reports J_SLOT1–J_SLOT4 each passed the eight active-position function map and opposite NC row check.

**Current follow-up run:** `47951735796` (run 291), head commit `9a6acf244811a20f68b62b70dd40e27ba60fc38b`, tests the CAB-FENDER router after removing its premature single-layer abort. At the time this restore point was last updated, the KiCad build/routing step was still in progress; inspect this run before relying on its outcome.

## 9. Source file index — authoritative project files

All source paths below are relative to the repository root.

### Restore point and mechanical standards
- This file: `cabinet-simulators/RESTORE_POINT/RESTORE_POINT.md`
- MAINBOARD card-bank geometry: `cabinet-simulators/pcb/MAINBOARD_CARD_BANK_GEOMETRY_R0.2.md`
- Common daughtercard edge datum and retainer: `cabinet-simulators/pcb/COMMON_DAUGHTERCARD_EDGE_DATUM_AND_RETENTION_STANDARD_R0.1.md`
- Front-panel clearance/envelope: `cabinet-simulators/pcb/DAUGHTERCARD_FRONT_PANEL_CLEARANCE_AND_ENVELOPE_R0.1.md`
- HONGQIWEI 805 procurement decision: `cabinet-simulators/pcb/EDAC_805_SUBSTITUTION_COMPATIBILITY_DECISION_R0.1.md`

### CAB-FENDER electrical and physical definition
- Physical component/net manifest: `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`
- Logical component/net manifest: `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv`
- Functional zone map: `cabinet-simulators/pcb/CAB_FENDER_FUNCTIONAL_ZONE_MAP_R0.1.csv`
- Twin/Bassman partition audit source: `cabinet-simulators/pcb/validate_cab_fender_module_partition.py`
- Physical netlist audit source: `cabinet-simulators/pcb/validate_cab_fender_physical_netlist.py`
- J1 single-row mating decision: `cabinet-simulators/pcb/CAB_FENDER_J1_EDGE_CONTACT_DECISION_R0.2.md`
- TLE2074AIN pin map: `cabinet-simulators/pcb/CAB_FENDER_TLE2074AIN_PHYSICAL_PINMAP_R0.1.md`

### MAINBOARD electrical definition
- MAINBOARD pad/net manifest: `cabinet-simulators/pcb/MAINBOARD_PAD_NETLIST_R0.1.csv`
- MAINBOARD netlist audit: `cabinet-simulators/pcb/validate_mainboard_pad_netlist.py`
- MAINBOARD generator: `cabinet-simulators/pcb/generate_mainboard_placement.py`
- MAINBOARD known-net routing: `cabinet-simulators/pcb/route_mainboard_known_nets.py`

### PCB generation, routing and verification
- CAB-FENDER generator: `cabinet-simulators/pcb/generate_cab_fender_partitioned_candidate.py`
- CAB-FENDER local routing: `cabinet-simulators/pcb/route_cab_fender_local_links.py`
- CAB-FENDER Freerouting wrapper: `cabinet-simulators/pcb/route_cab_fender_freerouting.py`
- Card-edge mating validator: `cabinet-simulators/pcb/validate_card_edge_mating.py`
- Single-sided board validator: `cabinet-simulators/pcb/validate_single_sided_boards.py`
- KiCad workflow: `.github/workflows/cab-fender-kicad.yml`
- CAB-FENDER routing readiness audit (older context; apply later J1 R0.2 decision where it differs): `cabinet-simulators/pcb/CAB_FENDER_ROUTING_READINESS_AUDIT_R0.1_2026-12-07.md`
- CAB-FENDER placement report (older text has a stale J1 description; later J1 R0.2 decision supersedes it): `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt`

Generated native KiCad files are in `cabinet-simulators/pcb/` and are build outputs, not authoritative design intent. Always regenerate from the current source scripts/manifests and verify the reports against the exact branch head.

## 10. Exact resume checklist — do these in order

1. Read this restore point fully; use the branch `cab-fender-twin-bassman`.
2. The latest full generation/validation run is `47951389922` and has passed. Its output reports are committed on the branch; use them as the new baseline.
3. Fix the CAB-FENDER autorouting method so the output is genuinely F.Cu-only and via-free. Current wrapper refusal is an unresolved blocker, not a pass.
4. Finish CAB-FENDER power distribution, AGND trunks and signal routes. Reduce the 174 unconnected pads to zero or document each required insulated THT jumper.
5. Finish MAINBOARD shared supply/ground distribution and selector/harness routes. Reduce the 36 unconnected pads/items to zero or document each required insulated THT jumper.
6. Run KiCad 9 DRC on both boards. Separate geometric errors, shorts, edge-finger exceptions and unconnected nets. No masking with broad rule relaxations.
7. Verify no B.Cu copper and no vias on either board. Document every THT jumper if needed.
8. Complete selector/harness routing and verify selector switch pin mapping against the actual chosen switch/harness.
9. Verify HONGQIWEI 805 pin numbering and mechanics from the delivered physical sample. Make a 1:1 coupon.
10. Complete chassis stack-up: F0, C0, insertion depth, mounting holes and top retaining bar.
11. Only after all gates pass, create fabrication outputs (Gerbers, drills, BOM, placement/assembly data) and a release report.

## 11. Fabrication release gate — all required

A board is not “finished” or fabrication-ready until all of these are true:
- correct current KiCad source and generated board committed;
- all intended nets connected, or explicitly documented THT jumpers installed;
- zero shorts;
- zero unexplained clearance/edge violations;
- J1 edge-finger exceptions are narrowly scoped and correct;
- no B.Cu copper and no vias;
- connector footprint verified against the actual HONGQIWEI 805 part;
- card insertion and contact geometry validated by a physical coupon;
- all four daughtercards align on the common datum and 26.6 mm pitch;
- front-panel F0 clearance is positive for the complete seated card envelope;
- retainer bar geometry is dimensioned and cannot clamp/bend the cards;
- KiCad DRC reports and manufacturing outputs correspond to the same committed revision.

**Current status: IN PROGRESS — NOT FOR FABRICATION.**


## 12. Active work checkpoint — 2026-12-08, CAB-FENDER + MAINBOARD routing

### Connector mapping — clarified in plain terms
The intended physical arrangement is **not crossed between spring rows**:
- CAB-FENDER J1 has exactly one row of eight exposed F.Cu fingers (J1.1–J1.8).
- In each MAINBOARD 2×8 HONGQIWEI 805 socket, physical spring row 1–8 is the active row and mates to those eight fingers in order: J1.1 ↔ socket spring 1, J1.2 ↔ spring 2, …, J1.8 ↔ spring 8.
- The opposite physical spring row 9–16 bears against the bare reverse-side laminate and is intentionally unused.
- All four sockets J_SLOT1–J_SLOT4 use the same orientation and mapping. No intended row-to-row crossover and no pin permutation.
- The KiCad validator passed this functional map for all four sockets. This proves internal CAD pad numbering and net/function mapping. It does not by itself prove a purchased connector manufacturer's physical numbering convention if the part's datasheet drawing uses a different view/origin; the active physical spring row is still the row explicitly assigned pads 1–8 in the footprint. A 1:1 test coupon or sample check is a final mechanical/assembly check, not a reason to expect electrical pins to randomly change rows.

### Current routing experiment
- CAB-FENDER Freerouting previously found a route for 175 connections, but imported copper used B.Cu as well as F.Cu. This is rejected because the PCB is required to be single-sided.
- CAB-FENDER router now requests only the first Specctra copper layer (F.Cu) as routable, disables vias, and retains post-import hard checks rejecting any via or non-F.Cu track. Do not relax those checks.
- Added route_mainboard_freerouting.py to attempt the same F.Cu-only/no-via autorouting on MAINBOARD after its deterministic local-net routing.
- Updated .github/workflows/cab-fender-kicad.yml to run the new MAINBOARD pass and upload its DSN/SES/log diagnostics.
- The combined run 47952650088 (run 292; head d34bf5ff1727c8a815063ac8f9855ccbfd1dc92c) was still in progress at last inspection. Its build job is 147094478970. Inspect this run before treating either autorouter result as successful.
- A later run 47952681802 (head 2816c56415d3383ac3a4f687caf9d93f41af5ba8) was pending at last inspection; it may supersede run 292. Always compare tested head SHA with current branch head before trusting outputs.

### Work remaining — priority
1. Inspect latest run(s), logs, generated reports, DRC and artifacts; identify whether the F.Cu-only autorouter arguments are accepted and whether SES import preserves one-sided construction.
2. Finish all MAINBOARD unconnected connections (baseline 36) using F.Cu-only routing and deterministic tracks; record any unavoidable insulated THT jumper with endpoints and net.
3. Finish all CAB-FENDER unconnected connections (baseline 174) the same way. Keep J1 edge fingers unchanged and apply only a narrowly scoped edge-finger DRC exception.
4. Re-run both-board KiCad DRC; confirm zero shorts, zero vias, zero non-F.Cu copper and zero unexplained unconnected pads.
5. Update this restore point after each meaningful routing/DRC milestone and at least once per ~15 minutes while actively working. Each checkpoint must include branch/head SHA, workflow run ID, counts, changed file paths, exact remaining blockers and next action.

### Save/continuity rule
This file is the canonical engineering journal and restore point. Keep all current decisions, test results, logs/artifact references, and next actions summarized here, with source reports linked by repository path. Do not create a new restore folder or scatter new checkpoint documents elsewhere.


## 12. 2026-12-08 routing failure analysis and corrective change

The completed CAB-FENDER routing workflow run 291 (`47951735796`, head `9a6acf244811a20f68b62b70dd40e27ba60fc38b`) must **not** be interpreted as a routing pass. Its generated report records:

`NO ROUTE IMPORTED; original F.Cu board retained. Reason: Single-sided contract violation: 0 vias, 573 non-F.Cu tracks`

This proves the earlier strategy of exporting a two-copper-layer KiCad board and passing `--router.layers.routable=true,false` did not enforce the required single-sided output. The wrapper correctly rejected the imported SES and retained the pre-route board. The workflow's overall success only means generation and validation scripts completed; it does not mean Freerouting completed the routing.

Root cause found in both generators:
- MAINBOARD explicitly called `setup.SetCopperLayerCount(2)`.
- CAB-FENDER relied on KiCad's default two-layer board stack.
- Both boards therefore exported a two-layer DSN; the SES importer could materialize tracks on the second copper layer despite the routing-layer argument.

Corrective commits on `cab-fender-twin-bassman`:
- `c6f75184dea885c1a0d36495171849566d128edf`: MAINBOARD generator now creates a native one-copper-layer board.
- `bfdcfcd4e27e162fdee9fe32bee2de5a36634347`: CAB-FENDER generator now creates a native one-copper-layer board.
- `12cee902b57ba835b9d13bf2efb3217ac18a1e78`: single-sided validator now requires exactly one copper layer and rejects enabled B.Cu.
- `d9b8707be098c0683709edaa92a3c0a9b799f908`: CAB-FENDER router explicitly enforces one copper layer before DSN export.
- `8b961b9634ad69ec306120c7756090114ab37839`: MAINBOARD router explicitly enforces one copper layer before DSN export.

The board geometry, footprint positions, card spacing, connector mapping and no-via requirement are unchanged. This is a routing-stack correction only.

Validation status after the correction:
- **Not yet verified by a completed CI run.** Runs triggered by intermediate commits were cancelled while the older run 292 remained active. Do not mark the correction as passed until a workflow tests the exact branch head `8b961b9634ad69ec306120c7756090114ab37839`.
- Run 292 (`47952650088`, head `d34bf5ff1727c8a815063ac8f9855ccbfd1dc92c`) was still in progress at the time of this update. It predates the native one-layer correction and cannot validate it.
- Re-run the workflow against the current branch head after the active run releases the concurrency group. Confirm the exported DSN has only F.Cu, SES import yields zero vias and zero non-F.Cu tracks, then inspect DRC and remaining unconnected counts.
- Do not infer completion from GitHub Actions conclusion alone. Explicitly inspect both routing reports for `NO ROUTE IMPORTED`, both DRC reports, the native PCB layer count, and the final board files.

**Current status remains IN PROGRESS — NOT FOR FABRICATION.**


---

## 13. 2026-12-08 END-OF-SESSION MASTER SNAPSHOT — SINGLE RESUME ENTRY

**This is the one file to open first next session.** Do not search old checkpoint files, do not restart audits from zero, and do not infer current board status from old reports. Repository files listed below are the saved project data; this section is the navigation index and current-session handoff.

### 13.1 Exact repository restore coordinates

- Repository: `miloszcichecki/Cucumber---peeling`
- Branch: `cab-fender-twin-bassman`
- Branch HEAD at snapshot creation: `0406e4330a9505744c977875bce424e580d6d7fb`
- Commit message: `fix: clean zero-length SES tracks and finish MAINBOARD jumper schedule`
- Main restore file: `cabinet-simulators/RESTORE_POINT/RESTORE_POINT.md` (this file)
- Branch URL: https://github.com/miloszcichecki/Cucumber---peeling/tree/cab-fender-twin-bassman
- Restore URL: https://github.com/miloszcichecki/Cucumber---peeling/blob/cab-fender-twin-bassman/cabinet-simulators/RESTORE_POINT/RESTORE_POINT.md

The whole engineering history, source files, netlists, CAD generators, validators, SPICE decks, reports, and prior checkpoints remain committed in this branch. Nothing needs to be reconstructed from chat.

### 13.2 Exact CI state at pause — do not misread it

- Workflow run **311**, ID `47960611650`, head SHA `0406e4330a9505744c977875bce424e580d6d7fb`: **IN PROGRESS** at pause. The active step is “Generate, route and DRC both boards in official KiCad container”. The subsequent artifact upload and generated-source commit steps have not yet completed.
- Workflow run **310**, ID `47959266476`, head SHA `823ea508e2a45b5568b2ca4b40b055f5e9d76341`: completed successfully; artifact ID `16123236508`, name `cab-fender-kicad-placement`, archive `run310-kicad.zip`, SHA-256 `c3de932a91c2be8a2f073d68bcdb071f886c9c700fafb6480cf8e212f58febfb`. This is a previous-head artifact and **does not validate the current 0406e433 head**.
- Run 311 must be checked first next session. If it has completed, inspect its artifact, reports, actual .kicad_pcb boards and generated commit before doing any new routing. If still running, do not start a duplicate run; inspect the current job state.
- Workflow file: `.github/workflows/cab-fender-kicad.yml`. It runs on pushes under `cabinet-simulators/pcb/**` or workflow dispatch, uses official KiCad 9.0.9 and pinned Freerouting 2.6.0, has a 45-minute job timeout and `cancel-in-progress: false`. A successful workflow is not, by itself, proof that routing is complete: inspect both router reports and DRC outputs.

### 13.3 Changes committed immediately before this pause

The branch includes:
- Native one-copper-layer board setup in both MAINBOARD and CAB-FENDER generation paths.
- Explicit one-layer enforcement in both Freerouting wrappers.
- Single-sided validator requiring exactly one copper layer and rejecting enabled B.Cu.
- SES import cleanup removing sub-0.01 mm zero-length track artifacts from MAINBOARD.
- `MAINBOARD_WIRE_JUMPER_SCHEDULE_R0.1.csv` with five proposed insulated THT links (WJ1–WJ5).

Important qualification: WJ1–WJ5 are a **proposed routing/assembly schedule**, not yet a released or independently verified final jumper set. Reconcile them against the exact generated MAINBOARD netlist, pads and board file after run 311. Do not treat the CSV alone as proof that all MAINBOARD nets are connected.

### 13.4 Active PCB engineering state and frozen decisions

**Two matched deliverables remain the controlling scope:** (1) CAB-FENDER Twin 2×12 + Bassman 4×10 daughtercard and (2) cabinet MAINBOARD/backplane. They must be delivered together with editable KiCad sources, complete routing, BOM/footprints/netlist and manufacturing evidence. PSU PCB/converter selection is deferred; preserve provisional ±12 V interface. See `cabinet-simulators/ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`.

**MAINBOARD — preserve accepted geometry and mapping:**
- Preferred envelope 140 × 170 mm maximum.
- Four 2×8 HONGQIWEI 805 connector centers: J_SLOT1 (24.0,137.0), J_SLOT2 (50.6,137.0), J_SLOT3 (77.2,137.0), J_SLOT4 (103.8,137.0) mm.
- Centerline pitch 26.6 mm; first-to-fourth span 79.8 mm; card thickness 1.6 mm; clear laminate-face gap 25.0 mm.
- Each card J1.1–J1.8 active finger maps sequentially to active spring 1–8. Opposing spring row 9–16 bears on bare reverse laminate and is intentionally unused. No crossover or pin permutation. All four sockets have the same orientation.
- Do not casually alter connector mapping or geometry. Physical verification against the actual delivered HONGQIWEI 805 part and a 1:1 coupon is still required before fabrication.
- Mainboard source of truth: `MAINBOARD_PAD_NETLIST_R0.1.csv`, `MAINBOARD_4SLOT_CONNECTOR_FUNCTION_MAP_R0.1.csv`, `MAINBOARD_4SLOT_SELECTOR_NETMAP_R0.1.md`, `MAINBOARD_CARD_BANK_GEOMETRY_R0.2.md`, `MAINBOARD_SLOT_ESCAPE_PLAN_R0.1.md`, `generate_mainboard_placement.py`, `route_mainboard_known_nets.py`, `route_mainboard_slot_distribution.py`, `route_mainboard_freerouting.py`, `validate_mainboard_pad_netlist.py`, `validate_card_edge_mating.py`.
- Old track/unconnected-pad counts in dated reports are historical baselines only. Use fresh run 311 outputs for current counts.
- Remaining work: close shared power/ground distribution and selector/harness signal paths, or document every unavoidable insulated THT wire link. Verify no unapproved signal cross-connections and no shorts.

**CAB-FENDER — preserve the two-column signal partition:**
- Target outline 58 × 175 mm; Twin column left, Bassman column right; keep the two signal domains isolated.
- Only shared rails/grounds explicitly specified by the controlled netlist may be common.
- Keep J1 edge fingers unchanged; no vias, no B.Cu tracks, F.Cu only.
- Main sources: `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`, `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv`, `CAB_FENDER_FUNCTIONAL_ZONE_MAP_R0.1.csv`, `generate_cab_fender_partitioned_candidate.py`, `route_cab_fender_local_links.py`, `route_cab_fender_freerouting.py`, `validate_cab_fender_module_partition.py`, `validate_cab_fender_physical_netlist.py`, `validate_single_sided_boards.py`, `validate_card_edge_mating.py`.
- A previous two-layer SES import produced 573 non-F.Cu tracks and was correctly rejected; never count that as a route pass. Native one-layer fix is precisely what run 311 is intended to validate.

**Single-sided manufacturing rule:** no B.Cu copper, no vias. Crossovers must be explicit insulated THT jumpers, with net/pad endpoints and physical wire schedule. No board is currently declared fabrication-ready.

### 13.5 Repository map — all project data is already here

- `README.md`: original Fender Twin Reverb AB763 full-reference reconstruction scope and engineering workflow.
- `cabinet-simulators/RESTORE_POINT/RESTORE_POINT.md`: this canonical master restore/handoff; start here.
- `cabinet-simulators/ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`: controlling matched PCB pair scope and release order.
- `cabinet-simulators/pcb/`: MAINBOARD + CAB-FENDER source netlists, placement, board files, scripts, validators, mechanical connector evidence, DRC and routing reports, single-sided policy, BOM/ground plans and dated engineering checkpoints.
- `cabinet-simulators/microphone/`: microphone-card design data, including the SM57 workstream and related interface/electrical design material.
- `cabinet-simulators/device-validation/`: component/device model and physical validation records.
- `cabinet-simulators/*.cir`, `*.lib`, validation scripts and analytical reports: CAB-FENDER Twin/Bassman response networks, low-frequency/high-frequency response, TLE2074 model/pinout/load tests, op-amp audits and tolerance/sensitivity sweeps.
- Root `circuits/`, `models/`, `sources/`, `tests/`, `reports/`, `docs/`, `scripts/`: original circuit models, evidence, test code, source references, engineering reports and tooling for the wider Fender Twin / Cabinet Simulator repository.
- `cabinet-simulators/RESTORE_POINT_2026-12-07_MAINBOARD_CAB_SM57_R0.2.md` and `cabinet-simulators/pcb/RESTORE_CHECKPOINT_*.md`: historical snapshots only. Use them for provenance, not to override this master file or newer source files.

### 13.6 Known stale/conflicting records — do not follow as current state

- `cabinet-simulators/ACTIVE_PROJECT_STATE.md` still points to restore R3.64 and contains earlier MAINBOARD/CAB-FENDER status (including 58×120 mm and older counts). It is stale relative to later 58×175 mm two-column CAB-FENDER routing work and the current master restore.
- `cabinet-simulators/pcb/PCB_PRE_ROUTE_ENGINEERING_AUDIT_R0.2_2026-12-07.md` and dated R3.x checkpoints are historical audit records; their earlier generic 2×8 header and old board geometry notes have been superseded by later connector decisions and current files.
- Do not use any stale DRC/unconnected-pad counts as current.
- Do not restart from the older PSU-first interpretation; current user-approved release order is the matched CAB-FENDER + MAINBOARD pair, with PSU work deferred.

### 13.7 Other active/parked workstreams preserved in the same repository

- **SM57 microphone card:** continue only after the MAINBOARD/CAB-FENDER priority is protected. The R0.2 restore file records the previous ngspice/XSPICE regression as passed, while stability, internal quad-package crosstalk, physical parasitics, full tolerance corners and hardware checks remain open. The 1 Ω shared-rail stress case was deferred, not passed. Do not begin MD421 as a parallel workstream unless the user changes priorities.
- **Twin/Bassman response modelling:** preserve all analytical reports, .cir decks, .lib models, Monte Carlo/sensitivity scripts and source evidence in `cabinet-simulators/`; these are project data, not disposable drafts.
- **Fender Twin Reverb AB763 full reference:** root README describes the separate complete factory-reference reconstruction. Do not confuse it with the CAB-FENDER cabinet-response card or claim it is the same circuit.

### 13.8 Exact resume sequence for next session

1. Read only this master restore file first.
2. Check branch HEAD; expect `0406e4330a9505744c977875bce424e580d6d7fb` unless run 311 has published its generated-file commit.
3. Inspect workflow run 311 (`47960611650`) and its job/artifact. If it completed, download and inspect the artifact; identify the exact head SHA and any bot commit.
4. Read the fresh CAB-FENDER and MAINBOARD Freerouting logs, imported PCB files, reports and DRC. Confirm: exactly one copper layer, B.Cu disabled, zero vias, zero non-F.Cu tracks, no shorts, no unacceptable DRC, and net connectivity/jumpers accounted for.
5. Audit the WJ1–WJ5 schedule against actual board pad coordinates and the final netlist. Extend/correct it as needed; do not assume five jumpers close every remaining net.
6. Continue MAINBOARD first: finish all shared rails/grounds and selector/harness connections; then close CAB-FENDER signal routes without merging Twin and Bassman.
7. Update this same file after meaningful work (target approximately every 15 minutes). Do not create another restore-point directory or scatter competing “current” summaries.
8. Keep the release status **IN PROGRESS / NOT FOR FABRICATION** until both boards pass electrical, single-sided, DRC, mechanical connector and manufacturing checks.

**Pause state:** no further routing edits were made after commit `0406e4330a9505744c977875bce424e580d6d7fb`. This snapshot preserves the state as observed; run 311 was still executing and its final results are intentionally not guessed.


## 13. 2026-12-08 — COMPLETE SESSION HANDOFF / PAUSE POINT

This is the single resume point for the next work session. The source project and engineering records remain in this repository; do not start a broad repository search. Start with this file, then inspect only the exact paths listed below.

### Repository identity
- Repository: `miloszcichecki/Cucumber---peeling`
- Working branch: `cab-fender-twin-bassman`
- Branch head at start of this checkpoint: `3849506a6777c4d793865f36f312b6023a7812c7`
- Canonical handoff: `cabinet-simulators/RESTORE_POINT/RESTORE_POINT.md`
- MAINBOARD jumper schedule: `cabinet-simulators/pcb/MAINBOARD_WIRE_JUMPER_SCHEDULE_R0.1.csv`
- This checkpoint supersedes older R3.5x–R3.7x scratch restore notes wherever they conflict. The canonical connector geometry and mapping recorded above remain authoritative.

### Verified state from completed workflow run #310
- Run ID: `47959266476`; completed successfully; tested head `823ea508e2a45b5568b2ca4b40b055f5e9d76341`.
- Build job: `147117089189`; both boards generated and diagnostics uploaded; generated placement files committed by the workflow.
- Report timestamp in the generated DRC files: `2026-12-08T01:12:28+0000`.
- **MAINBOARD:** the F.Cu-only Freerouting pass returned exit code 0 and imported 329 F.Cu track segments, 0 vias, 0 non-F.Cu tracks; footprint positions/orientations unchanged. The deterministic slot-distribution stage had already closed the +12V, -12V, PWR_0V and AGND buses across the four active card slots (117 F.Cu segments before the autorouter import). KiCad DRC reports 0 geometric DRC violations and 5 unconnected pad pairs. Those five are selector-to-slot throws intended to be completed with insulated THT wires, not missing power buses.
- **CAB-FENDER:** local routing stage records 38 direct same-net links plus 11 local escapes; the Freerouting stage did not import an SES. Its report explicitly says `NO ROUTE IMPORTED` because the CLI hit its 300-second timeout. The original F.Cu board was retained. DRC still reports 174 unconnected pads/items and 8 J1 edge-contact clearance findings. The eight J1 findings are the intended edge fingers at the board edge; keep the exception narrowly scoped to those contacts only. This board is not routed/closed.
- The workflow's overall `success` means its commands and validations completed; it does not mean CAB-FENDER autorouting succeeded. Never treat run #310 as a CAB-FENDER routing pass.

### MAINBOARD — corrected wire schedule
The five open DRC pairs in `MAINBOARD_4SLOT_PLACEMENT_DRC_R0.1.txt` are exactly:
1. `S3_BASSMAN_IN`: J_SLOT3.6 (74.680, 131.060) → J_SEL.7 (88.000, 63.650).
2. `S3_BASSMAN_OUT`: J_SLOT3.7 (74.680, 127.100) → J_SEL.16 (88.000, 86.510).
3. `S4_BASSMAN_IN`: J_SLOT4.6 (101.280, 131.060) → J_SEL.9 (88.000, 68.730).
4. `S4_BASSMAN_OUT`: J_SLOT4.7 (101.280, 127.100) → J_SEL.18 (88.000, 91.590).
5. `S4_TWIN_OUT`: J_SLOT4.5 (101.280, 135.020) → J_SEL.17 (88.000, 89.050).

The earlier CSV had two wrong net/pad assignments (S3_TWIN_OUT and S4_TWIN_IN). It has been corrected in this pause checkpoint. The corrected schedule now lists the five DRC-open nets above, with insulated 30-AWG PTFE jumpers and no copper-layer crossover. Approximate straight lengths/cut allowances are in the CSV; measure the actual wire path during assembly. Do not use the stale earlier five-row schedule from before this checkpoint.

### Latest in-progress validation — do not assume completion
- Workflow run #311: `47960611650`, tested head `0406e4330a9505744c977875bce424e580d6d7fb`, build job `147121730068`.
- At last inspection the run was still `in_progress`, inside “Generate, route and DRC both boards in official KiCad container”. Upload and generated-file commit steps had not started.
- The CAB-FENDER Freerouting wrapper timeout was increased from 300 to 1500 seconds in the tested source. The run is intended to establish whether that gives the autorouter enough time. Inspect run #311 and its artifact before drawing conclusions.
- Run #310's artifact: `cab-fender-kicad-placement`, artifact ID `16123236508` (still available at last inspection). It contains KiCad board files, reports, DSN/SES and router logs from the timed-out 300-second run.
- If #311 is still running tomorrow, inspect it rather than starting duplicate workflows. If completed, compare its head SHA to the current branch head, inspect both reports/logs/DRC and board files, and verify any generated commit has landed.

### Immediate next actions on resume
1. Check branch head and workflow #311 status/artifacts/logs. Confirm whether the 1500-second CAB-FENDER route completed and SES was imported. If it timed out again, diagnose the DSN/net complexity and partition routing into independent signal domains/regions rather than repeatedly increasing timeout blindly.
2. MAINBOARD: verify the corrected jumper CSV against the current DRC (the five exact nets listed above), then mark the five jumpers as intentional external insulated connections. Confirm no unintended Twin/Bassman net merge. MAINBOARD PCB copper remains F.Cu-only, no vias; the board still needs mechanical/harness review and a fresh DRC after final edits.
3. CAB-FENDER: close power/ground distribution and the long signal runs on F.Cu only. Preserve the Twin and Bassman partition; only +12V, -12V, PWR_0V and AGND are shared. Do not add vias or B.Cu tracks. Keep J1 edge fingers unchanged.
4. Re-run KiCad DRC and the single-sided copper validator on both final board files. The actual contract is zero vias and zero non-F.Cu tracks/zones; KiCad's native board stack may still expose a nominal B.Cu layer, so judge the copper objects, not the layer-stack label alone.
5. Update this canonical handoff with the new run ID/head SHA, actual track/via counts, DRC results, unresolved nets and next concrete action. Do not create another competing restore folder.

### Source-of-truth file index (no repo-wide rediscovery required)
- Master project decisions and restore history: `cabinet-simulators/RESTORE_POINT/RESTORE_POINT.md`.
- Board geometry/placement: `cabinet-simulators/pcb/MAINBOARD_CARD_BANK_GEOMETRY_R0.2.md`, `MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`, `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`, and their matching `*_REPORT_R0.1.txt` / `*_DRC_R0.1.txt` files.
- Electrical mapping: `MAINBOARD_PAD_NETLIST_R0.1.csv`, `MAINBOARD_4SLOT_CONNECTOR_FUNCTION_MAP_R0.1.csv`, `MAINBOARD_4SLOT_SELECTOR_NETMAP_R0.1.md`, `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`, `CAB_FENDER_FUNCTIONAL_ZONE_MAP_R0.1.csv`.
- Routing scripts: `route_mainboard_known_nets.py`, `route_mainboard_slot_distribution.py`, `route_mainboard_freerouting.py`, `route_cab_fender_local_links.py`, `route_cab_fender_freerouting.py`.
- Validators/generators: `generate_mainboard_placement.py`, `generate_cab_fender_partitioned_candidate.py`, `validate_mainboard_pad_netlist.py`, `validate_cab_fender_physical_netlist.py`, `validate_cab_fender_module_partition.py`, `validate_card_edge_mating.py`, `validate_single_sided_boards.py`.
- Mechanical evidence/decisions: `HONGQIWEI_805_CONNECTOR_DECISION_R0.1.md`, `HONGQIWEI_805_16P_MECHANICAL_EVIDENCE_R0.1.md`, `EDAC_805_SUBSTITUTION_COMPATIBILITY_DECISION_R0.1.md`, `CAB_FENDER_J1_EDGE_CONTACT_DECISION_R0.2.md`, `SINGLE_SIDED_FABRICATION_POLICY_R0.1.md`.
- Workflow: `.github/workflows/cab-fender-kicad.yml` (pinned Freerouting 2.6.0; KiCad 9.0.9 container; run concurrency group placement-v12).

### Frozen decisions — do not reopen without new evidence
- MAINBOARD outline candidate 140 × 170 mm; CAB-FENDER outline 58 × 175 mm.
- Four 2×8 HONGQIWEI 805 connector centers: (24.0,137.0), (50.6,137.0), (77.2,137.0), (103.8,137.0) mm; pitch 26.6 mm; 1.6 mm card thickness and 25.0 mm clear laminate-face gap.
- CAB-FENDER J1.1–J1.8 on one F.Cu edge-finger row mates in order to active spring row 1–8. Opposite spring row 9–16 contacts bare reverse laminate and is unused. All four sockets have identical orientation; no row crossover or pin permutation is intended.
- Confirm purchased HONGQIWEI 805 sample/drawing and a 1:1 coupon before fabrication; this is a physical/mechanical confirmation, not an unresolved CAD signal mapping.
- No vias and no B.Cu copper; all routing on F.Cu. Preserve J1 edge-finger geometry. Keep Twin and Bassman signal domains separate.
- The boards remain provisional and **NOT FOR FABRICATION** until routing, DRC, connector/mechanical checks, chassis mounting and harness decisions are closed.

**Pause state: project sources and current engineering decisions are saved. Next session starts at workflow #311 and the MAINBOARD jumper schedule above; do not restart from an old R3.x checkpoint.**


---

## 13. 2026-12-08 pause snapshot — verified CI evidence and exact resume point

**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `cab-fender-twin-bassman`  
**Snapshot source revision:** `09fb55396924a35f864ca7a27d3e9d2bd31ec8e0` (the commit immediately before this snapshot commit).  
**Single entry point:** `cabinet-simulators/PROJECT_STATE_CURRENT/START_HERE.md`  
**Complete frozen project copy:** `cabinet-simulators/PROJECT_STATE_CURRENT/FILES/` (all 360 files under `cabinet-simulators/`, copied by Git blob identity) and `WORKFLOWS/` (all 9 CAB-FENDER workflow definitions).  
**Canonical running history:** this file remains authoritative; the snapshot directory is the self-contained frozen copy for this pause.

### 13.1 Verified result from CI run #310

Run #310: `47959266476`, source SHA `823ea508e2a45b5568b2ca4b40b055f5e9d76341`, completed successfully as a workflow. This means the scripts ran and artifacts uploaded; it does **not** mean both boards were fully routed.

- MAINBOARD: 21 footprints; 1,051 imported F.Cu track segments; zero vias; zero non-F.Cu tracks. Four shared slot buses (+12V, -12V, PWR_0V, AGND) were routed. Freerouting ended with five unconnected signal connections; the native DRC showed those five exact open connections plus four zero-length/dangling SES artifacts. No short-circuit finding was present in that DRC report.
- The five open MAINBOARD connections from the run #310 DRC are:
  1. S3_BASSMAN_IN: J_SLOT3.6 (74.680,131.060) → J_SEL.7 (88.000,63.650), 68.7 mm straight.
  2. S3_TWIN_OUT: J_SLOT3.5 (74.680,135.020) → J_SEL.15 (88.000,83.970), 52.8 mm straight.
  3. S4_BASSMAN_IN: J_SLOT4.6 (101.280,131.060) → J_SEL.9 (88.000,68.730), 63.7 mm straight.
  4. S4_BASSMAN_OUT: J_SLOT4.7 (101.280,127.100) → J_SEL.18 (88.000,91.590), 37.9 mm straight.
  5. S4_TWIN_IN: J_SLOT4.4 (101.280,138.980) → J_SEL.8 (88.000,66.190), 74.0 mm straight.
- The previous jumper CSV was wrong for two nets (it listed S3_BASSMAN_OUT and S4_TWIN_OUT instead of S3_TWIN_OUT and S4_TWIN_IN). It is corrected in this snapshot/live source to exactly the five DRC-open nets above. These are proposed insulated 30-AWG PTFE jumpers, not copper routes; do not mark them electrically closed until physical wire installation is decided and documented.
- Four MAINBOARD DRC dangling-track warnings at coordinates (13.3111,122.4968) twice, (15.5335,130.3517), and (17.0669,123.1359) were zero-length SES import artifacts. The MAINBOARD router now removes track artifacts shorter than 0.01 mm after SES import; run #311 is the first CI validation of that cleanup. Its final DRC is not yet available at this snapshot.

### 13.2 CAB-FENDER run #310 result — no successful route import

- 112/112 footprints placed; baseline 75 F.Cu tracks; zero vias.
- Freerouting timed out at 300 seconds during its SMD fanout stage (13 fanout passes recorded). The wrapper correctly rejected the absent/unfinished SES and retained the original F.Cu board. Therefore no CAB-FENDER autoroute was imported in #310.
- CAB-FENDER DRC: 8 edge-clearance errors exactly at J1.1–J1.8 edge fingers (intentional edge-contact exception requiring a narrowly scoped rule); 174 unconnected pads/items remain. No fabrication release.
- CAB-FENDER router timeout was increased from 300 to 1,500 seconds. Run #311 is testing that change. If it still stalls/times out, next step is partitioned routing by Twin/Bassman/supply signal domains, not blindly increasing timeout again.


### 13.3 Workflow queue at pause — refreshed after snapshot commit

- Run #311 `47960611650`, source SHA `0406e4330a9505744c977875bce424e580d6d7fb`, job `147121730068`: still `in_progress` at last inspection. It includes the 1,500-second CAB-FENDER timeout and MAINBOARD zero-length SES cleanup.
- Run #312 `47961800487`, source SHA `09fb55396924a35f864ca7a27d3e9d2bd31ec8e0`: `cancelled`; do not treat as validation.
- Run #313 `47962292204`, source SHA `a924886d62ba02f1570cd8f407edc7e8bea47ee6`: `pending` at last inspection. This run includes the corrected MAINBOARD jumper schedule and frozen snapshot commit.
- Current branch head at last inspection: `a924886d62ba02f1570cd8f407edc7e8bea47ee6`. The current branch may advance when #311/#313 publish generated files; re-check HEAD first thing on resume.

### 13.4 Exact files and authoritative inputs

The complete snapshot is under `cabinet-simulators/PROJECT_STATE_CURRENT/FILES/`; the following are the live source paths within the original project tree:

- MAINBOARD CAD/placement: `pcb/MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb`, `pcb/MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt`, `pcb/MAINBOARD_4SLOT_PLACEMENT_DRC_R0.1.txt`.
- MAINBOARD electrical truth: `pcb/MAINBOARD_PAD_NETLIST_R0.1.csv`, `pcb/MAINBOARD_4SLOT_CONNECTOR_FUNCTION_MAP_R0.1.csv`, `pcb/MAINBOARD_4SLOT_SELECTOR_NETMAP_R0.1.md`, corrected `pcb/MAINBOARD_WIRE_JUMPER_SCHEDULE_R0.1.csv`.
- CAB-FENDER CAD/placement: `pcb/CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`, matching report and DRC.
- CAB-FENDER electrical truth: `pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`, `pcb/CAB_FENDER_FUNCTIONAL_ZONE_MAP_R0.1.csv`, `pcb/CAB_FENDER_J1_EDGE_CONTACT_DECISION_R0.2.md`.
- Routing/generation scripts: `pcb/route_mainboard_known_nets.py`, `pcb/route_mainboard_slot_distribution.py`, `pcb/route_mainboard_freerouting.py`, `pcb/route_cab_fender_local_links.py`, `pcb/route_cab_fender_freerouting.py`, `pcb/generate_mainboard_placement.py`, `pcb/generate_cab_fender_partitioned_candidate.py`.
- Validators: `pcb/validate_mainboard_pad_netlist.py`, `pcb/validate_cab_fender_physical_netlist.py`, `pcb/validate_cab_fender_module_partition.py`, `pcb/validate_card_edge_mating.py`, `pcb/validate_single_sided_boards.py`.
- Mechanical/connector decisions: `pcb/MAINBOARD_CARD_BANK_GEOMETRY_R0.2.md`, `pcb/HONGQIWEI_805_CONNECTOR_DECISION_R0.1.md`, `pcb/HONGQIWEI_805_16P_MECHANICAL_EVIDENCE_R0.1.md`, `pcb/EDAC_805_SUBSTITUTION_COMPATIBILITY_DECISION_R0.1.md`, `pcb/SINGLE_SIDED_FABRICATION_POLICY_R0.1.md`.
- Workflow used: `.github/workflows/cab-fender-kicad.yml` (KiCad 9.0.9 container, pinned Freerouting 2.6.0; concurrency group prevents parallel builds).

### 13.5 Frozen decisions and resume order

Do not reopen without new evidence: MAINBOARD outline candidate 140×170 mm; CAB-FENDER 58×175 mm; four HONGQIWEI socket centers (24.0,137.0), (50.6,137.0), (77.2,137.0), (103.8,137.0) mm; pitch 26.6 mm; 1.6 mm cards and 25.0 mm clear laminate-face gap; J1.1–J1.8 mate sequentially to the active spring row 1–8; reverse spring row 9–16 remains unused; no vias/B.Cu copper; preserve J1 fingers; Twin/Bassman signal domains separate. Physical connector sample/1:1 coupon still required before fabrication.

Resume in this exact order:
1. Inspect #311 completion/artifacts and current branch HEAD; then inspect #313 after it leaves pending. #312 was cancelled. Compare generated files against the HEAD and this snapshot.
2. Confirm MAINBOARD zero-length artifacts are gone in the new DRC. Keep the five jumper nets listed above; verify the corrected CSV against the new DRC before any physical jumper installation.
3. Inspect CAB-FENDER 1,500-second router result. If no SES import, partition routing; do not accept #310 as a route.
4. Continue F.Cu-only routing, preserve signal separation, re-run DRC and validators; update this file and the canonical restore point before any fabrication claim.

**Pause verdict:** all design sources and historical project files are preserved in the frozen snapshot. Both boards remain provisional and NOT FOR FABRICATION. The next session starts at CI #311/#313 and the exact DRC-open MAINBOARD nets above — not at an old R3.x checkpoint.


### 13.6 Preserved CI artifact archive

The complete run #310 diagnostic ZIP (KiCad boards, DRC reports, Freerouting DSN/SES files and router logs) was downloaded and separately preserved in the user's Library:
- Library path: `/Cabinet Simulator Project Snapshots/run310-kicad.zip`
- Library file ID: `file_000000004778821080374d0ccf4cbcfc`
- Stable Library record ID: `libfile_40df1258a12c8191bde434a3802376b5`
- Folder: https://chatgpt.com/library/d/6b175c5312648191a219e62124befdc0
- Original GitHub Actions artifact: run #310, artifact ID `16123236508`.

This archive preserves the exact #310 router logs, DSN/SES and DRC evidence; do not rely on the temporary Actions artifact alone.


## 14. 2026-12-08 CONTINUATION — verified #311/#313 results and partitioned reroute

**This section supersedes the workflow queue and pending-result statements in section 13.** The frozen PROJECT_STATE_CURRENT folder remains a historical snapshot; this live restore point is the current engineering handoff.

### 14.1 Branch and completed CI runs

- Branch: cab-fender-twin-bassman.
- Pre-reroute source HEAD: 04c5ea54628a19b547ae2e2ddf9cdab4c94367cd.
- Run #311, ID 47960611650, source SHA 0406e4330a9505744c977875bce424e580d6d7fb: **completed / success**, artifact ID 16124124229.
  - MAINBOARD DRC: 0 geometric violations, 6 unconnected pads/items.
  - CAB-FENDER: no routed SES artifact in the ZIP; DRC remained at 8 intentional J1 edge-finger findings and 174 unconnected pads/items. The longer timeout alone did not complete routing in this run.
- Run #313, ID 47962292204, source SHA a924886d62ba02f1570cd8f407edc7e8bea47ee6: **completed / success**, artifact ID 16126892067.
  - Both artifacts are preserved in the active conversation runtime as run-16124124229.zip and run-16126892067.zip; the original #310 archive remains in the persistent Library folder recorded in section 13.6.
  - CAB-FENDER Freerouting completed in 1,222.48 s (24 min 27.66 s), produced an SES and imported 708 F.Cu track segments. Zero vias and zero non-F.Cu tracks were imported. Routing remained incomplete: 71 unconnected pads/items. DRC reported 9 findings: 8 J1 edge-finger copper-to-edge findings (intentional but still require a narrowly scoped exception) plus one zero-length dangling B1_X track warning.
  - MAINBOARD imported 330 F.Cu track segments, zero vias and zero non-F.Cu tracks. DRC reported five unconnected signal pairs and one dangling BUFFER_OUT track warning (55.59 mm); no footprint errors. Do not ignore that non-zero dangling track warning.
  - #313 is a successful workflow execution, not a fabrication-ready PCB release.

### 14.2 Current MAINBOARD jumper schedule — corrected against #313 DRC

The live MAINBOARD_WIRE_JUMPER_SCHEDULE_R0.1.csv was corrected after comparing it with the actual #313 DRC pairs. It now contains exactly:

1. S2_TWIN_IN: J_SLOT2.4 (48.080, 138.980) → J_SEL.4 (88.000, 56.030), 92.1 mm straight.
2. S3_BASSMAN_OUT: J_SLOT3.7 (74.680, 127.100) → J_SEL.16 (88.000, 86.510), 42.7 mm straight.
3. S3_TWIN_IN: J_SLOT3.4 (74.680, 138.980) → J_SEL.6 (88.000, 61.110), 79.0 mm straight.
4. S3_TWIN_OUT: J_SLOT3.5 (74.680, 135.020) → J_SEL.15 (88.000, 83.970), 52.8 mm straight.
5. S4_BASSMAN_OUT: J_SLOT4.7 (101.280, 127.100) → J_SEL.18 (88.000, 91.590), 37.9 mm straight.

These are proposed 30-AWG PTFE insulated wire links with approximately 12–13 mm assembly allowance. They are not installed copper and must not be marked electrically closed until physical installation and continuity verification. The previous five-link schedule belonged to an older routing result and was stale against #313.

The remaining DRC dangling-track warning is a separate 55.59 mm BUFFER_OUT segment ending at (78.0000, 48.4100) mm. It requires endpoint/intent inspection; do not classify it as one of the five jumper gaps or silently delete it.

### 14.3 CAB-FENDER routing strategy change committed

The 1,500-second single-board routing attempt did finish, but 71 open items remained. The live route_cab_fender_freerouting.py has therefore been changed to three sequential F.Cu-only passes:

1. Twin signal domain.
2. Bassman signal domain.
3. Shared +12V, -12V, PWR_0V and AGND distribution.

Each pass exports the current board, exposes only the selected domain's pad pins to Freerouting, and retains the other domains' existing copper as fixed physical obstacles. Successfully imported routes are saved before the next domain. Each pass has a 600-second limit. SES import is rollback-safe, footprints are checked for movement, vias/non-F.Cu tracks are rejected, and zero-length SES artifacts under 0.01 mm are removed. This is a new strategy and remains **UNVALIDATED until run #314's DRC and per-domain logs are inspected**.

The workflow artifact list now captures each domain's DSN, SES and log alongside the combined log and board files.

### 14.4 Current active validation

- Run #314, ID 48012954812, source SHA 04c5ea54628a19b547ae2e2ddf9cdab4c94367cd: **in progress** at the time this section was written.
- The build job had completed checkout and Freerouting download and was executing “Generate, route and DRC both boards in official KiCad container”.
- Do not dispatch a duplicate run. Inspect #314's per-domain Twin/Bassman/Shared results, imported track counts, final DRC and MAINBOARD jumper schedule before deciding the next edit.

### 14.5 Binding release state

Both boards remain **IN PROGRESS / NOT FOR FABRICATION**. Preserve all frozen geometry, the 25.0 mm laminate-face clearance, HONGQIWEI 805 mating order, one-sided F.Cu-only construction, zero vias, and strict Twin/Bassman separation. A successful workflow status is not a substitute for electrical closure, fresh DRC, physical connector coupon/sample verification, harness review or chassis stack-up.


### 14.6 Follow-up source edits after #314 was queued

- Run #315, ID 48013668939, is **pending** behind #314. Its fixed source SHA is f7aa793bb8180c580cef65446137920cb1ea1b11. It includes the three-domain CAB-FENDER router and the correction that updates the placement report's F.Cu track count after routing.
- After #315 was queued, inspection of the #313 MAINBOARD board identified the cause of the 55.59 mm dangling BUFFER_OUT segment: the TP5 spur was disconnected from the selector/feedback branch at its upper endpoint. The live route_mainboard_known_nets.py was revised in commit fc6aed535a6d11193297f60e53883a3ea8bed11 to connect the TP5 spur from the lower (82,74) junction, clear of the S4_BASSMAN_IN escape corridor. The associated engineering note was updated in commit c3618acbf09696febee864c78a66fab306485113.
- This MAINBOARD routing correction is **not included in #315's fixed source SHA**. It needs a subsequent integrated CI run after #315 completes. Do not treat the proposed repair as validated until DRC confirms the dangling warning is gone and no new clearance violations appear.
- Current live branch HEAD at this update: c3618acbf09696febee864c78a66fab306485113.


### 14.7 Run #314 evidence and current jumper automation

Run #314 completed successfully; artifact ID 16146617446 (156,922 bytes), source SHA 04c5ea54628a19b547ae2e2ddf9cdab4c94367cd.

- CAB-FENDER: the partition script successfully launched the TWIN router pass and saved a 32,378-byte SES after 217.21 s. The router reduced its selected Twin domain to 16 unrouted connections, but reported 71 pre-existing clearance violations in the loaded DSN. The Python import/rollback path then failed with “Could not restore pre-import board after TWIN failure”; because the backup filename ended in .kicad_pcb.pre_TWIN, KiCad could not reload it. The original board was retained: 75 F.Cu tracks, 8 J1 edge findings, 174 unconnected pads, no imported routes. Bassman and Shared stages did not run. Do not treat the TWIN SES as imported or the route as validated.
- MAINBOARD: 296 imported F.Cu tracks, zero vias/non-F.Cu tracks. DRC reported **0 violations, 0 dangling tracks, 5 unconnected pad pairs**. This run did not include the later proposed BUFFER_OUT source edit, so the prior dangling-track warning is not reproducible in #314. The candidate edit to route_mainboard_known_nets.py was therefore reverted in commit 4d45602709078daf660e23a933b78b136b81a93a; keep the previously validated route generator unless a fresh DRC again shows a real dangling endpoint.
- #314's five DRC-open MAINBOARD pairs differ from #313: S1_BASSMAN_IN (J_SLOT1.6 → J_SEL.3), S2_TWIN_IN (J_SLOT2.4 → J_SEL.4), S4_BASSMAN_OUT (J_SLOT4.7 → J_SEL.18), S4_TWIN_IN (J_SLOT4.4 → J_SEL.8), and S4_TWIN_OUT (J_SLOT4.5 → J_SEL.17). This confirms that a manually maintained jumper CSV can become stale when Freerouting produces a different legal route.

To eliminate that recurring mismatch, a new generator was added at pcb/generate_mainboard_wire_jumper_schedule.py. It reads the final MAINBOARD DRC, accepts only matching PTH pad-to-pad opens, verifies each pad's coordinates and net against the current KiCad board, computes straight length and a 12 mm cut allowance, and writes the CSV plus a diagnostic report. The workflow now calls it **after** MAINBOARD DRC and archives/commits both outputs. This change is not present in the already queued #315 source; it requires the next integrated run.

The CAB-FENDER partition importer was also corrected so its pre-import backup filename ends in .kicad_pcb and the original SES import exception is retained in diagnostics. That fix is committed after #315's fixed source SHA and requires a subsequent run to reveal the true import result.


### 14.8 Run #315 completed — partition importer still blocked by backup-path bug

Run #315, ID 48013668939, completed/success with artifact ID 16147680388; source SHA f7aa793bb8180c580cef65446137920cb1ea1b11.

- CAB-FENDER repeated the same TWIN-only result as #314: Freerouting completed the TWIN pass in 217.21 s, saved a 32,378-byte SES, reported 16 remaining Twin connections and 71 pre-existing fixed trace/via clearance violations. The Python script again failed during rollback because the backup file extension was invalid. No SES was imported; no Bassman or Shared pass ran. Final KiCad DRC remained 8 J1 edge findings and 174 unconnected pads/items. The track-count report correction in #315 did not change this because the route was never imported.
- MAINBOARD: 0 DRC violations, 0 dangling tracks, 5 unconnected pad pairs. The current five #315 pairs are:
  1. S3_BASSMAN_IN: J_SLOT3.6 (74.680,131.060) → J_SEL.7 (88.000,63.650).
  2. S3_BASSMAN_OUT: J_SLOT3.7 (74.680,127.100) → J_SEL.16 (88.000,86.510).
  3. S3_TWIN_OUT: J_SLOT3.5 (74.680,135.020) → J_SEL.15 (88.000,83.970).
  4. S4_BASSMAN_IN: J_SEL.9 (88.000,68.730) → J_SLOT4.6 (101.280,131.060).
  5. S4_TWIN_OUT: J_SEL.17 (88.000,89.050) → J_SLOT4.5 (101.280,135.020).
- The static CSV in the #315 artifact still reflects #313 and is therefore stale. The DRC-derived schedule generator and workflow integration have since been committed to the live branch; the next integrated run must validate that the CSV/report are regenerated from the exact DRC produced in that same run.
- Artifacts #314 and #315 are now preserved in Library at /Cabinet Simulator Project Snapshots/run314-kicad.zip and run315-kicad.zip. Their Library IDs are libfile_b54e3640cb508191b41c1d92008a18da and libfile_ffe3fed93b1c8191b7d1b8c6b63863a7.
- Current live branch HEAD at this update: 7bc0fb7d2d7875b69f3e417dd6a6ed17a02fc23d.

The corrected CAB-FENDER backup filename now ends in .kicad_pcb and the original SES import exception is retained. The next integrated run is required to determine whether the filtered TWIN SES imports cleanly; if it does, continue through Bassman and Shared. The DRC-derived jumper generator must also be exercised in that run. Both boards remain NOT FOR FABRICATION.


### 14.9 Integrated run #316

- Run #316, ID 48015629997, source SHA d4b2054e01aa245241bfa8959d2c51df3ec5a79f, was **in progress** at this update. Checkout and Freerouting download had succeeded; the combined KiCad generation/routing/DRC step was still running.
- #316 includes the corrected .kicad_pcb backup filename and the DRC-derived MAINBOARD jumper generator plus workflow call. It is the first run that can validate those two fixes together.
- A small follow-up commit be2c0ea4ed9fe58e9507c9e66defb67f596c9bc2 corrected the Python regex used to update the CAB-FENDER report's final F.Cu track count and fixed rollback diagnostic line breaks. It is after #316's pinned source SHA and does not change board geometry or routing. The next integrated run after #316 should include this reporting-only correction.
- Current live branch HEAD at this update: be2c0ea4ed9fe58e9507c9e66defb67f596c9bc2.
- Do not launch another run while #316 is active. Inspect its actual TWIN import reason, whether Bassman/Shared ran, final DRC counts, and generated MAINBOARD jumper report first.


### 14.10 Run #316 completed and #317 diagnostic rerun

Run #316, ID 48015629997, source SHA d4b2054e01aa245241bfa8959d2c51df3ec5a79f, completed successfully at 08:15:19 UTC. Artifact ID 16147852320 (235,046 bytes), archived in Library as run316-kicad(1).zip (Library file ID libfile_577f666a1dbc8191b46ef72e6d842bff).

**CAB-FENDER #316**
- All three Freerouting stages ran and produced SES files: TWIN (45,203 bytes), BASSMAN (31,581 bytes), SHARED (33,826 bytes).
- None of the three SES files was imported into the KiCad board. The first stage failed with TypeError("'SwigPyObject' object is not iterable"); subsequent stages failed with AttributeError("'SwigPyObject' object has no attribute 'GetFootprints'").
- The first stage removed 32 zero-length tracks in memory before failing; rollback/reload left an invalid SWIG proxy for subsequent stages. The final board therefore remained at its original 75 F.Cu tracks, 8 copper-edge findings at J1.1–J1.8, 174 unconnected pads, and 0 footprint errors. Do not count the SES track data as imported or validated.
- Router-side residuals in its best attempts: TWIN 18 unrouted connections / 70 router violations; BASSMAN 16 / 67; SHARED 3 / 69. These are router diagnostics, not KiCad DRC counts. The final DRC is still the authoritative board-level check.

**MAINBOARD #316**
- 299 imported F.Cu tracks; 0 vias; 0 non-F.Cu tracks; footprint positions unchanged.
- KiCad DRC: 0 violations, 6 unconnected pad pairs, 0 footprint errors.
- The DRC-derived schedule generator succeeded: 6/6 pad pairs parsed, 0 unresolved; it verified coordinates and net names against the current board. The generated CSV and report are in the #316 artifact.
- Exact proposed 30-AWG PTFE insulated links (not installed):
  1. S2_BASSMAN_IN: J_SLOT2.6 (48.080,131.060) → J_SEL.5 (88.000,58.570), 82.8 mm straight, 95 mm cut.
  2. S2_BASSMAN_OUT: J_SLOT2.7 (48.080,127.100) → J_SEL.14 (88.000,81.430), 60.7 mm straight, 73 mm cut.
  3. S2_TWIN_OUT: J_SLOT2.5 (48.080,135.020) → J_SEL.13 (88.000,78.890), 68.9 mm straight, 81 mm cut.
  4. S3_BASSMAN_IN: J_SLOT3.6 (74.680,131.060) → J_SEL.7 (88.000,63.650), 68.7 mm straight, 81 mm cut.
  5. S3_TWIN_OUT: J_SLOT3.5 (74.680,135.020) → J_SEL.15 (88.000,83.970), 52.8 mm straight, 65 mm cut.
  6. S4_BASSMAN_OUT: J_SEL.18 (88.000,91.590) → J_SLOT4.7 (101.280,127.100), 37.9 mm straight, 50 mm cut.
- These are proposals only. No net is electrically closed until the physical wire is installed and continuity-tested.

**#317 diagnostic instrumentation**
- Run #317, ID 48018794976, source SHA acb16318e4f879d716682bc2a4913a35e186df3f, was in progress at the time of this update.
- The CAB-FENDER router now records the exact Python traceback and failing phase for each SES transaction. Rollback copies the backup over the board file and reloads from the canonical board path, rejecting an object without a usable GetFootprints method. This should distinguish whether the failure is during SES import, footprint verification, zero-length cleanup, or board save.
- Do not interpret #317 as a design release. Inspect its traceback before making another importer change.


### 14.10 Run #316 inspected; selector-open classification confirmed; KiCad importer hardened

Run #316, ID 48015629997, source SHA d4b2054e01aa245241bfa8959d2c51df3ec5a79f, completed successfully as a GitHub Actions job. Artifact ID 16147852320 is preserved in Library as /Cabinet Simulator Project Snapshots/run316-kicad(2).zip (Library file ID libfile_297b119c80b481919b89e8c50c32c8b3).

**MAINBOARD #316**
- KiCad DRC: 0 violations, 0 dangling tracks, 6 unconnected pad-to-pad pairs (12 pads).
- All six are selector-throw wiring connections; no other category of open net appears:
  1. S2_BASSMAN_IN — J_SLOT2.6 ↔ J_SEL.5
  2. S2_BASSMAN_OUT — J_SLOT2.7 ↔ J_SEL.14
  3. S2_TWIN_OUT — J_SLOT2.5 ↔ J_SEL.13
  4. S3_BASSMAN_IN — J_SLOT3.6 ↔ J_SEL.7
  5. S3_TWIN_OUT — J_SLOT3.5 ↔ J_SEL.15
  6. S4_BASSMAN_OUT — J_SLOT4.7 ↔ J_SEL.18
- These are not connections between the six nets. Each is a distinct slot signal that must reach its own selector throw. The 2P8T selector then chooses one input/output pair; no slot-to-slot signal short is allowed.
- The DRC-derived schedule generator worked: six WJ proposals, all six pairs parsed, zero unresolved pad/coordinate/net mismatches. Proposed 30-AWG PTFE insulated jumper lengths/cut allowances are in the artifact CSV; they remain proposals and are not installed copper.

**CAB-FENDER #316**
- All three Freerouting domains ran and produced SES files: TWIN 246.9 s, BASSMAN 298.0 s, SHARED 116.2 s. Router CLI exit code was 0 for each.
- None of the three SES files was imported into KiCad. TWIN import failed with TypeError: 'SwigPyObject' object is not iterable; later BASSMAN/SHARED attempts encountered a stale/invalid SWIG board wrapper (SwigPyObject had no GetFootprints). Therefore the original board was retained.
- Router itself did not complete the nets: TWIN best result 18 unrouted connections, BASSMAN 16, SHARED 3. It also reported 67–70 pre-existing fixed trace/via clearance violations in the DSN. These are not KiCad DRC violations added by the router; they are pre-existing DSN geometry warnings that need separate investigation.
- Final KiCad DRC is consequently still the un-routed baseline: 8 J1 edge-contact clearance findings and 174 unconnected pads. No autorouted CAB-FENDER copper can be claimed.

**Importer correction committed**
- Commit 80dfcc34a28cd94fe17dd714cbc6ed4e3eba4040 updates route_cab_fender_freerouting.py.
- Each routing domain now starts from a freshly loaded board from disk, and a failed domain is rolled back by restoring the backup file only; it no longer reuses a possibly invalid SWIG BOARD wrapper in the next domain.
- Removed the redundant second iterator-based single-sided validation immediately after zero-length F.Cu track cleanup; the full single-sided check still occurs before cleanup, and cleanup only deletes zero-length track items.
- Phase-specific traceback diagnostics remain enabled. This is a hardening/fix candidate, not yet validated by a completed run.

**CI queue**
- Run #317 (ID 48018794976, source acb16318e4f879d716682bc2a4913a35e186df3f) was in progress at the time of this update; it does not include the per-domain fresh-board reload fix.
- Run #318 (ID 48019437145, source 80dfcc34a28cd94fe17dd714cbc6ed4e3eba4040) is pending behind #317 and contains the importer hardening above.
- Do not dispatch another run while #317/#318 are queued. Inspect #317 first, then #318 and its artifact.

Both boards remain NOT FOR FABRICATION. MAINBOARD selector jumpers need an approved physical implementation and continuity check; CAB-FENDER still requires successful imports, routed-net closure, DRC cleanup, and connector/mechanical validation.


## 14.11 — User-approved MAINBOARD output-only selector architecture and implementation candidate

Date: 2026-12-08
Branch: cab-fender-twin-bassman
Parent HEAD before this change: d1c564ad623ee920c5f4f2094d78b27e57fc1f56

### User decision
The user explicitly approved the simpler second topology:
- U6 BUFFER_OUT feeds all eight logical module inputs simultaneously (four Twin + four Bassman across four card slots).
- The eight module outputs remain independent and return to MAINBOARD separately.
- A single 1P8T break-before-make/non-shorting selector chooses only one output.
- Selector common goes directly to OUTPUT; no shared post-selector buffer.
- AGND remains common and is not switched.
- ±12 V and power/reference conductors continue directly through card-edge connectors, not through the selector.

This supersedes the earlier 2P8T input/output selector architecture. Do not combine old 2P8T pin maps with the new design.

### Electrical load check
The R0.7 input branches are approximated as 47 nF series + 31.0 kΩ (Twin) and 47 nF series + 33.2 kΩ (Bassman). Four of each in parallel produce an estimated 4.03 kΩ at 1 kHz, rising to about 21.5 kΩ at 20 Hz. One populated card is about 16.1 kΩ at 1 kHz. At 1 Vrms, the four-card 1 kHz estimate draws about 0.25 mArms from U6.

This is an analytical estimate only. TLE2071AIP real-device stability, output swing, distortion/noise, transient response and tolerance checks remain OPEN. The guitar input retains the 1 MΩ input resistance at U6's input; the approximately 4 kΩ load is downstream of the buffer.

### Source changes in this candidate commit
- MAINBOARD pad netlist: all J_SLOTx pads 4 and 6 now use common net BUFFER_OUT; eight output nets remain distinct.
- J_SEL changed from 18 contacts to 9: pads 1–8 are the eight output throws; pad 9 is OUTPUT common.
- Added a 1×9 THT selector-harness placeholder footprint.
- MAINBOARD placement generator now uses the 1×9 harness footprint.
- Known-route script removes the old U6-to-selector-common branch. Freerouting must close the shared input fanout and eight independent output routes.
- Updated manifest validator, selector net map, backplane design definition and active project scope.
- Added MAINBOARD_INPUT_FANOUT_LOAD_CHECK_R0.1.md.
- Marked the former BUFFER_OUT-to-selector-common route note as superseded.

### Validation status at checkpoint
- Source-level changes are an implementation candidate and have NOT yet passed the new KiCad workflow.
- Existing MAINBOARD #318 evidence belongs to the old 2P8T topology: 304 F.Cu tracks, zero geometric DRC violations, five unconnected items and zero vias. It does not validate this new netlist.
- CAB-FENDER #318 workflow completed, but partitioned Freerouting failed before the BASSMAN domain with "Could not reload a valid KiCad board before BASSMAN"; do not call the CAB-FENDER routing complete. CAB-FENDER DRC reported eight violations and 128 unconnected items.
- Both boards remain NOT FOR FABRICATION.

### Next actions
1. Run the updated manifest validator against the new netlist.
2. Run KiCad 9.0.9 placement generation, F.Cu routing, DRC and jumper generation.
3. Inspect the eight-input BUFFER_OUT fanout and all eight separate output routes; confirm J_SEL.9 is the sole OUTPUT common.
4. Review the same-run DRC-derived jumper list; do not use old six/five-pair schedules.
5. Resolve CAB-FENDER importer failure separately; do not conflate it with this MAINBOARD topology change.
6. Run real TLE2071AIP loaded fanout validation before fabrication.


## 14.12 — First KiCad validation after 1P8T/shared-input change

Date: 2026-12-08
Branch: cab-fender-twin-bassman
Candidate architecture commit: e41e3f1b731907a5468df77913a1acf98c860e7d
Validation run: #320, ID 48023506302, failed at the card-edge mating validator.

### Confirmed in run #320
- CAB-FENDER electrical manifest validator PASS: 112 unique references, five TLE2074AIN DIP14 allocations mapped correctly, separate Twin/Bassman inputs and outputs.
- CAB-FENDER module partition validator PASS: no audio signal net shared between Twin and Bassman modules.
- Updated MAINBOARD pad-netlist validator PASS:
  - all four 16-pad card-slot maps valid;
  - all eight module input contacts share BUFFER_OUT;
  - eight module output nets remain separate;
  - J_SEL pads 1–8 are the 1P8T throws and pad 9 is OUTPUT common.
- CAB-FENDER placement generation and 75 local F.Cu links completed.
- MAINBOARD placement generation completed: 20 footprints, 15 nets.

### Failure and root cause
The workflow stopped in validate_card_edge_mating.py because that validator still expected J_SLOT1.4 to be S1_TWIN_IN. The approved architecture intentionally changed both slot input contacts (pads 4 and 6) to BUFFER_OUT. This is a stale validation rule, not evidence of a wrong connector pinout. The physical card-edge interface itself remains unchanged.

The same run again reported CAB-FENDER partitioned route import failure before BASSMAN: "Could not reload a valid KiCad board before BASSMAN". This is a separate SWIG/KiCad board reload issue and remains open.

No MAINBOARD Freerouting, final DRC or new jumper schedule was reached in #320. Do not reuse the previous 2P8T board/DRC results as validation of the new topology. No generated-board artifact was uploaded because the workflow stopped before the artifact step.

### Corrective source change
validate_card_edge_mating.py now expects BUFFER_OUT on both MAINBOARD slot input contacts while asserting that the Twin/Bassman input and output nets remain distinct on the daughtercard. It continues to verify the eight active spring positions, pitch, row spacing, F.Cu edge-finger geometry and unused opposite row.

### Next actions
1. Run the corrected card-edge mating validator in the next KiCad workflow.
2. Allow MAINBOARD Freerouting, DRC and same-run jumper generation to complete; inspect all remaining open nets.
3. Diagnose CAB-FENDER SWIG reload failure separately, preferably isolating SES import in a fresh Python process per routing domain.
4. Keep both PCBs NOT FOR FABRICATION until routes, DRC, single-sided validation, jumper checks and physical connector validation are complete.


## 14.13 — CAB-FENDER SES importer process isolation candidate

Date: 2026-12-08
Branch: cab-fender-twin-bassman
Parent HEAD: 5f212e688b16f0ee07cb79f634d0882e2dd92749
Candidate commit: a117e5351655d4fb576bdc8d1ae46bf354bf35c5

### Why this change was made
Run #320 repeated the CAB-FENDER failure before BASSMAN: "Could not reload a valid KiCad board before BASSMAN". The previous hardening reloaded a fresh BOARD object in the same pcbnew Python process, but ImportSpecctraSES may leave SWIG-backed state invalid even after reloading.

### Candidate fix
- Added import_cab_fender_ses_worker.py. It loads the board, writes a correctly suffixed rollback backup, imports exactly one SES, saves the board and exits.
- The parent routing process no longer calls ImportSpecctraSES. It launches a fresh Python process for each domain.
- After the worker exits, the parent process reloads the saved board in its own unmodified pcbnew runtime, checks footprint geometry and single-sided copper, removes zero-length tracks, saves the verified board and then removes the backup.
- If the worker or parent verification fails, the pre-import board backup is restored.

This is designed to prevent one SES import from poisoning the SWIG wrapper state used by the next domain. It is a candidate fix, not yet validated.

### Workflow status at checkpoint
- Run #321: ID 48024446127, source SHA 5f212e688b16f0ee07cb79f634d0882e2dd92749, in progress when this checkpoint was written. It contains the corrected card-edge mating validator but the previous same-process CAB-FENDER importer.
- Run #322: ID 48025088620, source SHA a117e5351655d4fb576bdc8d1ae46bf354bf35c5, queued behind #321. It will test the fresh-process importer.
- MAINBOARD new 1P8T routing/DRC is not yet confirmed; inspect #321 first and #322 after it starts.
- CAB-FENDER remains not routed/validated until all required domains import and fresh DRC is reviewed.
- Both PCBs remain NOT FOR FABRICATION.

### Next actions
1. Inspect run #321 card-edge mating result, MAINBOARD Freerouting and DRC.
2. Inspect run #322 worker import logs for TWIN, BASSMAN and SHARED; confirm each domain reloads and imports sequentially.
3. Recheck final CAB-FENDER track count, residual unconnected pads, J1 edge-contact DRC exceptions and F.Cu-only/no-via contract.
4. Review the same-run MAINBOARD jumper schedule and TLE2071AIP loaded fanout validation.


## 14.14 — Canonical restore masters R3.74–R3.76 (2026-12-08)

### R3.74 — complete CAB-FENDER + MAINBOARD baseline
- File: `cabinet-simulators/pcb/RESTORE_MASTER_R3.74_2026-12-08.md`
- Captures the exact run #325 evidence, CAB-FENDER TWIN/BASSMAN/SHARED routing failure, J1 edge-contact DRC, and the then-current MAINBOARD signal-chain decision R0.2.
- R3.74 is the full technical baseline; do not treat its run #325 SUCCESS as a fabrication pass.

### R3.75 — two-input architecture and pad design
- File: `cabinet-simulators/pcb/RESTORE_MASTER_R3.75_2026-12-08.md`
- Captures the user's clarification that both instrument and balanced/unbalanced line paths are processed independently before external mechanical selection, then buffered to all eight CAB inputs.
- Records the INA2134 differential receiver, 1 MΩ instrument input, symmetrical +4 dBu/−10 dBV pad, power distribution and MIC return topology.

### R3.76 — current canonical state
- File: `cabinet-simulators/pcb/RESTORE_MASTER_R3.76_2026-12-08.md`
- Source commit: `46842f9eadc5f99b0c3d0fb94df13534e7a4a06b`; restore document commit: `e9a83ddca54b760d8b59a0300f2ba9629aa3aa44`.
- MAINBOARD run #1 failed with 13 DRC violations, 10 unconnected pairs and 5 unresolved wire-link mappings. R0.2 placement and routing corrections are committed; MAINBOARD run #2 is active (ID `48062761311`).
- CAB-FENDER run #341 exposed a SWIG `GetPosition` failure after SES import. The parent has been rewritten to orchestrate fresh pcbnew processes per entire domain; CAB run #342 is active (ID `48062761293`).
- Both PCBs remain NOT FOR FABRICATION. R3.76 is the first-stop canonical document for resumption.

Continue writing a complete new canonical restore master every 15 minutes of active work. Keep this ledger as an index; the linked restore master is the full state, not this short ledger entry.
