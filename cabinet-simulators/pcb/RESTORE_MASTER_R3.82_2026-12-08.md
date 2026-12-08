# RESTORE MASTER R3.82 — 2026-12-08 15:08 UTC
## Current canonical resumption point — do not release intermediate PCB files

**Repository:** `miloszcichecki/Cucumber---peeling`
**Branch:** `cab-fender-twin-bassman`
**Branch HEAD at capture:** `d1eed691dae9b18d4bea9ecdac24c9c8f2511dda`
**Previous canonical point:** R3.81 (preserved verbatim below)
**Capture:** 2026-12-08 15:08 UTC
**Status:** Neither MAINBOARD nor CAB-FENDER is production-ready. User explicitly requires only complete, manufacturing-ready outputs. Do not send, package, or label current candidates as production files. This checkpoint is the authoritative continuation point for the next conversation.

> This R3.82 top section supersedes all older run statuses and claims in R3.81. R3.81 is retained below in full as historical evidence.

## 1. User's explicit release requirement
The user clarified that they do not want provisional or interim files. Do not send any KiCad candidates, temporary PDFs, suggested jumper schedules, partial BOMs, or unverified production exports. Deliver only after the complete manufacturing package has been generated and validated:
- Native KiCad PCB and source schematic.
- Gerber copper/mask/silkscreen/outline outputs suitable for the chosen fabrication method, plus Excellon drill if applicable.
- For home thermotransfer: true-scale 1:1 mirrored copper PDF (bottom-view transfer orientation), with page scale verified; no fit-to-page.
- Component placement/assembly drawing PDF with readable references, polarity/orientation, and connector pin-1 indicators.
- Complete BOM with designator, exact value, tolerance, power/voltage rating, package/lead pitch, approved orderable manufacturer part number, quantity, and sourcing availability.
- Electrical schematic PDF for assembly/debugging.
- Mechanical outline/dimensions, mounting holes, edge-connector contact drawing and verified insertion orientation.
- Final DRC report, unconnected count, single-sided validation, and an explicit manufacturing checklist.
- A single versioned ZIP/release folder only when every file refers to the same frozen PCB revision.
- Do not send via email unless the user explicitly asks for an email to a confirmed address. No email was sent in this session.

## 2. MAINBOARD R0.2 — current measured state, NOT production-ready

### 2.1 Current authoritative source
- Board file: `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.2.kicad_pcb`
- Board file blob SHA at capture: `239c18c79b62a629148830fad6046cdc1553a99a`
- Generated-board commit: `c15a637e6e67b9533be7742c0dde183c7059e584`
- Mainboard source routing commit: `d35aa40f77f3bf87077cb2b04222d90f438ed9bd`
- Successful workflow #14, run `48084620368`, artifact `16178187379`.
- 38 footprints, 483 F.Cu segments, 0 vias, 0 non-F.Cu copper.
- KiCad DRC: **0 violations**, but **3 unconnected output-selector nets** remain. Thus it is not complete and must not be presented as production-ready.
- Board report outline candidate: **140 × 170 mm**. Chassis mounting holes and final connector order codes remain open.
- Several connector footprints/values are explicitly placeholders (805 16P daughtercard connectors, terminal blocks, input/output harnesses). Actual purchased connector drawing/sample, contact numbering, board thickness, insertion depth, retainer fit, and panel harness contact tables have not yet been verified.
- No verified final schematic PDF, mirrored 1:1 transfer PDF, assembly drawing PDF, manufacturing Gerbers/Excellon, or complete orderable BOM exists in the PCB folder.

### 2.2 Approved two-input architecture — do not regress
Two separate physical input paths must be conditioned independently; only then does the mechanical source selector choose the source feeding the CAB fanout:
1. Instrument input: `J_INST_IN → R1 1 MΩ → U6 TLE2071AIP` high-impedance buffer → `INST_OUT`.
2. Line input: `J_LINE_IN HOT/COLD` balanced or unbalanced → matched THT film coupling capacitors C5/C6 (4.7 µF / 100 V) → bias/attenuation network → `U7 INA2134PA` differential receiver/desymmetrizer → `LINE_OUT`.
3. External mechanical selector `J_MODE` selects `INST_OUT` or `LINE_OUT` to `MODE_SELECTED`.
4. U7 channel B buffers selected source to `CAB_INPUT`.
5. `CAB_INPUT` fans out to all daughtercard CAB inputs. The 1P8T selector is downstream and selects processed CAB output; it does not select the input source.
6. MIC input/return and system output stay as defined in the canonical R3.80/R3.81 records.
Do not collapse instrument and line paths into one shared unconditioned jack or put the source selector ahead of their separate conditioning stages.

### 2.3 Exact remaining three selector opens
Same-run DRC report `MAINBOARD_4SLOT_PLACEMENT_DRC_R0.2.txt` states:
- WJ1 / `S1_TWIN_OUT`: `J_SLOT1.5 → J_SEL.1`, straight 45.1 mm, suggested cut 58 mm.
- WJ2 / `S2_BASSMAN_OUT`: `J_SLOT2.7 → J_SEL.4`, straight 28.7 mm, suggested cut 41 mm.
- WJ3 / `S2_TWIN_OUT`: `J_SLOT2.5 → J_SEL.3`, straight 35.7 mm, suggested cut 48 mm.
The CSV describes 30 AWG PTFE insulated wire soldered directly to existing pads. These are **proposals only**, not fitted PCB link footprints, not copper routes, and not a production-ready solution. User explicitly rejects a build that requires guessing or improvising suggested links.
Next task: resolve all three nets in the native PCB itself. Preferred order: (a) route as valid F.Cu copper without violating spacing; if not feasible, (b) redesign/relocate the selector or use explicit, properly represented THT wire-link footprints/pads with exact BOM and assembly drawing, and user approval before finalizing. Do not silently add components or assume direct loose-wire soldering is acceptable.
After correction rerun KiCad DRC, net connectivity, single-sided validation and mechanical review. Required outcome: zero unconnected nets, or a formally approved and fully documented on-board jumper solution that is part of the PCB layout and BOM. Do not count a CSV-only proposal as closed.

### 2.4 Additional MAINBOARD release blockers
- Verify the balanced/unbalanced line harness and jack/switch contact tables; ensure line receiver pinout and grounding match actual hardware.
- Verify ±12 V and power/AGND routing and connector pin mapping against real purchased parts.
- Confirm input pad selection (+4 dBu / −10 dBV) header orientation and same-row jumper setting.
- Confirm all 805 16P connectors are actual matching mechanical parts; current board report marks daughtercard connector values as placeholders.
- Complete chassis mounting holes, panel harness interfaces, strain relief and cable clearance.
- Verify final outline fits 2U rack enclosure and card-bank positions; coordinate with CAB card only after dimensions are frozen.
- Audit component values, tolerance, voltage/power ratings, footprints and commercially orderable THT part numbers.
- Create/validate native schematic and ensure PCB netlist matches it.
- Then generate manufacturing/assembly outputs as one immutable release.

## 3. CAB-FENDER R0.7 — latest actual run failed; board not production-ready

### 3.1 Latest run #356
- Run ID: `48086119838`; workflow run #356.
- Source commit: `d1eed691dae9b18d4bea9ecdac24c9c8f2511dda`.
- Conclusion: **FAILURE**, updated 2026-12-08 15:00:27 UTC.
- Artifact ID: `16180656750`, downloaded and inspected locally as `cab-fender-run356.zip`.
- New worker order SHARED → TWIN → BASSMAN did execute. The earlier footprint-signature initialization defect was fixed; final verification passed with 112 footprints, 467 F.Cu track segments, and 0 vias.
- However, final KiCad DRC still found **9 violations** and **97 unconnected items**.
  - 8 copper-edge clearance reports are the eight intentional J1 edge fingers at the board edge. These require explicit mechanical rule verification and a narrowly scoped exception; do not globally relax edge clearance.
  - 1 dangling AGND track warning at approximately (37.5300, 18.0200), length 0.0842 mm; clean it up rather than hiding it.
- Freerouting domain diagnostics:
  - SHARED: 319 F.Cu tracks, 3 residual unrouted connections, 67 router violations.
  - TWIN: 402 F.Cu tracks, 44 residual unrouted connections, 158 router violations.
  - BASSMAN: 467 F.Cu tracks, 50 residual unrouted connections, 188 router violations.
- The combined board therefore remains severely unrouted, especially the Bassman and Twin filter networks. It is not suitable for printing, etching, ordering or assembly.

### 3.2 Placement geometry / congestion evidence
- Current CAB outline remains **58 × 175 mm**.
- Twin column occupies approximately x=2.5..25.0 mm; Bassman column x=33.0..55.5 mm; nominal central seam 8 mm.
- U3 DIP14 at the boundary is 9.78 mm wide and intrudes into the two columns with a 0.45 mm local clearance moat.
- The two narrow signal columns and long filter paths are highly congested. Merely increasing length may not address lateral routing bottlenecks. In the next conversation, evaluate measured alternatives: increase width, length, or both; reorganize placement; and compare against enclosure/card-bank/retainer constraints. Do not change the outline until the user approves the resulting mechanical impact, especially any required rearward shift of MAINBOARD in the rack.
- Do not reduce copper clearance/track widths or switch to two-sided copper to force completion. The user requires single-sided home thermotransfer, THT, no vias.

### 3.3 CAB next engineering actions
1. Inspect detailed same-run DRC open-pair clusters and Freerouting logs from artifact `16180656750`; map the densest congestion and failed nets to actual component groups.
2. Determine whether the next useful move is a wider card, longer card, combined dimension change, or different placement. Present the physical consequences before committing a changed outline.
3. Preserve separate Twin and Bassman circuits and their approved shared-net list (+12V, −12V, PWR_0V, AGND). No signal-net cross-coupling.
4. Re-run routing only after the geometry/placement strategy is improved; require 0 residual unconnected items and no unintended DRC findings.
5. Check J1 edge contacts against the actual 805 connector drawing/sample and define a dedicated mechanical exception if warranted.
6. Do not prepare a manufacturing pack while the current CAB routing is this incomplete.

## 4. Manufacturing package and delivery — explicitly deferred
- User does not want provisional downloads. Do not provide current candidate board files as if they were ready.
- No email was sent. If the user later explicitly asks for email delivery, ask for/confirm the destination address before sending; otherwise provide a single ZIP download link after release is genuinely complete.
- Once MAINBOARD and CAB are production-ready, create one versioned package with native editable sources, mirrored 1:1 copper PDFs, placement/assembly PDFs, schematic PDFs, full BOM, manufacturing outputs, DRC and assembly/release notes. All files must be generated from the same frozen revision and cross-checked.

## 5. Exact instruction for the next conversation
Resume from **RESTORE MASTER R3.82** in repository `miloszcichecki/Cucumber---peeling`, branch `cab-fender-twin-bassman`, HEAD `d1eed691dae9b18d4bea9ecdac24c9c8f2511dda`.
Start by completing MAINBOARD R0.2, not by sending interim files:
- eliminate the three selector opens by integrating the solution into the PCB layout and BOM;
- replace placeholder connector/mechanical assumptions with verified real part geometry and pin mapping;
- finish electrical, chassis and single-sided validation;
- create native schematic, BOM, mirrored 1:1 copper PDF, assembly/layout PDF, DRC and production outputs only after all checks pass.
Then return to CAB-FENDER: inspect run #356, redesign the congested placement/card dimensions as needed, and only then reroute.
User requires concrete progress and accurate status; never claim background work is happening after the conversation ends.

---

## Historical R3.81 record (preserved verbatim below)

# RESTORE MASTER R3.81 — 2026-12-08 14:50 CET
## Authoritative current state — MAINBOARD R0.2 routed; CAB-FENDER routing retry pending

**Repository:** `miloszcichecki/Cucumber---peeling`
**Branch:** `cab-fender-twin-bassman`
**Branch HEAD at this checkpoint:** `c15a637e6e67b9533be7742c0dde183c7059e584`
**Capture:** 2026-12-08 14:50 UTC
**Status:** MAINBOARD R0.2 has passed KiCad DRC and F.Cu-only validation with three documented insulated THT jumper proposals. It is not yet a fabrication release. CAB-FENDER remains incomplete and its next routing retry is queued/in progress.

> This top section is the current authoritative status and supersedes older run metrics in the historical R3.80 body below. R3.80 remains preserved after this section as the previous engineering record. Do not treat either board as fabrication-ready solely because a workflow succeeded.

## 1. MAINBOARD R0.2 — latest verified result

### 1.1 Architecture confirmed and corrected in documentation
The implemented MAINBOARD R0.2 has two physically separate inputs and two independent conditioning paths:
- Instrument: J_INST_IN → 1 MΩ input reference R1 → U6 TLE2071AIP DIP-8 unity-gain high-impedance buffer → INST_OUT.
- Line: J_LINE_IN HOT/COLD → matched 4.7 µF / 100 V THT film DC-blocking capacitors C5/C6 → matched 1 MΩ bias resistors R2/R3 → paired +4 dBu / −10 dBV attenuation branches R4–R7 and JP_PAD → U7 INA2134PA channel A differential receiver/desymmetrizer → LINE_OUT.
- J_MODE is the external mechanical SPDT selector: INST_OUT / LINE_OUT → MODE_SELECTED.
- U7 channel B buffers MODE_SELECTED to CAB_INPUT.
- CAB_INPUT feeds all eight CAB module inputs in parallel. The 1P8T selector remains output-only.
- CAB_SELECTED leaves MAINBOARD through J_MIC_IN to the separate MIC card; MIC_OUT returns through J_MIC_OUT to system OUTPUT.
- The old one-shared-jack text in MAINBOARD_SIGNAL_CHAIN_AND_CONNECTOR_DECISION_R0.2_2026-12-08.md was stale. It has been corrected in commit `2e7ebd40af0096b11f4caf66a53850524c1bc5d9`. The two-input architecture is also explicitly recorded in the historical R3.80 section below.

### 1.2 Routing and DRC evidence
- Workflow: MAINBOARD build #14, run ID `48084620368`.
- Source commit: `d35aa40f77f3bf87077cb2b04222d90f438ed9bd`.
- Workflow conclusion: SUCCESS.
- Artifact ID: `16178187379`, file `mainboard-dual-input-r02`.
- Generated board was committed by the workflow; generated-file commit: `c15a637e6e67b9533be7742c0dde183c7059e584`.
- 38 footprints.
- 483 F.Cu track segments imported.
- 0 vias; 0 non-F.Cu tracks/zones.
- KiCad DRC: **0 violations**.
- 3 unconnected output-selector connections remain; the same-run jumper parser produced exactly 3 valid proposals and 0 unresolved pairs.
- Single-sided board validation and card-edge mating validation passed as part of the successful workflow.
- Freerouting reached 0 router violations; remaining 3 opens were the three slot-output-to-1P8T selector connections listed below.

### 1.3 Exact MAINBOARD jumper schedule — proposals only
1. WJ1, S1_TWIN_OUT: J_SLOT1.5 → J_SEL.1, straight 45.1 mm, cut length 58 mm.
2. WJ2, S2_BASSMAN_OUT: J_SLOT2.7 → J_SEL.4, straight 28.7 mm, cut length 41 mm.
3. WJ3, S2_TWIN_OUT: J_SLOT2.5 → J_SEL.3, straight 35.7 mm, cut length 48 mm.

Wire specification in the generated schedule: 30 AWG PTFE insulated wire, soldered directly to existing THT pads, insulated above F.Cu. These are not installed copper. Install and continuity-test all three before electrical sign-off. The three opens are output-selector throws only; no input, line receiver, source selector, CAB fanout, power bus or MIC harness opens remain in the DRC report.

### 1.4 Files and links in repository
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.2.kicad_pcb` — generated native KiCad board, committed at `c15a637e6e67b9533be7742c0dde183c7059e584`.
- `cabinet-simulators/pcb/MAINBOARD_WIRE_JUMPER_SCHEDULE_R0.2.csv` — exact three-link schedule.
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_DRC_R0.2.txt` — same-run DRC, 0 violations / 3 unconnected.
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.2.txt` — placement and routing report.
- Routing script `route_mainboard_known_nets_r02.py` was changed in commit `d35aa40f77f3bf87077cb2b04222d90f438ed9bd` to retain only short local feedback/bypass links and leave long input/selector/AGND/power routes to F.Cu Freerouting. This eliminated the prior hand-drawn crossings and shorts.
- The branch now contains the generated KiCad candidate and diagnostics from the successful workflow.

### 1.5 MAINBOARD remaining release gates
- Install the three documented insulated THT links and verify continuity/resistance.
- Confirm actual panel jack/switch contact tables and balanced/unbalanced line harness wiring.
- Verify +4 dBu and −10 dBV line-pad headroom, noise and level matching against the real input range; values are present in the candidate manifest but require electrical sign-off.
- Verify all real 805 connector geometry/contact numbering, board thickness, insertion depth, retaining clearance and chassis mounting dimensions.
- Confirm THT part availability, connector current ratings, wire gauge and physical assembly clearances.
- No fabrication/thermotransfer release until these checks are complete.

## 2. CAB-FENDER — latest measured failure and current retry

### 2.1 Run #353 actual result
- Run ID `48081942261`, workflow run #353, source commit `266f130460d3c384b9b06691eefd805b9b06be32`.
- Conclusion: FAILURE. Artifact ID `16178751108`, downloaded and inspected.
- TWIN: selected 30/64 nets; 18 residual unrouted connections; 70 router violations.
- BASSMAN: selected 30/64 nets; 27 residual unrouted connections; 148 router violations.
- SHARED: selected 4/64 nets; 35 residual unrouted connections; 218 router violations.
- Final KiCad DRC: 11 violations and 79 unconnected pads/items.
- Of the 11 violations, 8 are the intentional J1 edge-finger copper-to-Edge.Cuts contacts at y=175 mm; 3 are dangling-track warnings that still require cleanup.
- 79 open pairs remain. The board is not routed to completion and is not fabrication-ready.
- The isolated workers did execute all three domains; this run no longer failed on the previous footprint-signature/rollback bug. The failure is now actual routing incompleteness.

### 2.2 CAB-FENDER routing changes already committed for the next retry
- Worker commit `3c90aad74f8b2d73cbf0e56d4b5f1abacceb4dee` changes the domain routing order to SHARED → TWIN → BASSMAN, increases Freerouting maximum passes from 40 to 80, stagnation pass limit from 8 to 20, and worker timeout from 600 to 900 seconds.
- Orchestrator commit `c8f5f8fb3adfffb420347c7a93b1aa9d604946ec` changes the orchestration order to SHARED → TWIN → BASSMAN and per-domain timeout to 1020 seconds.
- Reason: run #353 left most shared rail/AGND connections open when those nets were routed last after the signal domains. The next run routes power/reference trunks first, then routes the independent Twin and Bassman signal networks around them.
- No circuit topology, component values, net names, placement, footprint or approved manufacturing constraints were changed by this routing-algorithm revision.

### 2.3 Current CAB Actions runs
- Run #354 ID `48085361716`, source worker commit `3c90aad74f8b2d73cbf0e56d4b5f1abacceb4dee`, was still IN_PROGRESS/queued at capture.
- Run #355 ID `48085369187`, source orchestrator commit `c8f5f8fb3adfffb420347c7a93b1aa9d604946ec`, was PENDING at capture. This is the intended run with both the new worker parameters and shared-first domain order.
- The branch HEAD had subsequently advanced to `c15a637e6e67b9533be7742c0dde183c7059e584` due to the successful MAINBOARD generated-file commit. CAB source files were unchanged by that generated-file commit.
- Do not report CAB routing progress until the actual artifact for the run using both changes is inspected. Require 3/3 domain passes, final footprint signature verification, F.Cu-only/no-via validation, and KiCad DRC.

### 2.4 CAB next steps
1. Inspect run #355 and its artifact when complete; confirm the SHARED-first order is in the combined log.
2. Compare TWIN/BASSMAN/SHARED residual unrouted counts and DRC against run #353.
3. If residuals remain, use exact same-run DRC open-pair and Freerouting logs to improve placement/routing. Do not silently relax the home-etch track/clearance rules or introduce B.Cu/vias.
4. Remove or complete the three dangling stubs; do not hide them with DRC exclusions.
5. Keep the eight J1 edge-finger findings as a narrowly scoped, independently verified mechanical exception only. Do not globally relax board-edge clearance.
6. No manufacturing release until there are 0 unconnected items (or individually justified, directly solderable insulated THT jumpers approved for the actual assembly) and no unintended DRC findings.

## 3. Global project constraints still in force
- CAB-FENDER is the active speaker-response card: Twin Reverb 2×12 Jensen C12N and Tweed Bassman 5F6-A 4×10 Jensen P10R, two electrically separate signal modules on one card.
- Microphone and axis/position shaping remain outside the CAB card, on the separate MIC card.
- THT parts and socketed DIP ICs/adapters only; no bare SMD.
- Single-sided F.Cu only; no vias or B.Cu copper.
- Rails +12 V / PWR_0V / −12 V; AGND remains a separate audio reference conductor.
- HONGQIWEI 805 16P connector remains a provisional mechanical candidate until sample/drawing verification.
- MIC/SM57 work remains deferred until CAB-FENDER and MAINBOARD are genuinely complete.
- Save another complete restore record after the next meaningful CAB run or within the next 15 minutes of active work.

---

## Historical R3.80 engineering record (preserved verbatim below)

# RESTORE MASTER R3.80 — 2026-12-08 14:05 CET
## Canonical complete resumption record — MAINBOARD 1 + CAB-FENDER

**Repository:** `miloszcichecki/Cucumber---peeling`
**Active CAB/PCB branch:** `cab-fender-twin-bassman`
**CAB branch HEAD verified at capture:** `79e2a97d1396d1f36d6deb650dc1824b493cec4f`
**Parent of generated-placement commit:** `f3a972c29500869127a036c8c74c717dd0e18c6d`
**Latest active workflows:** CAB-FENDER run `48073304106`, job `147501781941` (active, tolerant signature check and edge-finger DRC gate); MAINBOARD run `48074815676`, job `147507063640` (active, x=45 mm AGND corridor, direct U7.8 AGND tie, orphan-stub cleanup, 900 s router). Earlier runs and artifacts are detailed in sections 11–13.
**Separate Mainboard project branch:** `work/cab-mainboard1-inputs-panel-harness-r3.53`, HEAD `d5c5fb6ae6d5a5f4914f413638d7b9b8003c2f0e`.
**Capture date/time:** 2026-12-08 14:05 CET.
**Status:** engineering continuation record; neither PCB is released for fabrication.

This record is the first-stop state for resumption. It supersedes earlier status claims where the same measured item is newer. Do not treat a successful CI job as proof that either board is fabrication-ready. Do not delete earlier restore points yet: this record has not yet been followed by a fully validated successor.

---

# 1. User's active priorities and binding manufacturing constraints

1. Finish the CAB-FENDER speaker-response card: two separate speaker/cabinet circuits on one PCB:
   - Fender Twin Reverb 2×12 Jensen C12N.
   - Tweed Bassman 5F6-A 4×10 Jensen P10R.
2. Redesign MAINBOARD 1 input section to the latest approved topology below, then finish the board and its interfaces.
3. SM57/MIC work is deferred until MAINBOARD 1 and CAB-FENDER are genuinely complete.
4. Save a new, complete canonical restore document every 15 minutes of active work. A point must identify actual current source files, exact commits/branches, all design decisions, completed/uncompleted work, measured DRC/unconnected counts, CI run IDs, known defects, and next actions. Do not create a short summary in place of a complete state record.
5. Keep all source and generated artifacts in the repository. Never claim background work is continuing after the conversation ends.

Manufacturing constraints:
- THT parts and socketed DIP ICs or suitable THT adapters; user does not solder SMD.
- Single-sided home thermotransfer copper: F.Cu only; no vias, no B.Cu tracks or zones.
- F.SilkS is deliberately blank; assembly information belongs on F.Fab.
- Use real commercially obtainable parts and practical footprints. No dummy test components or undocumented electrical substitutions.
- Rails: +12 V / PWR_0V / −12 V; AGND remains a separate audio reference conductor.
- HONGQIWEI 805 16P socket candidate, 3.96 mm pitch, accepted for development, but exact contact numbering, spring-row mapping, PCB thickness, edge pad geometry, insertion depth, and retainer fit still require sample/drawing verification.
- CAB-FENDER active outline: 58 × 175 mm. Keep Twin and Bassman electrically independent. Shared nets only: +12V, −12V, PWR_0V, AGND.
- Maintain common daughtercard insertion datum and top-retainer/front-panel clearance rules documented in the PCB folder.

# 2. CURRENT APPROVED MAINBOARD 1 SIGNAL ARCHITECTURE — supersedes older R0.2 single-jack decision

The user's latest explicit decision in the 2026-12-08 conversation supersedes the earlier one-jack GUITAR/LINE SPDT architecture described in the historical R3.77 text below.

## 2.1 Two independent physical inputs; jack selection remains mechanical and upstream
- MAINBOARD receives two independent conditioned input paths: (1) Instrument input; (2) Line input, balanced or unbalanced.
- Front/rear jack selection is done by mechanical panel switches before the corresponding MAINBOARD input harness. Do not duplicate front/rear jack selection electronically on MAINBOARD.
- Do not combine instrument and line inputs into one unconditioned signal before their separate input-conditioning stages.
- After both paths are conditioned, a mechanical mode selector chooses which one feeds the CAB-card input fanout.

## 2.2 Instrument path
- J_INST_IN is a separate 2-pin input: pin 1 INST_IN, pin 2 AGND.
- R1 = 1 MΩ input reference/load from INST_IN to AGND.
- U6 = TLE2071AIP in DIP-8 socket; configured as unity-gain high-impedance buffer, input at pin 3, feedback/output net INST_OUT at pins 2/6, rails pins 7=+12V and 4=−12V.
- Instrument path output is INST_OUT. No passive LINE pad is inserted into the instrument path.

## 2.3 Balanced/unbalanced line path
- J_LINE_IN is separate from J_INST_IN; pin 1 LINE_HOT, pin 2 LINE_COLD.
- Balanced XLR-derived signal arrives as HOT/COLD pair. An unbalanced source must be wired so COLD is referenced to AGND at the panel jack/harness; verify actual jack switching/contact table and front/rear mechanical selector wiring before final harness pinout.
- C5 and C6 are matched 4.7 µF / 100 V THT film DC-block capacitors in the HOT and COLD legs.
- R2 and R3 are 1 MΩ THT bias/reference resistors from the post-capacitor HOT_AC and COLD_AC legs to AGND.
- R4–R7 implement matched HOT/COLD passive attenuation choices; JP_PAD is a 2×3 THT header selecting the matched pair on both legs. Current labels distinguish professional and consumer line standards (+4 dBu / −10 dBV), but final resistor calculation, maximum input level, clipping margin and noise/headroom verification remain a required electrical sign-off. Do not treat resistor values as finally approved solely because the candidate manifest contains them.
- R8 links the selected differential pad outputs to INA2134PA U7 channel A.
- U7 channel A: pin 2 = LINE_COLD_PAD, pin 3 = LINE_HOT_PAD, pin 14 = AGND reference, pin 12 Sense A tied to pin 13 Out A. LINE_OUT is the conditioned balanced-line output.
- U7 = INA2134PA, DIP-14 socket. Rails: pin 11 +12V, pin 4 −12V. Manufacturer pin map verified against TI datasheet: pins 2/3 are A differential inputs, 12/13 are A sense/output, 14 Ref A; pins 5/6 are B inputs, 8 Ref B, 9 Out B, 10 Sense B.

## 2.4 Conditioned-path selector and CAB input distribution
- J_MODE is the mechanical instrument/line selector harness: pin 1 INST_OUT, pin 3 LINE_OUT, pin 2 MODE_SELECTED (common).
- U7 channel B buffers MODE_SELECTED to CAB_INPUT: pin 5 receives MODE_SELECTED, pin 6 is AGND reference leg, pin 8 Ref B is AGND, pin 10 Sense B tied to pin 9 Out B; CAB_INPUT is the buffered output.
- CAB_INPUT fans out to both module inputs on each of four 805 slots: eight CAB module inputs total. All eight receive the same selected and buffered input. Twin/Bassman filter networks remain separate on their daughtercards.
- Do not put the 1P8T CAB output selector before the cards. It remains output-only.

## 2.5 CAB output selection, MIC return and system output
- J_SEL is a mechanical 1P8T output selector harness. Its eight throws are the eight distinct Twin/Bassman card outputs; pin 9 is common CAB_SELECTED.
- CAB_SELECTED goes directly to J_MIC_IN pin 1; J_MIC_IN pin 2 is AGND. It leaves MAINBOARD for the separate MIC card and does not return to MAINBOARD.
- J_MIC_OUT is separate: pin 1 OUTPUT, pin 2 AGND. It receives the MIC card's processed output.
- J_OUTPUT panel output harness is pin 1 OUTPUT, pin 2 AGND. J_MIC_OUT and J_OUTPUT share OUTPUT.
- No extra MAINBOARD post-selector output buffer is specified; MIC card is expected to provide a low-impedance output driver unless measured cable/load requirements justify a change.

## 2.6 Power and mechanical interfaces
- J_PWR is 3-position THT screw terminal: +12V, PWR_0V, −12V.
- J_PWR_OUT is a second parallel 3-position power connector, same pin order, for onward card-bank distribution.
- AGND is a distinct audio reference and must not be substituted for PWR_0V.
- Front/rear input jack selection is external mechanical switching before the MAINBOARD harnesses.
- HONGQIWEI 805 16P socket candidate, 3.96 mm pitch, remains provisional until exact pin numbering, spring-row mapping, pad/contact geometry, insertion depth, board thickness and retainer fit are confirmed from a physical sample/drawing.

# 3. CURRENT MAINBOARD 1 IMPLEMENTATION STATE — R0.2

## 3.1 Source files on cab-fender-twin-bassman
- cabinet-simulators/pcb/MAINBOARD_PAD_NETLIST_R0.2.csv — 158 pad/net rows; current two-input manifest.
- cabinet-simulators/pcb/generate_mainboard_placement_r02.py — 140 × 170 mm candidate placement; 38 footprints.
- cabinet-simulators/pcb/validate_mainboard_pad_netlist_r02.py — independent topology/pad map assertions.
- cabinet-simulators/pcb/route_mainboard_known_nets_r02.py — local feedback, differential input, output and reference links.
- cabinet-simulators/pcb/route_mainboard_slot_distribution_r02.py — four shared slot buses.
- cabinet-simulators/pcb/route_mainboard_freerouting_r02.py — F.Cu-only Freerouting pass; timeout now 900 s; post-import SWIG-safe track snapshot.
- cabinet-simulators/pcb/generate_mainboard_wire_jumper_schedule_r02.py — DRC-derived jumper proposals; parser ignores non-coordinate “Local override; error” lines and reads the two coordinate-bearing item lines.
- cabinet-simulators/pcb/validate_mainboard_drc_r02.py — strict DRC/open-item gate.
- cabinet-simulators/pcb/validate_card_edge_mating_r02.py and validate_single_sided_boards.py.
- Footprints added for 1×3 selector header, 2×3 pad-selection header and 4.7 µF/100 V THT film capacitors.
- Active workflow: .github/workflows/mainboard-kicad.yml. Duplicate placement-only workflow .github/workflows/mainboard-r02.yml has been deleted. Mainboard concurrency is configured to cancel stale builds when a newer source revision is pushed.

## 3.2 Latest measured candidate before the longer router retry
Run 48070137173, job 147490468010, source 86420ed79747136cc303a73c5297b21310bad0ff, artifact 16172522553, conclusion FAILURE because Freerouting timed out after 300 s. The actual generated board and route diagnostics were downloaded and inspected:
- 38 footprints; manifest 158 rows; 29 nets.
- 19 local F.Cu links.
- 69 F.Cu slot-bus tracks (+12V, −12V, PWR_0V, AGND).
- 88 total F.Cu track segments before Freerouting; 0 vias.
- Freerouting reached 7 autorouter passes before 300 s timeout; at the last logged state, 11 connections remained unrouted and 2 router violations remained. No SES was imported; original 88-track board retained.
- Earlier first MAINBOARD R0.2 placement-only test 48069532077 failed immediately because the validator looked for the CSV relative to the wrong working directory. Validator was corrected to resolve its default manifest path relative to __file__; the active full workflow passes an explicit manifest path as well.
- A 900 s Freerouting timeout was committed. Post-import track counting was also rewritten to snapshot the SWIG collection once, remove degenerate segments from that snapshot, and avoid re-querying GetTracks after removals.

## 3.3 Current active MAINBOARD run
- Run 48071647093, workflow “MAINBOARD KiCad dual-input R0.2 build”, source commit bff9eb34a0c82a4d41f3f6e7b8b531dd5cb8b046, status IN_PROGRESS at capture.
- It includes the 900 s router timeout, the post-import SWIG-safe snapshot change, the corrected jumper parser, and cancellation of stale runs.
- Do not report a successful route until the job finishes, SES is imported, DRC and single-sided gates run, and the same-run artifact is inspected.

## 3.4 Electrical/mechanical sign-off still open
- Verify TLE2071AIP and INA2134PA pin mapping against manufacturer datasheets and the actual socket orientation.
- Verify INA2134PA channel A and B behavior and reference connections in the complete schematic; the pin map is now manufacturer-checked but board connectivity and electrical performance remain to be tested.
- Confirm the balanced/unbalanced line jack wiring, cold-leg grounding for unbalanced TS sources, and the front/rear mechanical switch contact tables.
- Verify both attenuation settings with +4 dBu and −10 dBV nominal levels, maximum expected input, ±12 V headroom, clipping margin, noise, and CMRR.
- Confirm the 4.7 µF film capacitor's exact purchasable part, body dimensions and 20 mm lead pitch.
- Verify all 805 slot pin numbers, pad pitch, footprint and mechanical insertion geometry with the actual Hongqiwei connector sample.
- Confirm chassis mounting holes, panel harness connectors and actual enclosure clearances.
- No Gerbers or home-transfer fabrication release until 0 unintended DRC violations, 0 unconnected items (or individually justified and documented insulated THT jumpers), no vias/B.Cu, and electrical/mechanical review are complete.

# 4. CAB-FENDER speaker-response card — exact state

Electrical source and design:
- 112 component references in `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`.
- Five TLE2074AIN DIP14 packages, socketed THT.
- Twin and Bassman independent audio signal networks.
- Shared nets only +12V, −12V, PWR_0V, AGND.
- U3 is one physical DIP14 package containing separate Twin/Bassman amplifier sections; it is a package boundary, not a shared signal stage.
- R68 is the single 0 Ω THT star link between PWR_0V and AGND.
- 10 local 100 nF rail bypass capacitors and two 10 µF bulk capacitors.
- Current card outline 58 × 175 mm, two-column Twin/Bassman placement, common edge datum, 5 mm top-retainer clearance standard.
- CAB filtering includes speaker + cabinet only. Microphone/axis/position shaping stays on MIC card.

Current native files:
- `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv`
- `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`
- `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`
- `CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt`
- `CAB_FENDER_CARD_R07_PLACEMENT_DRC_R0.1.txt`
- `generate_cab_fender_partitioned_candidate.py`
- `route_cab_fender_local_links.py`
- `route_cab_fender_freerouting.py`
- `import_cab_fender_ses_worker.py`
- `CAB_FENDER_PARTITIONED_ROUTING_PLAN_R0.1.md`
- `CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md`
- `validate_cab_fender_module_partition.py`
- `validate_cab_fender_physical_netlist.py`
- `validate_single_sided_boards.py`
- `validate_card_edge_mating.py`.

## 4.1 Run #325 evidence
Run #325 ID `48045899910`, source `f3a972c29500869127a036c8c74c717dd0e18c6d`, completed SUCCESS. Generated placement commit is `99684c96590b910065f65169845b1fd1b782c3f4`. Artifact ID `16159249948`; archive digest `sha256:b86c740739fc2f74aeb3579b8a2ae3e3d5a2e21ba2f93e26a1cb6fa0c6cf6221`.

Measured result in run #325:
- 112/112 component references placed.
- CAB-FENDER DRC: 8 copper-to-board-edge violations at the eight J1 edge fingers, because the current pads terminate at y=172.25 mm with 0.000 mm clearance to Edge.Cuts while board rule requires 0.5 mm.
- CAB-FENDER DRC: 133 unconnected pads/items (KiCad report says 133 unconnected pads; do not translate this into a number of independent nets).
- No vias; F.Cu-only validation passes.
- The eight edge errors are not waived. Exact edge finger length/width, mask opening, board datum, bevel, plating, insertion depth and spring engagement must be checked against the purchased 805 socket/sample.
- Board is NOT routed to completion and NOT fabrication-ready.

## 4.2 Exact Freerouting/SES failure in #325
The artifact's `CAB_FENDER_CARD_R07_FREEROUTING_LOG_R0.1.txt` and placement report establish:
- TWIN domain selected 30 of 64 nets.
- Freerouting ran 216.8 s, CLI exit 0.
- Router started with 53 unrouted items; after many retries it still had 16 unrouted items and 71 pre-existing fixed trace/via clearance violations in the DSN.
- The TWIN SES was imported by the fresh-process worker; worker logged `SES_IMPORT_PASS domain=TWIN; saved board; rollback backup retained for parent verification`.
- The parent router then failed before BASSMAN: `Could not reload a valid KiCad board before BASSMAN`.
- Placement report explicitly says: `NO PARTITIONED ROUTE IMPORTED; original F.Cu board retained. Reason: Could not reload a valid KiCad board before BASSMAN`.
- Thus BASSMAN and SHARED domains did not run/import. TWIN import was not preserved in the final board because the workflow rollback/final board retained the original F.Cu source after the failure.
- This is not a generic Freerouting timeout and not merely an unconnected-pad problem. The immediate orchestration defect is the parent-process KiCad board reload after the TWIN worker save. The route script must isolate board loading/import/verification for each domain in a separate fresh process or otherwise remove the failing parent SWIG reload step, while retaining strict verification and rollback.
- Freerouting DSN also reports 71 pre-existing fixed trace/via clearance conflicts in the loaded design. These must be traced to source local copper/placement geometry; do not suppress them or treat them as new DRC violations.
- Run #325's overall green CI status is only a successful workflow job; it is NOT a successful complete CAB route.

The exact DRC edge errors are J1 pads 1–8 (+12V, −12V, PWR_0V, IN_TWIN, TW_JACK, IN_BASS, BASS_JACK, AGND) at y=172.25 mm adjacent to Edge.Cuts y=175 mm.

## 4.3 Immediate CAB-FENDER next steps
1. Inspect and repair the route orchestration. Best candidate: a fresh subprocess owns the whole domain transaction (load board from disk, export domain DSN, route, import SES, verify, save, report); parent process must not retain/use a SWIG BOARD object across worker imports. Alternatively, each domain worker should reload/verify in its own new process and parent should validate via a separate subprocess. Preserve backup/rollback and footprint signature checks.
2. Make the workflow fail (non-zero) if fewer than 3/3 domains were imported or if any selected domain was skipped. Current #325 green run concealed the failed route.
3. Do not treat 71 DSN fixed-clearance conflicts as acceptable; inspect the 38 direct links plus eleven local escapes created by `route_cab_fender_local_links.py`. The eleven detours and long rails/AGND trunks remain open per the report.
4. Only then route TWIN, BASSMAN and SHARED sequentially with F.Cu only and no vias.
5. Run KiCad DRC; close all unconnected pads or explicitly justify truly unused pads in writing. Resolve eight J1 edge findings only after mechanical connector verification.
6. Produce 1:1 fabrication plots/drills only after electrical, DRC, mechanical, single-sided and assembly checks pass.

# 5. Workflow and reproducibility

Workflow: `.github/workflows/cab-fender-kicad.yml`.
Pinned environment in run #325: official KiCad 9.0.9 and Freerouting CLI 2.6.0.
The workflow:
- validates physical CAB manifest and Twin/Bassman partition;
- generates CAB and MAINBOARD placement;
- routes known/local copper and Freerouting;
- runs single-sided checks and KiCad DRC;
- generates same-run MAINBOARD jumper schedule;
- uploads KiCad placement and diagnostics artifact;
- commits generated placement sources.

Critical workflow defect: it did not fail when CAB partitioned routing imported fewer than all three domains. Correct this release gate so a green workflow cannot mask incomplete routing. A successful placement/CI job is not a board release.

# 6. Files and evidence map

CAB/PCB branch: `cab-fender-twin-bassman`
- Current branch head: `99684c96590b910065f65169845b1fd1b782c3f4`
- Latest architecture decision: `cabinet-simulators/pcb/MAINBOARD_SIGNAL_CHAIN_AND_CONNECTOR_DECISION_R0.2_2026-12-08.md`
- Latest restore baseline before this capture: `cabinet-simulators/pcb/RESTORE_MASTER_R3.73_2026-12-08.md` (stale run metrics; use this R3.74 record for current run #325 metrics).
- Current full history ledger: `cabinet-simulators/RESTORE_POINT/RESTORE_POINT.md`
- CAB source/manifest and scripts: `cabinet-simulators/pcb/`
- CAB electrical source/validation: `cabinet-simulators/` and `device-validation/`
- Connector and mechanics evidence: `cabinet-simulators/pcb/HONGQIWEI_805_*`, `COMMON_DAUGHTERCARD_EDGE_DATUM_AND_RETENTION_STANDARD_R0.1.md`, `DAUGHTERCARD_FRONT_PANEL_CLEARANCE_AND_ENVELOPE_R0.1.md`.

Separate mainboard branch:
- `work/cab-mainboard1-inputs-panel-harness-r3.53`
- HEAD `d5c5fb6ae6d5a5f4914f413638d7b9b8003c2f0e`
- Canonical architecture file `projects/cab-mic-rack-2u/CAB_MIC_RACK_CANONICAL_DECISIONS_R3.53.md` (older/conflicting input topology; do not override newer R0.2).

# 7. Explicit non-claims at R3.74

- MAINBOARD 1 is NOT fabrication-ready. Input-section R0.2 hardware/netlist/generator update is not yet implemented; its current run #325 has one unconnected item and provisional connector footprints.
- CAB-FENDER is NOT fabrication-ready. Latest report: 133 unconnected DRC items, 8 edge-clearance errors, TWIN domain import attempted but final original board retained, BASSMAN/SHARED not reached.
- No Gerber/Excellon manufacturing package is approved.
- No physical 805 edge-contact fit test is complete.
- No final GUITAR/LINE attenuation values are approved.
- No hardware measurements or system grounding sign-off are complete.
- SM57/MIC work remains deferred.
- Do not delete historical restore points until a later full snapshot is committed and independently checked.

# 8. Resume sequence

1. Start from this document and exact CAB branch head `99684c96590b910065f65169845b1fd1b782c3f4`.
2. Fix CAB routing process isolation and CI success criteria first; validate 3/3 domains with same-run logs.
3. Correct CAB local geometry/71 DSN conflicts; route Twin, Bassman, shared rails and reference.
4. Update MAINBOARD netlist/generator/validator to R0.2 input, MIC I/O and power distribution architecture; calculate but do not guess LINE pad values.
5. Run complete same-revision validation on both boards; inspect exact open pads and physical footprint mappings.
6. Produce fabrication plots only after all release gates are satisfied.
7. Write a new complete restore document every 15 minutes of active work, recording the exact new commits and run results.

---
End of R3.74 canonical restore record.


# 9. R3.76 work performed after R3.75 (2026-12-08 14:21 CET)

## 9.1 Mainboard implementation files prepared (not yet executed in CI)
New source files staged for commit:
- `generate_mainboard_placement_r02.py`: new KiCad placement generator reads the full 158-row `MAINBOARD_PAD_NETLIST_R0.2.csv`; uses 140 x 170 mm outline, four 805 slots, two independent inputs, instrument buffer U6, line receiver/buffer U7, line pad/coupling components, selector and MIC/power harnesses.
- `route_mainboard_known_nets_r02.py`: only direct functional feedback and local rail-bypass links; no dummy anchors.
- `route_mainboard_slot_distribution_r02.py`: adapted copy of previous slot power bus script, requires geometry review before execution.
- `route_mainboard_freerouting_r02.py`: adapted copy of the previous F.Cu-only autorouter script; requires geometry review and successful placement before execution.
- `generate_mainboard_wire_jumper_schedule_r02.py`: adapted same-run jumper report generator.
- `validate_mainboard_drc_r02.py`: proposed DRC/jumper gate; its parser has not yet been exercised against a new KiCad 9 report.
- New THT footprint files: 1x3 selector header, 2x3 pad-selection header, 20 mm-pitch 4.7uF/100V film capacitor.
- New independent workflow `.github/workflows/mainboard-r02.yml` to validate and generate MAINBOARD R0.2 placement only; does not invoke CAB-FENDER routing.

## 9.2 Critical status — do not mistake source preparation for a completed PCB
These files have not yet been run in GitHub Actions at the time of this record. No R0.2 KiCad board, DRC, routed board, or fabrication files are verified yet. The workflow currently runs manifest validation, generation, KiCad DRC and single-sided validation only. The first run must be treated as a placement/footprint integration test.

Specific checks still required before trusting the generator:
- Validate all footprint IDs against the KiCad 9 container libraries and local custom library.
- Check every manifest reference and pad count against the actual placed footprint pad count; the current generator can otherwise leave unmapped pads if a footprint's numbering differs.
- Verify rotated 805 pad coordinates against the existing insertion datum. Do not reuse the R0.1 bus route coordinates unless all four socket pad positions are confirmed from the generated board.
- Verify U6/U7 pin mapping against manufacturer datasheets and the manifest, including INA2134PA DIP-14 numbering and TLE2071AIP DIP-8 numbering.
- Confirm component body clearances and line-input symmetry; current coordinate layout is a candidate placement only.
- Check whether C5/C6 are positioned to maintain matched balanced paths and adequate mechanical clearance.
- No mainboard autorouting has been executed.

## 9.3 CAB-FENDER remains the top completion blocker
Latest R3.75 measured state remains unchanged until a new successful CAB route run exists:
- 112 component references placed.
- 8 edge-clearance violations at J1 contact pads.
- 130 unconnected pads/items.
- Freerouting partition orchestration previously failed before BASSMAN/SHARED; no completed 3/3 route.
- 71 pre-existing DSN clearance conflicts.
- Do not claim completion or issue Gerbers.

## 9.4 Work discipline for next session
1. Commit the prepared source and footprint files atomically, then run only the independent MAINBOARD placement workflow.
2. Inspect its actual KiCad DRC and artifact before changing routes.
3. Correct placement and all pad-map/footprint mismatches before autorouting.
4. In parallel, fix CAB-FENDER route isolation and routing gates without rerunning MAINBOARD workflow.
5. Produce a new complete canonical restore record every 15 minutes of active work, containing full project state, source file inventory, exact branch head, run IDs/conclusions, DRC metrics and next actions.
6. No manufacturing outputs until board-specific electrical, mechanical, DRC and single-sided gates pass.

---
End of R3.77 historical canonical restore record.


# 10. Verified findings after R3.76 — 2026-12-08 14:28 CET

## 10.1 MAINBOARD R0.2 actual workflow result recovered from artifact
Workflow run: MAINBOARD build #2, run ID `48062761311`, job ID `147464825592`, source commit `46842f9eadc5f99b0c3d0fb94df13534e7a4a06b`, conclusion FAILURE. Artifact ID `16169066124`; ZIP was downloaded and inspected in the working container.

This is a material update to the earlier R3.75 status: MAINBOARD R0.2 was actually generated, locally linked, slot-bus routed and Freerouted in this run.
- 38 footprint references placed.
- 1,126 F.Cu track segments imported.
- 0 vias.
- 2 DRC violations.
- 9 unconnected pad/item pairs.
- 0 footprint errors.
- Jumper CSV has 0 proposals and 9 unresolved pairs. The parser failed to interpret KiCad 9's two-item DRC blocks ("Pair N does not contain two items"); do not accept this as a completed jumper schedule.
- Workflow failed at the DRC gate, as intended. No manufacturing release.

Exact DRC violations:
1. `tracks_crossing`: CAB_SELECTED track near (100.0000,80.1600 mm) crosses the long AGND track whose reported point is (108.0000,34.0000 mm), length 87.4000 mm.
2. `solder_mask_bridge`: AGND track near (108.0000,34.0000 mm) bridges the mask aperture of TP6 pad 1 [CAB_SELECTED] near (108.0000,80.0000 mm).

Exact nine open DRC pairs:
1. +12V track near (91.8150,105.0000) to track near (101.2800,150.8600).
2. -12V track near (21.0449,23.0000) to J_PWR_OUT pad 3 near (35.0800,12.0000).
3. -12V slot/bus track near (72.7000,146.9000) to U7 bypass track near (84.1950,105.0000).
4. CAB_INPUT U7 pad 9 near (91.8150,105.0000) to slot/bus track near (101.2800,131.0600).
5. CAB_INPUT track near (101.2800,131.0600) to TP5 pad 1 near (125.0000,110.0000).
6. CAB_SELECTED J_SEL pad 9 near (100.0000,80.1600) to J_MIC_IN pad 1 near (12.0000,108.7300).
7. INST_OUT J_MODE pad 1 near (100.0000,87.4600) to U6 output track near (36.8150,32.7300).
8. PWR_0V slot/bus track near (72.7000,142.9400) to U7 bypass track near (76.4271,108.6771).
9. S4_TWIN_OUT J_SEL pad 7 near (100.0000,75.0800) to J_SLOT4 pad 5 near (101.2800,135.0200).

Artifact path in this session: `/mnt/data/mainboard-r02-diagnostics.zip`. DRC report and board are extracted under `/tmp/mainboard-r02/`. The board candidate itself is not copied into the Git branch by the failed workflow because its commit step is conditional on success.

## 10.2 CAB-FENDER actual latest workflow result
CAB-FENDER build #342, run ID `48062761293`, job ID `147464826706`, source commit `46842f9eadc5f99b0c3d0fb94df13534e7a4a06b`, conclusion FAILURE. Artifact ID `16168926557`.

- Electrical manifest audit passed: 112 unique references, five TLE2074AIN DIP14 packages, Twin/Bassman module partition.
- Candidate placement generated: 112 components, Twin 52, Bassman 53.
- 75 verified local F.Cu links routed; 0 vias.
- TWIN Freerouting completed an SES after 18 passes, but still left 21 unrouted connections and 69 violations in the DSN domain.
- The process then failed AFTER SES import and KiCad save at worker line 123, when calling `b.GetTracks()`: `TypeError: 'SwigPyObject' object is not iterable`.
- BASSMAN and SHARED did not execute. Parent correctly restored the original F.Cu board (all-or-nothing transaction).
- This is a new, precise orchestration bug: the track count is queried after `pcbnew.SaveBoard(B,b)`; move the track-count query before SaveBoard, while the SWIG track collection remains valid.
- Worker source patch prepared: `process_cab_fender_domain_worker.py` blob SHA `c587a4571542f8f37fb6cfda578af82e93b3eb15`.
- CAB workflow path filter patch prepared so editing the domain worker itself triggers CAB build: blob SHA `5995c167633e0db9c1627a0704a681935313b2ff`.
- These two patches have not yet been committed or run at the time of this record.

CAB TWIN routing remains electrically incomplete even after this SWIG fix: the latest TWIN SES still had 21 unrouted connections and 69 DSN violations. Continue to inspect DSN conflict origin and route density; do not treat worker success as board completion.

## 10.3 Current next actions
1. Commit the CAB worker SWIG fix and CAB workflow path-filter update.
2. Rerun CAB workflow once; verify TWIN worker succeeds, then see whether BASSMAN and SHARED execute. Confirm 3/3 DOMAIN_PASS and final DRC.
3. For MAINBOARD, correct the AGND corridor so it does not cross CAB_SELECTED or TP6; reroute/relocate the optional TP6 point only after its function is confirmed.
4. Fix the nine open pairs by correcting the pad-to-pad connectivity and route corridors. Check J_PWR_OUT pin map and physical header orientation first; do not blindly bridge.
5. Repair the jumper parser to parse KiCad 9 DRC blocks using explicit item boundaries/coordinates; no false "jumper complete" status.
6. Re-run MAINBOARD R0.2 DRC and F.Cu-only gate; require 0 geometry violations and 0 unconnected items (or individually verified direct insulated jumpers if physically justified).
7. Update this restore document with exact commits, run IDs and reports after the next 15-minute work interval.

---
End of R3.77 canonical restore record.


# 11. CURRENT CAB-FENDER AND MAINBOARD EXECUTION STATE — 2026-12-08 13:35 CET

## 11.1 CAB-FENDER: why there was no complete copper route
- Source branch: cab-fender-twin-bassman.
- Current branch head at capture: bff9eb34a0c82a4d41f3f6e7b8b531dd5cb8b046.
- CAB board generator produces 112 component references (Twin 52, Bassman 53, shared/interface 7); physical netlist audit passes. The card outline is 58 × 175 mm.
- Local-link script successfully routes 75 verified same-net F.Cu links; 0 vias.
- Previous CAB run 48069921330 (job 147489710245, source 4763165a88ce88c907bd9e41d369ff7caeb8e277, artifact 16172985059) generated the board and those 75 links, then Freerouting produced a TWIN SES. Import succeeded, but the worker raised TypeError: 'SwigPyObject' object is not iterable while re-querying b.GetTracks() after the import/removal path. Because the orchestrator is intentionally all-or-nothing, it restored the original pre-partitioned board and never executed BASSMAN or SHARED. This is the exact reason the copper was not present in the final saved CAB board: rollback, not failure to create a route file.
- Worker fix is committed in source commit 6cdbc3d62d0c28400649a46d0895e5a268a3f16b: the worker now snapshots the SWIG track collection once, removes zero-length tracks from that snapshot, and derives the count from the same snapshot instead of calling GetTracks() again after removals.
- CAB workflow path filter includes the worker. Follow-up workflow commit 79b6471e0ebd98bec5770e78e5a09553a4340b3c was made to ensure a new CAB build is triggered.

## 11.2 CAB-FENDER active run
- Run 48071128230, job 147493941488, source commit 6cdbc3d62d0c28400649a46d0895e5a268a3f16b, status IN_PROGRESS at capture.
- It is the first run exercising the SWIG-safe snapshot worker. Do not infer success from the TWIN SES alone; require TWIN, BASSMAN and SHARED worker passes, final verification, single-sided validation and DRC.
- A newer duplicate CAB run 48071224641 was queued from workflow commit 79b6471e0ebd98bec5770e78e5a09553a4340b3c; it is not evidence of completion.

## 11.3 Latest MAINBOARD execution and timeout findings
- Run 48070137173, job 147490468010, source 86420ed79747136cc303a73c5297b21310bad0ff, failed because the Freerouting subprocess timed out at 300 seconds.
- At the last log line, Freerouting had reduced the board to 11 unrouted connections and 2 violations after 7 passes. This was progress, not a finished route. No SES import occurred.
- Router timeout was increased to 900 seconds in 9ab947f1cea8f85cf2d3fddc3490976412eb6182.
- Post-import SWIG-safe snapshot was added in a1a7fc689fa3edd05219a3b32ae5ec36435d52f3.
- Stale MAINBOARD runs were cancelled via concurrency update in bff9eb34a0c82a4d41f3f6e7b8b531dd5cb8b046.
- Current active run 48071647093 uses this latest source and is the authoritative run to inspect next.

## 11.4 Recent corrective commits, in order
- 46842f9eadc5f99b0c3d0fb94df13534e7a4a06b — initial R0.2 manifest/build source commit.
- 4763165a88ce88c907bd9e41d369ff7caeb8e277 — attempted CAB SWIG fix and workflow path trigger; first fix insufficient.
- 86420ed79747136cc303a73c5297b21310bad0ff — MAINBOARD validator path fix.
- b2638043490f5538a8354fc5fa1aa5b5521c9b42 — remove duplicate placement-only MAINBOARD workflow.
- 1aea1db61ec88385e80a18841c3c93709c3b6cc6 — correct MAINBOARD jumper parser to parse only coordinate-bearing item lines.
- 6cdbc3d62d0c28400649a46d0895e5a268a3f16b — correct CAB worker to snapshot SWIG track collection once.
- 79b6471e0ebd98bec5770e78e5a09553a4340b3c — force CAB workflow rerun from latest worker source.
- 9ab947f1cea8f85cf2d3fddc3490976412eb6182 — increase MAINBOARD Freerouting timeout to 900 s.
- a1a7fc689fa3edd05219a3b32ae5ec36435d52f3 — make MAINBOARD post-import track counting SWIG-safe.
- bff9eb34a0c82a4d41f3f6e7b8b531dd5cb8b046 — MAINBOARD workflow cancels stale runs; current branch HEAD at capture.

## 11.5 Exact next actions
1. Inspect CAB run 48071128230 as soon as it completes. Download artifact cab-fender-kicad-placement; inspect combined Freerouting log for all four stages: TWIN, BASSMAN, SHARED, VERIFY. If it fails, identify exact worker line and keep all-or-nothing rollback.
2. Inspect MAINBOARD run 48071647093. Confirm whether 900 s is enough, whether SES imports, whether the SWIG-safe snapshot works, and inspect same-run DRC, single-sided gate and jumper schedule.
3. If MAINBOARD Freerouting still times out, inspect last logged pass/unrouted count and either increase the timeout within the 30-minute workflow budget or reduce search space by routing isolated signal/power domains; do not lower DRC requirements.
4. If CAB routing completes, inspect final DRC and count all unconnected pads; a completed route worker is not fabrication sign-off.
5. Correct the 8 intentional card-edge finger DRC findings only with a precise, documented J1/Edge.Cuts exception or matching mechanical pad rule; do not globally relax edge clearance. Validate actual card-edge geometry and connector fit.
6. Continue saving a full canonical restore file every 15 minutes of active work. New restore file must be complete, correct the current two-input MAINBOARD topology, and include exact branch HEAD, commit IDs, run IDs, artifacts, DRC/unconnected counts and next actions.
7. No Gerber/fabrication release until both PCBs pass electrical and mechanical review, F.Cu-only/no-via validation, and all unintended DRC/unconnected checks.

---
End of R3.78 canonical restore record.


# 12. CURRENT WORK SINCE R3.78 — 2026-12-08 13:50 CET

## 12.1 CAB-FENDER TWIN routing succeeded; BASSMAN stopped at signature guard
- CAB run 48071128230, job 147493941488, source commit 6cdbc3d62d0c28400649a46d0895e5a268a3f16b, artifact 16171688516, failed in the BASSMAN worker.
- TWIN worker completed successfully: 655 imported F.Cu track segments, 0 vias, exit 0, elapsed 251.7 seconds.
- BASSMAN worker started and failed immediately (0.3 s) at the footprint signature comparison before BASSMAN. The exact error was "Footprint signature mismatch before BASSMAN". This was a strict equality guard comparing serialized KiCad footprint coordinates/orientations after the TWIN SES round-trip.
- No BASSMAN routing was executed in that run. The all-or-nothing orchestrator restored the original board, so the 655 TWIN tracks are present in the SES/artifact but were not retained in the final CAB board.
- TWIN SES contained all 112 footprint placements; an independent parse of the SES and the restored board confirmed that all 112 x/y/rotation placements matched exactly when the Specctra 10 µm coordinate scale and Y inversion were interpreted correctly. The strict comparison failure is therefore treated as KiCad round-trip precision/angle-normalization sensitivity, not evidence that Freerouting intentionally moved the components.
- Worker now compares each reference using a bounded tolerance: 0.02 mm position and 0.05 degrees rotation, with angle wrap handled modulo 360. Any larger change or reference-set change remains a hard failure. This code is committed in 4ae6454f5708bfd8d5282d53652be63a693a5bc4 and is included in current run 48073304106.

## 12.2 CAB-FENDER edge-finger DRC exception is narrow and independently checked
- The original CAB DRC report in the repository has exactly 8 copper_edge_clearance findings, all J1 pads 1..8 touching the top Edge.Cuts at y=175.000 mm. Each pad is at y=172.250 mm with 5.50 mm length; pitch is 3.96 mm; actual reported clearance is 0.0000 mm.
- These are intentional card-edge contacts, not ordinary copper that should be 0.5 mm away from the board edge. validate_card_edge_mating.py independently checks all eight pad numbers, F.Cu layer, pad size, y=175 mm reach, 3.96 mm pitch, net map and one-row mating arrangement to the 805 socket.
- DRC gate was updated to allow only these eight exact J1 edge-contact blocks, and only if all eight numbers/coordinates match; all other DRC violations remain fatal and all unconnected pads remain fatal.
- The DRC parser was corrected to parse complete violation blocks only before the unconnected-pad summary, and then corrected to match the bracketed KiCad type name. Regex behavior was tested against a synthetic report containing the eight expected J1 edge blocks. Real same-run report test remains pending.
- Relevant commits: 3ce03df1045f3c69ebde03844d6db42295d72c60 (narrow J1 exception), a49def5884275d0848241f3adc9aaa70778a9322 (full violation-block parser), 081a9a724f4a710920b2f2fc3afd7470287d27df (regex escaping), 86e9538ae0947e3cb6166be5a627fd110ad65076 (bracketed violation prefix).

## 12.3 MAINBOARD pre-existing fixed conflicts identified and corrected in source
- MAINBOARD run 48070137173 / artifact 16172522553 showed two pre-existing Freerouting-unfixable clearance violations:
  1. FixedTrace#629 CAB_SELECTED vs FixedTrace#621 AGND.
  2. FixedTrace#621 AGND vs TP6.1 CAB_SELECTED.
- Both came from the AGND feed corridor in route_mainboard_slot_distribution_r02.py, which previously ran vertically at x=108 mm from y=34 to y=121.4 mm, directly through the CAB_SELECTED/TP6 area.
- AGND feed corridor was moved to x=120 mm (TP4 at x=88 mm -> x=120 mm -> y=121.4 mm -> bus lane x=99.3 mm). This is outside the TP6/CAB_SELECTED corridor. Source commit bfb68c711f608ffeef001846dcc9e2bb6972a929.
- This should remove both known fixed conflicts, but must be confirmed by the new same-run Freerouting log and DRC.

## 12.4 Current active runs
- CAB-FENDER run 48073304106, job 147501781941, source commit 86e9538ae0947e3cb6166be5a627fd110ad65076, status IN_PROGRESS at capture. This run contains the SWIG-safe track snapshot, tolerant footprint signature comparison, and narrow edge-finger DRC gate. Require TWIN + BASSMAN + SHARED + VERIFY, F.Cu-only/no-via validation, card-edge validation and same-run DRC before accepting.
- MAINBOARD run 48072553430, job 147499117738, source commit bfb68c711f608ffeef001846dcc9e2bb6972a929, status IN_PROGRESS at capture. It includes the 900 s Freerouting timeout, SWIG-safe post-import track snapshot, corrected DRC jumper parser, and AGND reroute x=120 mm. Require successful SES import, no vias/B.Cu, KiCad DRC, exact jumper schedule and no unconnected items before accepting.
- CAB concurrency is set to cancel stale runs when newer source arrives. MAINBOARD concurrency is also set to cancel stale runs. A cancelled run is not a test result.

## 12.5 Recent commit order after R3.78
- 4ae6454f5708bfd8d5282d53652be63a693a5bc4 — bounded footprint signature comparison.
- e52274f14b463faf4ab5aee6135753fc4c752ad5 — cancel stale CAB runs.
- 8756623b8d729ede3541cf1a3ca9ddce1b070db5 — worker comment to retrigger CAB workflow with tolerance.
- bfb68c711f608ffeef001846dcc9e2bb6972a929 — route MAINBOARD AGND feed outside CAB_SELECTED/TP6.
- 3ce03df1045f3c69ebde03844d6db42295d72c60 — allow only eight verified J1 edge-finger clearance exceptions.
- a49def5884275d0848241f3adc9aaa70778a9322 — parse full KiCad DRC violation blocks.
- 081a9a724f4a710920b2f2fc3afd7470287d27df — fix regex escaping.
- 86e9538ae0947e3cb6166be5a627fd110ad65076 — match bracketed DRC violation type; current branch HEAD at capture.

## 12.6 Exact next actions
1. Inspect CAB run 48073304106 as soon as it finishes. If it passes BASSMAN signature check, verify the BASSMAN worker actually imports its SES and reports DOMAIN_PASS; then check SHARED and VERIFY.
2. Download CAB artifact and inspect combined log. Require TWIN/BASSMAN/SHARED all successful, final board retained, no vias, no B.Cu, card-edge validator pass, DRC gate pass with exactly the 8 expected J1 edge contacts and 0 unconnected pads.
3. Inspect MAINBOARD run 48072553430. Confirm the Freerouting log reports zero pre-existing fixed clearance violations after the AGND reroute. Check if 900 s is enough and if SES imports without SWIG error. Then inspect DRC and same-run jumper schedule.
4. If CAB BASSMAN signature still fails, inspect the reported per-reference deltas. Do not widen the 0.02 mm/0.05 degree tolerance without measuring and reviewing the actual component positions.
5. If MAINBOARD has remaining router conflicts, inspect the exact remaining unrouted nets and route corridors. Do not use global DRC relaxations or introduce dummy parts.
6. Continue full canonical restore documents every 15 minutes of active work. Next point must supersede this one with actual run IDs, exact branch HEAD, artifact IDs, DRC counts and source changes.
7. No Gerbers/fabrication release until the CAB and MAINBOARD both pass electrical/mechanical review, F.Cu-only/no-via validation, and all non-exempt DRC/unconnected checks.

---
End of R3.79 canonical restore record.


# 13. MAINBOARD 427-TRACK ROUTE RESULT AND CORRECTIVE R0.2 REVISION — 2026-12-08 14:05 CET

## 13.1 First full Freerouting import and exact DRC findings
- MAINBOARD run 48072553430, job 147499117738, source bfb68c711f608ffeef001846dcc9e2bb6972a929, artifact 16174335650, completed FAILURE at DRC gate after a full SES import.
- The router ran 45 passes, imported 427 F.Cu track segments, and imported 0 vias.
- The same-run DRC found 6 violations and 6 unconnected pad/item pairs.
- The six violations were:
  1. tracks_crossing: AGND feed segment at y=34 mm crossed the +12V trunk at x=116 mm.
  2. tracks_crossing: AGND bus feed segment at y=121.4 mm crossed the -12V trunk at x=112 mm.
  3. tracks_crossing: AGND feed segment at y=34 mm crossed the -12V trunk at x=112 mm.
  4. tracks_crossing: AGND feed segment at y=34 mm crossed the PWR_0V trunk at x=110 mm.
  5. track_dangling: AGND short stub near U7 pin 8, length 0.2355 mm, endpoint near (91.815,121.2335).
  6. track_dangling: PWR_0V orphan track segment from J_PWR_OUT.2 near (30,12) to (43.8659,19.8825), length 15.9498 mm.
- The four crossings were all consequences of the AGND feed corridor being routed through the right-hand power trunk bundle. The two dangling tracks were known artifacts from the earlier local route and SES import.

## 13.2 Six remaining unconnected pairs and proposed insulated jumpers
The same-run DRC-derived schedule generated 6 proposals and 0 parser-unresolved pairs:
1. -12V: J_PWR_OUT.3 to C4.2, 17.8 mm straight, 30 mm cut.
2. -12V: J_SLOT3.2 to U7.4, 43.0 mm straight, 55 mm cut.
3. CAB_SELECTED: J_SEL.9 to J_MIC_IN.1, 92.5 mm straight, 105 mm cut.
4. INST_OUT: J_MODE.1 to U6.6, 81.9 mm straight, 94 mm cut.
5. S3_BASSMAN_OUT: J_SLOT3.7 to J_SEL.6, 60.1 mm straight, 73 mm cut.
6. S4_BASSMAN_OUT: J_SEL.8 to J_SLOT4.7, 49.5 mm straight, 62 mm cut.
- These are proposed insulated wire links, not installed copper. They do not add dummy footprints or test parts.
- The schedule's track-to-pad nearest-endpoint mappings are proposals only; verify the exact solder landing point on the same-net pad/track before assembly. Do not treat these as installed or approved by the user.
- The design remains one-sided F.Cu with zero vias. If these six links remain after routing optimization, ask the user to approve the insulated jumper implementation before fabrication release.

## 13.3 Source corrections committed for the next MAINBOARD run
- AGND feeder moved away from the right-hand power trunks. The intermediate x=120 mm and x=70/76 mm corridor attempts were superseded.
- Final candidate AGND feed path is TP4 (88,34) -> (45,34) -> (45,121.4), where it joins the horizontal AGND bus. The x=45 mm vertical corridor stays left of the R4/R5 pad row and avoids the x=110/112/116 power trunks and J_SEL/TP6 area.
- U7 pin 8 AGND reference is now directly tied to the AGND bus lane at (91.815,121.4) before Freerouting, so the router should not generate the earlier 0.2355 mm diagonal stub.
- Removed the erroneous local route_to_point from J_PWR_OUT.2 to the free point (43.8659,19.8825); this created the 15.9498 mm dangling PWR_0V stub. The J_PWR_OUT.2 pad remains on the existing PWR_0V distribution path.
- Post-import cleanup removes only the known sub-0.50 mm AGND stub if it reappears, in addition to zero-length artifacts.
- The mainboard router uses max_passes=60, stagnation_pass_limit=12, timeout=900 s, F.Cu-only and no vias.
- Source commits:
  - bfb68c711f608ffeef001846dcc9e2bb6972a929 — first AGND corridor x=120 mm, superseded.
  - 2fb7f3f3cf75f87f848b75dcf449b63c93dfed72 — initial AGND x=70 mm, direct U7.8 tie, remove PWR_0V orphan and clean known AGND stub.
  - 479b78b17ee2adee3bd727e5baa196a9955b2033 — intermediate x=76 mm corridor, superseded.
  - 79e2a97d1396d1f36d6deb650dc1824b493cec4f — final x=45 mm AGND corridor; current branch HEAD at capture.

## 13.4 Current active runs
- MAINBOARD run 48074815676, job 147507063640, source 79e2a97d1396d1f36d6deb650dc1824b493cec4f, status IN_PROGRESS at capture. This is the authoritative run for the final x=45 mm AGND path and dangling-stub cleanup. Require same-run DRC and jumper schedule.
- An earlier MAINBOARD run 48074493307 using the x=70 mm corridor was cancelled by the newer x=45 mm source. It is not a result.
- CAB-FENDER run 48073304106, job 147501781941, source 86e9538ae0947e3cb6166be5a627fd110ad65076, status IN_PROGRESS at capture. It includes the tolerant footprint signature comparison and narrow J1 edge-finger DRC exception.
- No current run has yet completed both boards.

## 13.5 Exact next actions
1. Inspect MAINBOARD run 48074815676. Check whether the x=45 mm AGND route removes all four tracks_crossing findings and whether the U7.8 direct AGND tie and PWR_0V stub removal eliminate both track_dangling findings.
2. Inspect the remaining unconnected pairs. Prefer routing them in copper if the router can do so without crossing; otherwise retain the six proposals as a clearly documented optional insulated-wire solution and request explicit user approval before finalizing.
3. Inspect CAB run 48073304106. Verify the tolerance comparison allows only <=0.02 mm and <=0.05 degrees; require all three domains plus final VERIFY and DRC.
4. If CAB DRC still has unconnected pads, inspect the exact remaining nets and improve Freerouting max-pass/stagnation/optimizer settings rather than weakening the DRC gate.
5. Continue full canonical restore files every 15 minutes. Next snapshot should include the actual results from these two runs and the exact current branch HEAD.
6. No Gerbers/fabrication release until both boards pass all non-exempt DRC checks, have no unintended unconnected nets, no vias/B.Cu, and electrical/mechanical review. Any remaining insulated jumpers require explicit user approval.

---
End of R3.80 canonical restore record.
