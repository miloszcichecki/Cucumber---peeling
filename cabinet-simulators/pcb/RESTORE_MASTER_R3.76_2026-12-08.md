# RESTORE MASTER R3.76 — 2026-12-08 13:52 CET
## Complete canonical resumption record — MAINBOARD 1 dual input + CAB-FENDER

**Repository:** `miloszcichecki/Cucumber---peeling`
**Active engineering branch:** `cab-fender-twin-bassman`
**Source commit for this snapshot:** `46842f9eadc5f99b0c3d0fb94df13534e7a4a06b`
**Earlier canonical baseline:** R3.74, commit `9e1e687a9fdafc31c0a2d3692546c2b6f671e34f`
**Separate historic MAINBOARD branch:** `work/cab-mainboard1-inputs-panel-harness-r3.53`, HEAD at last inspection `d5c5fb6ae6d5a5f4914f413638d7b9b8003c2f0e`.
**Capture:** 2026-12-08 13:52 CET.
**Status:** engineering continuation record, not a fabrication release.

This document is intended to be sufficient to resume after a long break. It records exact source branches, implementation files, actual validation evidence, unresolved defects, and the next actions. Do not treat a green workflow as proof of fabrication readiness. Do not delete earlier restore points yet.

---

# 1. User's latest confirmed architecture — binding

The user clarified the signal architecture on 8 December:

- MAINBOARD 1 receives **two separate signal paths simultaneously**:
  1. instrument input;
  2. line input, balanced or unbalanced depending on the external jack/source wiring.
- Each path is conditioned independently before selection.
- An external mechanical switch selects instrument or line only after both front ends have processed their signals.
- Front/rear panel jack selection is done by external mechanical switches before the corresponding signal reaches MAINBOARD 1. No front/rear electronic switching is added to MAINBOARD 1.
- The selected signal is buffered and distributed in parallel to all eight CAB module inputs.
- The mechanical 1P8T CAB selector is after the eight speaker-simulator outputs. It selects one CAB output.
- The selected CAB signal goes directly from MAINBOARD 1 to the MIC card. It does not return to MAINBOARD 1 for another selection stage.
- MIC_OUT returns from the MIC card to MAINBOARD 1 and then directly to the system OUTPUT jack.

This supersedes the earlier one-jack GUITAR/LINE input concept in MAINBOARD signal-chain decision R0.2. Do not revert to that topology. The newer two-independent-front-ends architecture is documented in `MAINBOARD_DUAL_INPUT_ARCHITECTURE_R0.3_2026-12-08.md`.

## 1.1 Signal flow

```text
INSTRUMENT INPUT (front/rear selected mechanically)
  -> 1 MΩ input load
  -> U6 TLE2071AIP buffer
  -> INST_OUT --------------------------.
                                          \
                                           external SPDT INSTRUMENT/LINE
                                          /
LINE INPUT (front/rear selected mechanically; HOT/COLD)
  -> 4.7 µF DC-blocking capacitors
  -> symmetrical passive level pad (+4 dBu / -10 dBV)
  -> U7 INA2134 channel A balanced receiver
  -> LINE_OUT --------------------------'

external SPDT common -> MODE_SELECTED
  -> U7 INA2134 channel B unity buffer
  -> CAB_INPUT fanout to all eight CAB module inputs

8 CAB outputs -> mechanical 1P8T selector
  -> CAB_SELECTED -> MIC card input

MIC card output -> MIC_OUT -> system OUTPUT jack
```

# 2. MAINBOARD 1 — detailed approved circuit concept

## 2.1 Instrument front end
- Connector/harness: `J_INST_IN`, two THT pins: INST_IN and AGND.
- Input impedance: 1 MΩ via R1.
- U6: TLE2071AIP, socketable DIP-8 THT.
- U6 configured as unity-gain buffer.
- U6 output net: INST_OUT.
- U6 pin 7 is +12 V, pin 4 is −12 V.
- C2 is the local −12 V bypass capacitor; C1 is the +12 V bypass capacitor.
- Current single-sided candidate deliberately leaves U6 pin 7 to C1.1 as a short direct THT wire link to avoid crossing the U6 feedback loop. This is a real bypass capacitor connection, not a dummy component.

## 2.2 Line front end — balanced and unbalanced
- Connector/harness: `J_LINE_IN`, two signal pins HOT and COLD. Shield is bonded to chassis at the panel connector, not carried as a third PCB audio-ground pin.
- Balanced XLR/TRS source: HOT and COLD are driven differentially. XLR pin 1 goes to chassis at the connector; pin 2 HOT; pin 3 COLD.
- Unbalanced TS/XLR source: COLD is tied to sleeve/chassis at the jack wiring. The same differential receiver is used; no separate board desymmetrizer switch is required.
- The line front end is not a microphone preamp and does not provide phantom power.
- C5/C6: 4.7 µF, 100 V, THT MKT film capacitors, one in each leg, DC blocking. The selected candidate is MPEM-4U7R20/100, 20 mm lead pitch.
- R2/R3: 1 MΩ bias/reference resistors, one per leg, to AGND after the coupling capacitors.
- Symmetrical THT attenuation pad:
  - professional +4 dBu mode: R4/R6 = 37.4 kΩ each;
  - consumer −10 dBV mode: R5/R7 = 6.19 kΩ each;
  - R8 = 10 kΩ differential shunt at the pad output;
  - matched 0.1% THT resistors are intended.
- JP_PAD is a 2×3 THT header with two removable shunts. It selects the two resistor legs together: left pair = +4 dBu; right pair = −10 dBV. This is an internal calibration jumper, not the balanced/unbalanced selection.
- U7: INA2134PA DIP-14 THT.
  - Channel A is the balanced differential receiver/desymmetrizer, gain 1.
  - Channel B is configured as a unity single-ended buffer for the selected signal.
  - U7 channel A output net: LINE_OUT.
- Estimated differential input impedance:
  - about 83 kΩ in +4 dBu mode;
  - about 20.7 kΩ in −10 dBV mode.
- Both modes are nominally padded to approximately −16 dBu at the receiver input. This is a design target, not a final measured calibration.
- The INA2134 internal resistor network has relatively broad absolute input-impedance tolerance; calculated pad-level change is under about 0.7 dB across that range. External matched resistor ratios remain 0.1%.
- The two 4.7 µF capacitors and the pad give low-frequency corners below the normal guitar/audio band; exact source/load and phantom hot-plug behavior still require bench verification.
- No final resistor values are declared fabrication-approved until headroom, noise, actual source levels and input impedance are validated.

## 2.3 Mechanical selectors and fanout
- Front/rear instrument selection: external mechanical switch before J_INST_IN.
- Front/rear balanced line selection: external DPDT mechanical switch before J_LINE_IN, switching HOT and COLD together. Shield remains chassis-bonded.
- Instrument/line selection: external SPDT switch after both front ends. J_MODE pin 1 = INST_OUT, pin 2 = MODE_SELECTED common, pin 3 = LINE_OUT.
- U7 channel B buffers MODE_SELECTED to CAB_INPUT.
- CAB_INPUT is fanned out in parallel to both inputs of each of four physical 805 slots, eight total module inputs.
- All eight speaker modules receive the selected input simultaneously.

## 2.4 CAB selection and MIC return
- J_SEL is a 1×9 THT harness header: pins 1–8 are the eight distinct CAB outputs; pin 9 is CAB_SELECTED, the mechanical selector common.
- J_MIC_IN: pin 1 CAB_SELECTED, pin 2 AGND.
- CAB_SELECTED goes directly to the MIC card. It does not return through another MAINBOARD selector or post-selector buffer.
- J_MIC_OUT: pin 1 MIC_OUT, pin 2 AGND.
- J_OUTPUT panel jack: pin 1 OUTPUT, pin 2 AGND. J_MIC_OUT pin 1 and J_OUTPUT pin 1 are the same OUTPUT net.
- MIC card provides the low-impedance output driver. No redundant MAINBOARD output buffer is added without measured load/cable evidence.

## 2.5 Power
- J_PWR input terminal: +12 V, PWR_0V, −12 V.
- J_PWR_OUT is a second 3-position THT terminal in parallel, same pin order, for onward card-bank power.
- AGND remains separate from PWR_0V on the backplane.
- The mainboard has separate +12 V, PWR_0V, −12 V and AGND distribution.
- The new local route script connects J_PWR_OUT.2 into the PWR_0V distribution trunk.

# 3. MAINBOARD R0.2 — implementation and run evidence

## 3.1 Current source files
All on `cab-fender-twin-bassman`, commit `46842f9eadc5f99b0c3d0fb94df13534e7a4a06b`:
- `MAINBOARD_PAD_NETLIST_R0.2.csv`
- `MAINBOARD_INPUT_STAGE_NETLIST_R0.1.csv`
- `MAINBOARD_DUAL_INPUT_ARCHITECTURE_R0.3_2026-12-08.md`
- `generate_mainboard_placement_r02.py`
- `route_mainboard_known_nets_r02.py`
- `route_mainboard_slot_distribution_r02.py`
- `route_mainboard_freerouting_r02.py`
- `generate_mainboard_wire_jumper_schedule_r02.py`
- `validate_mainboard_pad_netlist_r02.py`
- `validate_mainboard_drc_r02.py`
- `validate_card_edge_mating_r02.py`
- `.github/workflows/mainboard-kicad.yml`
- Custom THT footprints in `footprints/Cabinet_Simulator_Placeholders.pretty/`:
  - `HEADER_1X03_2.54_PLACEHOLDER.kicad_mod`
  - `HEADER_2X03_2.54_PLACEHOLDER.kicad_mod`
  - `C_MPEM_4U7_100V_P20.kicad_mod`

Board outline remains 140 × 170 mm. The dual-input/interface area spans approximately X=12–118 mm and Y=32–123 mm in the current placement candidate; it fits on paper without enlarging the outline. The current R0.2 placement changes in commit 46842 include:
- U6 at (30,38) mm;
- C1 at (40,48) mm;
- R2/R3 at x=58 mm;
- R6/R7 at x=65 mm;
- R8 at (72,96) mm;
- J_SEL at (100,70) mm;
- J_MODE at (100,90) mm;
- TP6 CAB_SELECTED at (108,80) mm.

## 3.2 Run #1 — actual failure evidence
- Workflow: MAINBOARD KiCad dual-input R0.2 build, run #1.
- Run ID: `48060180942`.
- Source commit: `d7790195f9c5219caa43eb90d22f35e39333e419`.
- Artifact ID: `16168097263`.
- The board generator and routing completed; Freerouting imported 687 F.Cu tracks, 0 vias.
- DRC: 13 geometry/short/clearance/courtyard/solder-mask violations.
- DRC: 10 unconnected item pairs.
- Jumper schedule: 5 proposals from 10 DRC pairs; 5 unresolved.
- Therefore MAINBOARD R0.2 run #1 was not fabrication-ready.

Specific run #1 failures:
1. +12 V bus crossed J_MODE/MODE_SELECTED at the then-current J_MODE x=116 mm.
2. LINE_COLD_PAD trace crossed U7 pin 1 (NC) and shorted/cleared poorly at the receiver input.
3. U6 INST_OUT feedback track crossed the +12 V bypass route to C1.
4. Courtyard overlaps: R4/R6, R5/R7 and R8/U7.
5. Solder-mask bridge/clearance findings around J_MODE and U7/R8.
6. Unconnected pairs not resolved by the original jumper parser: CAB_SELECTED vs J_SEL.9, INST_OUT vs J_MODE.1, LINE_COLD_PAD track-to-track, LINE_OUT vs J_MODE.3, PWR_0V track-to-track.
7. Five direct jumper proposals were already recognized: four CAB output selector links and MODE_SELECTED U7.5 to J_MODE.2.

Artifact DRC and schedule are the authoritative evidence for run #1; do not reuse earlier R0.1/old-run counts.

## 3.3 R0.2 layout/routing corrections committed in 46842
- Move J_MODE left of the +12 V trunk to x=100 mm.
- Move J_SEL to x=100 mm and TP6 to x=108 mm to make the CAB_SELECTED common/testpoint connection local.
- Move R8 left to x=72 mm so it no longer crowds U7.
- Move R6/R7 to x=65 mm to clear the hot-side resistor courtyards.
- Move C1 to (40,48) mm; leave U6 pin 7 to C1.1 as a deliberate short THT wire link rather than crossing the feedback loop.
- Add manual F.Cu routes:
  - R8.2 to U7.2 entering from the left around U7 pin 1;
  - R8.1 to U7.3 entering from the left;
  - U7.13 LINE_OUT to J_MODE.3;
  - J_SEL.9 CAB_SELECTED to TP6.1;
  - J_PWR_OUT.2 to the PWR_0V trunk.
- Preserve U6 feedback, U7 SENSE feedback, U6 −12 V bypass, U7 +12/−12 V bypass.
- No dummy anchors or dummy test components are added.
- The jumper generator now maps DRC track endpoints to the nearest same-net THT pad, allowing an actual wire proposal for J_MODE.1 INST_OUT to U6.6. It records endpoint mapping provenance in From_Source/To_Source.

Expected remaining direct wire links after the new run:
- four CAB selector output wires;
- J_MODE.2 to U7.5 MODE_SELECTED;
- J_MODE.1 to U6.6 INST_OUT;
- U6.7 to C1.1 +12 V bypass.
This is an expected candidate schedule, not a verified final count. The new run must confirm it and must show zero unresolved DRC pairs.

## 3.4 Current active validation
Workflow MAINBOARD run #2:
- Run ID: `48062761311`.
- Source commit: `46842f9eadc5f99b0c3d0fb94df13534e7a4a06b`.
- Status at capture: in progress.
- It must be inspected for exact placement, DRC, unconnected pairs and jumper schedule. Do not claim it passed until its completed run and artifact are checked.

# 4. CAB-FENDER speaker card — exact state

## 4.1 Design
One PCB contains two independent speaker/cabinet response modules:
- Fender Twin Reverb 2×12 Jensen C12N.
- Tweed Bassman 5F6-A 4×10 Jensen P10R.
- No microphone or axis/position processing inside CAB card; microphone processing remains on the MIC card.
- 112 component references in the physical manifest.
- Five TLE2074AIN DIP-14 THT socketed packages.
- Twin and Bassman audio paths are independent. Shared nets only: +12 V, −12 V, PWR_0V, AGND.
- U3 is one physical DIP14 package containing separate Twin/Bassman amplifier sections, not a shared signal stage.
- R68 is the single 0 Ω THT star link between PWR_0V and AGND on this card.
- 10 local 100 nF rail bypass capacitors and two 10 µF bulk capacitors.
- Board outline 58 × 175 mm.
- Common daughtercard insertion datum and top retainer clearance rules apply.
- F.Cu only, no vias, no B.Cu tracks/zones. F.SilkS intentionally blank; assembly data on F.Fab.

## 4.2 Current CAB source files
- `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv`
- `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv`
- `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb`
- `generate_cab_fender_partitioned_candidate.py`
- `route_cab_fender_local_links.py`
- `route_cab_fender_freerouting.py`
- `process_cab_fender_domain_worker.py` (new isolated worker)
- `import_cab_fender_ses_worker.py` (historic import-only worker; no longer used by the new orchestration)
- `validate_cab_fender_drc_r01.py`
- `validate_cab_fender_physical_netlist.py`
- `validate_cab_fender_module_partition.py`
- `validate_single_sided_boards.py`
- `validate_card_edge_mating.py`
- `.github/workflows/cab-fender-kicad.yml`

## 4.3 Previous measured CAB result — run #325
- Workflow run #325, ID `48045899910`, source commit `f3a972c29500869127a036c8c74c717dd0e18c6d`.
- Generated placement commit `99684c96590b910065f65169845b1fd1b782c3f4`.
- Artifact ID `16159249948`.
- 112/112 components placed.
- DRC: 8 copper-to-board-edge violations at J1 pads 1–8, all at y=172.25 mm with 0.000 mm clearance to Edge.Cuts y=175 mm while board rule is 0.5 mm.
- DRC: 130 unconnected pads/items.
- F.Cu only; 0 vias.
- TWIN routing domain selected 30/64 nets; Freerouting ran about 216.8 s, CLI exit 0, but left 16 unrouted items and 71 pre-existing fixed trace/via clearance conflicts in DSN.
- TWIN SES was imported by the old worker, but the parent process failed on reload before BASSMAN. BASSMAN and SHARED were not imported. Final board reverted to the original F.Cu placement.
- Overall CI SUCCESS was a false-positive release signal; this is corrected by strict workflow gates.

## 4.4 Previous measured CAB result — run #341
- CAB-FENDER workflow run #341, ID `48060180671`.
- Source commit `d7790195f9c5219caa43eb90d22f35e39333e419`.
- Artifact ID `16167352709`.
- The first parent/worker separation attempt removed the invalid-board reload path but still failed in the parent with `SwigPyObject object has no attribute GetPosition` after the TWIN SES import.
- TWIN domain SES import was reached; BASSMAN and SHARED were not completed.
- The workflow correctly failed rather than claiming success.
- The actual failure was a SWIG object lifetime/reload problem in the parent process. The latest commit replaces this with a fresh pcbnew process per entire domain transaction.

## 4.5 New CAB routing architecture committed in 46842
- Parent `route_cab_fender_freerouting.py` is now an all-or-nothing orchestrator and does not import pcbnew or retain any SWIG board objects.
- New `process_cab_fender_domain_worker.py` owns one complete domain transaction in a fresh process:
  1. Load board.
  2. Capture/compare footprint signature.
  3. Export current DSN.
  4. Filter to F.Cu and the selected domain.
  5. Run Freerouting with a 600 s limit.
  6. Import SES in the same process.
  7. Validate F.Cu-only/no-via.
  8. Remove zero-length tracks.
  9. Save board.
- Parent runs TWIN → BASSMAN → SHARED in separate subprocesses, then runs final verification in another fresh subprocess.
- A full-board backup is restored if any domain or final verification fails.
- Requires all 3/3 domains to pass; a green CI job can no longer hide a skipped domain.
- CAB workflow py-compiles the parent and worker, uploads full diagnostics, and commits the same-run routing log on success.

## 4.6 CAB-FENDER outstanding electrical/mechanical gates
1. The J1 edge-finger geometry still has eight zero-clearance-to-edge DRC findings. Do not waive these silently. The exact 805 socket contact row, spring engagement, board thickness, bevel, pad length/width, mask opening and insertion depth must be verified against the actual purchased connector/sample.
2. If the mechanical design requires fingers to reach the board edge, a narrowly scoped DRC exception for J1.1–J1.8 may be appropriate, but requires explicit approval and must not hide other edge errors.
3. The 71 DSN fixed-clearance conflicts from run #325 must be rechecked after the new route worker. They are source geometry/clearance conflicts, not to be suppressed.
4. DRC must show zero unintended shorts, zero geometry violations (apart from an explicitly approved and narrowly scoped edge-finger rule), and zero unconnected pads.
5. All three routing domains must be imported and verified; no partial route can be released.
6. Mechanical edge-contact sample fit and 1:1 fabrication plot review remain open.

## 4.7 Current active CAB validation
Workflow CAB-FENDER run #342:
- Run ID: `48062761293`.
- Source commit: `46842f9eadc5f99b0c3d0fb94df13534e7a4a06b`.
- Status at capture: in progress.
- Inspect the worker log, all three domain SES files, final DRC and final board before making any claim.

# 5. Manufacturing and implementation constraints

- THT parts and socketed DIP ICs or suitable THT adapters only; user does not solder SMD.
- One-sided home thermotransfer copper: F.Cu only, no vias, no B.Cu tracks/zones.
- No dummy test components, dummy anchors, or undocumented substitutions.
- Real, obtainable parts; prefer TME/Poland and practical individual-purchase availability.
- Rails +12 V / PWR_0V / −12 V; AGND separate.
- HONGQIWEI 805 series 16P (2×8), 3.96 mm pitch, accepted for development. Exact mechanical pin numbering/contact mapping and sample fit are not yet signed off.
- CAB card format 58 × 175 mm. MAINBOARD R0.2 outline 140 × 170 mm.
- F.SilkS is intentionally blank; assembly labels may be placed on F.Fab.
- Do not create Gerber/Excellon release files until all electrical, DRC, single-sided, connector, mechanical and jumper checks pass.

# 6. Workflow evidence and release criteria

## 6.1 CAB workflow
`.github/workflows/cab-fender-kicad.yml`
- Official KiCad container 9.0.9.
- Freerouting CLI 2.6.0 pinned by checksum.
- Validates physical manifest and Twin/Bassman partition.
- Generates placement, local links, isolated domain routing, card-edge mating, single-sided checks and DRC.
- Workflow must fail on any missing domain, unconnected pad, unintended DRC violation, via or non-F.Cu copper.
- Artifacts include board, report, DRC, main route log, per-domain DSN/SES/log.
- Generated board/report/DRC/main route log are committed only after all release checks succeed.

## 6.2 MAINBOARD workflow
`.github/workflows/mainboard-kicad.yml`
- Official KiCad 9.0.9 and Freerouting CLI 2.6.0 pinned.
- Validates R0.2 pad manifest, generates placement, applies known routes, slot distribution, Freerouting, jumper schedule, single-sided validation, card-edge mating and DRC.
- DRC validator requires zero geometry violations and every unconnected pair represented by a verified direct THT wire link; unresolved pairs fail.
- Artifacts include native board, report, DRC, jumper CSV/report and Freerouting log.
- Board/report/DRC/jumper schedule/log are committed only on successful validation.

# 7. Explicit non-claims at R3.76

- MAINBOARD R0.2 is NOT fabrication-ready. Run #1 failed with 13 DRC violations, 10 open pairs and 5 unresolved jumper pairs. Run #2 is still in progress at capture.
- CAB-FENDER is NOT fabrication-ready. Run #325 and #341 failed; run #342 is still in progress at capture.
- No Gerber/Excellon package is approved.
- No physical 805 connector sample fit is complete.
- No final balanced/unbalanced line-level/headroom/noise bench test is complete.
- The +4 dBu/−10 dBV pad is a calculated candidate, not final calibrated hardware.
- The proposed wire jumper list is not installed copper until built and continuity-tested.
- No hardware measurements or system grounding sign-off are complete.
- SM57/MIC card work remains deferred until MAINBOARD and CAB-FENDER are closed.

# 8. Resume sequence

1. Read this R3.76 document first. Source commit: `46842f9eadc5f99b0c3d0fb94df13534e7a4a06b`.
2. Inspect MAINBOARD run #2 (`48062761311`) and CAB-FENDER run #342 (`48062761293`) and download their artifacts. Record exact DRC, open-pair and routing results.
3. If MAINBOARD run #2 still has violations, use the same-run DRC coordinates to adjust the generator/local routes; do not add dummy pads. Keep the jumper schedule grounded in actual DRC and THT pads.
4. If CAB run #342 still fails, inspect the first worker domain log and the saved board at the failure point. Do not revert to parent-process pcbnew reload. Keep all-or-nothing rollback.
5. Resolve J1 edge contact clearance with actual connector geometry and explicit user approval for any narrow rule exception.
6. Repeat full same-revision validation on both boards. Only release after zero unintended DRC errors, zero unconnected pairs beyond explicitly installed/continuity-tested THT jumpers, no vias, F.Cu-only and mechanical sign-off.
7. Keep writing a new complete canonical restore document every 15 minutes of active work, including exact commits, run IDs, source files, actual results, unresolved items and next steps.

---
End of R3.76 canonical restore record.
