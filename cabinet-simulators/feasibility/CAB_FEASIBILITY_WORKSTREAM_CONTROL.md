# CAB feasibility audit — workstream control

Status: ACTIVE — setup / source reconciliation
Working branch: `work/cab-feasibility-audit`
Repository: `miloszcichecki/Cucumber---peeling`
Read-only source branch: `cab-fender-twin-bassman`

## Branch isolation rules

1. All writes for this workstream MUST target `work/cab-feasibility-audit`.
2. `cab-fender-twin-bassman` and every other pre-existing branch are read-only sources. Read files or inspect history there only when needed; never commit, update, delete, or repair files there.
3. Do not merge, cherry-pick, or copy changes back to any source branch without the user's explicit approval.
4. Before each write, verify the current working branch and the target file state. Never assume a remembered commit SHA is current.
5. Keep one canonical status/control document for this workstream. Do not create competing RESTORE MASTER files.
6. Every completed task must have inspectable artifacts and a reproducible validation result. If not run, mark NOT RUN; if blocked, mark BLOCKED. Never claim a pass without evidence.
7. Do not change accepted electrical functionality or silently substitute parts to make placement fit.

## Trial objective

Establish whether the complete Fender CAB card electronics (Twin 2x12 Jensen reference + Bassman-style 4x10 reference) can be physically placed and routed within the user's current exploratory card envelope, before committing to a production PCB.

The trial is a feasibility audit, not a production PCB release. First reconcile the electrical source of truth, component manifest, footprints, board outline, connector interface, and mechanical arrangement. Then perform a measured placement/clearance study and report whether the target outline is feasible, infeasible, or still blocked by missing evidence.

## Current user-level mechanical assumptions (exploratory, not yet frozen)

- Candidate card outline: 60 x 190 mm.
- Rack internal depth used for planning: approximately 250 mm.
- Front and rear reservations: provisionally 30 mm each, leaving approximately 190 mm for cards.
- Two-card vertical stack envelope: approximately 70 mm internal height.
- Allow approximately 5 mm clearance at the bottom, 5 mm between the lower card's tallest components and the upper laminate, and 5 mm at the top; laminate thickness assumed 2 mm each. This gives a conservative total mechanical allowance of about 20 mm outside the two component-height zones.
- Component height target: approximately 23–24 mm maximum per card, subject to actual stack cross-section and orientation.
- Front-panel manipulators (switches, selectors, potentiometers, jacks) are not mounted on the cards. Cards carry only electronics and their interconnects. Actual connector bodies, cable bend radii, and keep-out zones must still be modelled.
- These are planning assumptions, not a frozen mechanical specification. Do not silently replace them with legacy board dimensions.

## Legacy CAB source material found on the read-only source branch

The following files were fetched successfully from `cab-fender-twin-bassman` and are reference inputs only:

- `cabinet-simulators/CAB_FENDER_CURRENT_BASELINE.md`
  - Identifies the R0.7 electrical design as the CAB-FENDER baseline.
  - Contains older mechanical/interface statements that conflict with later documents; treat it as an electrical index, not unquestioned mechanical authority.
- `cabinet-simulators/pcb/CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`
  - Physical component/netlist manifest; file currently contains 112 component records according to the placement generator's guard.
- `cabinet-simulators/pcb/generate_cab_card_50x200.py`
  - Legacy placement generator; explicitly targets 50 x 200 mm.
- `cabinet-simulators/pcb/CAB_FENDER_50x200_PLACEMENT_PLAN_R0.1.md`
  - Legacy 50 x 200 mm placement plan.
- `cabinet-simulators/pcb/CAB_CARD_MECHANICAL_ENVELOPE_R0.1_2026-12-08.md`
  - States 50 x 200 mm as its active envelope for that historical branch revision, with connector datum and placement still pending.
- `cabinet-simulators/pcb/MAINBOARD_VARIANT_2_TOPSIDE_CAP_CANDIDATE_R0.3_2026-12-08.kicad_pcb`
  - Legacy MAINBOARD candidate; not presumed compatible with the new stack-and-wiring architecture.

## Known conflicts and open questions

1. The legacy CAB index includes a provisional 120 x 58 mm statement, while the later mechanical envelope and placement plan specify 50 x 200 mm. The generator also targets 50 x 200 mm. These are historical design states and must be reconciled, not blended.
2. The current exploratory target of 60 x 190 mm belongs to the newer mechanical discussion and has not yet been proven against the full component set.
3. The user's earlier concern is specifically area feasibility: even if many cards fit, a dense card may be physically impossible to place and route at the available area. This must be tested before detailed PCB routing.
4. A footprint-area sum is not sufficient. Placement must include actual component body outlines, pad access, THT drill/pad clearances, one-sided routing constraints where applicable, connector bodies, cable exits, copper clearances, and manufacturable track widths/spacings.
5. Horizontal mounting of tall capacitors or right-angle connectors may be considered only where the actual part, lead geometry, assembly, soldering access, and electrical behaviour permit it.
6. Do not assume the previous 58 x 175 mm attempt's failure mode or the later 200 mm extension without inspecting the actual legacy artifacts and evidence.

## Required outputs for the trial

- Reconciled source-of-truth note for the CAB card electrical design and mechanical interface.
- Audited component manifest with source, package dimensions, footprint, height, mounting orientation, and confidence/status.
- Placement feasibility drawing/report for the candidate outline.
- Collision, keep-out, copper/routing-density and THT assembly checks.
- Explicit result: PASS / FAIL / BLOCKED / NOT RUN for each gate.
- Final recommendation: retain 60 x 190 mm, change the outline, split/reassign functions only with user approval, or identify the exact blocking items.

## Immediate next task

Inspect the complete legacy CAB manifest, generator, placement plan, mechanical envelope, relevant KiCad board files, and available validation workflows. Identify which artifacts are electrically authoritative, which are historical, and which claims about the 58 x 175 / 50 x 200 geometry are actually supported. Do not create or modify a production PCB during this source-reconciliation step.


## Additional user-confirmed home-etching constraints (2026-12-09)

These are mandatory feasibility constraints for the CAB placement/routing audit:

- Copper layer: exactly one routed copper layer (single-sided PCB).
- Minimum finished track width target: 1.0 mm.
- Minimum copper-to-copper clearance target: 1.0 mm.
- The design must be realistically manufacturable by the user's home toner-transfer and etching process. Do not treat nominal CAD geometry as sufficient; account for undercut/over-etch and practical process margin. Prefer wider tracks and larger clearances wherever feasible.
- THT assembly only, except a specifically user-approved IC-on-DIP-adapter case. No SMD soldering by the user.
- Axial resistors may be mounted vertically where electrically, mechanically, thermally, and serviceably acceptable; do not assume all resistors must lie flat.
- Tall capacitors may be laid horizontally where the actual part geometry, lead spacing, solder access, polarity, and mechanical restraint permit.
- Right-angle / horizontal connectors may be used where a suitable THT part exists and the connector body/cable exit clears the enclosure and neighbouring boards.
- All panel controls (selectors, switches, potentiometers, jacks) are panel-mounted, not PCB-mounted. PCB-mounted interconnect connectors and their cable access still consume real board area and require keep-outs.

## Area-feasibility gate

A placement is not a pass merely because footprints fit inside the outline. It must also demonstrate:
1. all required components and connectors are present;
2. no body, pad, drill, courtyard, solder-side lead, or mounting collision;
3. enough usable routing channels for one-sided routing;
4. every track and copper clearance meets the 1.0 mm minimum, with additional process margin where practicable;
5. the proposed routing topology is achievable without hidden jumpers, unapproved wire links, extra copper layers, or reduced electrical functionality;
6. the assembly can be built and soldered by the user with the stated home process.

Any exception (for example a jumper wire or a narrower trace) is a FAIL against the current constraint unless the user explicitly approves a design-rule change. Do not quietly waive constraints.

## Historical geometry recollection — user-provided, not yet independently verified

The user recalls an earlier 58 x 175 mm attempt where the two CAB modules (Twin and Bassman) were assessed as unlikely to fit together. The board was then lengthened toward 200 mm to provide more room. Work later shifted to MAINBOARD issues before this CAB placement/routing question was closed. The precise failure mechanism is not yet established. Treat this recollection as a lead to investigate, not as a verified technical conclusion.


## Verified historical placement evidence (read-only source branch)

Commit inspection has established the following:

- Commit `2399e871914cf3728bc6883991397583085a2b11` changed the earlier CAB generator outline from 58 x 120 mm to **58 x 175 mm**. The generator used a MaxRects placement approach and explicitly failed if its packing zones overflowed. Its report text stated that the result had zero tracks and was placement plus assigned pad-net data only, not a routed PCB.
- Commit `ebbeca3f37cb6217d8d4dbe0921a3417a01beab5` records 58 x 175 mm as approved in the then-current mechanical design. This approval belongs to the old vertical-card / four-slot architecture and is historical context, not approval of the current 60 x 190 mm horizontal-stack concept.
- A later 50 x 200 mm generator uses 112 manifest rows and three placement lanes per module, with a nominal internal placement gap of 0.80 mm. Its own report explicitly says: 0 copper tracks, 0 vias, 0 zones; placement/ratsnest only; gross body-box screening only; not a routed or fabrication-ready board.
- The 50 x 200 mm generator's placement algorithm can raise a lane-capacity exhaustion error, but its existence alone does not establish that the earlier 58 x 175 mm design failed for one single specific reason.
- A historical DRC diagnostic associated with the 58 x 175 mm candidate showed unconnected pads and routing remnants. It is not a clean manufacturing pass and must not be used as evidence of a finished one-layer route.
- The exact causal chain from the 58 x 175 mm layout to the later 50 x 200 mm layout is not yet fully reconstructed. Do not state as fact that only area, only two-column packing, or only copper routing caused the change until the relevant generator revisions and reports have been compared.

## Consequence for the current audit

The historical 58 x 175 mm and 50 x 200 mm work is useful evidence of prior packing experiments, but neither proves feasibility under the user's current rules. The current trial must be a fresh, constraint-driven audit against 60 x 190 mm (unless the user later changes that target), with at least 1.0 mm track width and 1.0 mm copper clearance, one copper layer, home toner-transfer/etch margin, and THT assembly. The older 0.80 mm placement gap is not acceptable as a substitute for these routing rules.
