# RESTORE POINT — MAINBOARD R0.2 / C6E40AC
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Working branch: `cab-fender-twin-bassman`
Source checkpoint commit supplied by user: `c6e40ac75e4229bfee92c92d1ba3d819c68e0739`

## Purpose
This is a durable resume index for the Cabinet Simulator PCB work. It is not a fabrication-release declaration. Resume from the committed KiCad source files listed below; do not reconstruct the board from this note.

## Canonical physical sources
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.2.kicad_pcb` — native MAINBOARD KiCad PCB source, including the F.Cu-only routed candidate.
- `cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.2.txt` — placement and routing report.
- `cabinet-simulators/pcb/route_mainboard_slot_distribution_r02.py` — shared supply/reference bus routing script; C6E40AC changes the -12V and PWR_0V corridor ordering.
- `cabinet-simulators/pcb/route_mainboard_freerouting_r02.py` — F.Cu-only DSN/SES routing and import validation.
- `cabinet-simulators/pcb/MAINBOARD_FREEROUTING_LOG_R0.2.txt` — last committed Freerouting diagnostic log.

The current cabinet-card electrical baseline remains R0.7 as indexed by `cabinet-simulators/CAB_FENDER_CURRENT_BASELINE.md`. Do not substitute historical R0.5/R0.6 circuits.

## Verified state at this checkpoint
- MAINBOARD candidate outline: 140 × 170 mm; chassis holes and final connector order codes remain open.
- THT-only placement; intended copper routing is F.Cu only.
- Latest committed report records 483 F.Cu tracks, zero vias and zero non-F.Cu tracks after Freerouting import.
- Four cabinet slots have shared +12V, -12V, PWR_0V and AGND distribution routes.
- Footprint positions/orientations are checked by the routing script and must remain unchanged during automatic routing.
- The latest committed Freerouting log before the current rerun reports three remaining unconnected selector-output links: J_SLOT1-5 to J_SEL-1; J_SLOT2-7 to J_SEL-4; J_SLOT2-5 to J_SEL-3. Treat this as the previous diagnostic, not as the result of the current run.
- GitHub Actions run 48112579515 (MAINBOARD KiCad dual-input R0.2 build, run 37) was observed in progress at the time this restore point was written. Recheck its final status and artifacts before editing or declaring routing complete.

## Panel harness / connector decision (user clarification, 2026-12-08)
- LINE/INSTRUMENT selection and the 1P8T cabinet-output/speaker selection are external panel-mounted switches.
- Do not install the switches or plug-in connector headers on the MAINBOARD PCB.
- The PCB shall provide clearly labelled, mechanically robust THT solder points for the outgoing wires. No SMD and no improvised jumper links.
- For serviceability, any separable connection belongs in the accessible cable harness, preferably near the panel switch and away from the dense PCB area. Select a polarized, secure connector with a finger-operable release; it must unplug without tools, prying, or pulling on the wires.
- Connector family and pin count are not frozen. Do not select JST XA by default; the user specifically raised concern that a tight positive latch may be awkward to release in the crowded rack.
- Replace the current generic 1×N header placeholders used for panel harnesses with solder-only THT wire pads/eyelets in the PCB source after confirming the exact net/pin mapping. In particular inspect J_INST_IN, J_LINE_IN, J_MODE, J_SEL and any other external-panel harness footprints. Do not accidentally remove electrical nets or alter selector truth-table wiring while changing the physical termination method.

## Resume sequence
1. Check run 48112579515 status, jobs, artifacts and DRC/unconnected report. Preserve all artifacts.
2. Open the native MAINBOARD KiCad board and verify all selector-output links against the netlist and external 1P8T switch pinout.
3. Resolve remaining unconnected links with F.Cu-only routes; no vias, no second copper layer, no dummy/test parts, no footprint movement.
4. Replace generic panel harness header placeholders with labelled THT solder-only wire termination pads, retaining exact nets and pin order. Keep any detachable connector in the accessible harness, not on the PCB.
5. Run KiCad DRC/ERC and inspect actual unrouted count, clearance, track width, copper-to-edge, and all footprint/pad assignments. A router exit code of zero is not sufficient.
6. Generate and retain native KiCad sources, fabrication PDFs/plots, BOM, assembly/bring-up notes, and diagnostic reports before marking any board production-ready.
7. Save a new restore point after the next validated physical-source change and at least every 15–20 minutes of active work. A checkpoint must point to the actual committed KiCad files and record their exact commit ID; a prose-only note is not a completed engineering checkpoint.

## Non-negotiable project constraints
- Four cabinet cards, each carrying two independent speaker simulations (eight simulations total).
- One common four-slot cabinet backplane; do not multiply slot connector outputs per card or invent extra duplicate output pads.
- THT components and one-sided home-transfer PCB process; no bare SMD soldering.
- No unapproved circuit substitutions, dummy parts, improvised jumpers, or fabrication-release claims before DRC/ERC and physical checks.
- Keep this Cabinet Simulator project separate from the Twin Reverb AB763 amplifier reconstruction.
