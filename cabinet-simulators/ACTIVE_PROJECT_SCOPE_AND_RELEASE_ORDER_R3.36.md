# CABINET SIMULATOR — ACTIVE PROJECT SCOPE AND RELEASE ORDER

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Authority: user instruction 2026-12-07. This file supersedes the earlier PSU-first interpretation and the two preliminary PSU-board documents as an active work plan.

## 1. User's actual instruction — controlling

The immediate deliverable is **two complete, buildable PCB designs**:
1. the first dual cabinet-simulation card: Fender Twin 2×12 + Bassman 4×10;
2. the cabinet MAINBOARD/backplane that hosts/selects cabinet cards.

Both boards must be finished as a matched pair, with the files needed to inspect, print, procure parts, drill and etch/assemble. A bare cabinet card or a bare MAINBOARD is not considered a useful completed deliverable.

Do not divert current work into designing a PSU PCB or selecting/buying a DC/DC converter. The power-source question is deliberately deferred and may be reconsidered later. Preserve the provisional ±12 V design interface on both PCBs so the supply can be finalized after the other system boards exist.

The boards need not make a complete working audio chain by themselves. The user intends to develop at least one microphone card and the associated manipulation/control boards afterwards. Only when those additional boards exist will the complete system be assembled and powered as a whole. This does not excuse unfinished PCB work on the cabinet card or cabinet MAINBOARD.

## 2. Required release package for BOTH PCBs

For each board, the final deliverable must include:
- native editable KiCad project files: schematic and PCB;
- complete component-to-footprint mapping and netlist;
- final BOM with ordinary, obtainable parts and practical tolerances;
- PCB placement and fully routed copper, with documented jumpers if single-sided;
- ERC/DRC reports and resolution of all relevant errors;
- board outline, drill file, copper artwork at true 1:1 scale;
- separate top/component-side and bottom/copper-side print files as appropriate;
- mirrored toner-transfer artwork, clearly labelled with side and scale;
- assembly/placement drawing and connector pinout;
- fabrication notes: copper side, board thickness, drill sizes, minimum track/clearance, jumper wire details;
- a single authoritative restore point linking every source file and recording what is PASS, OPEN, or NOT DONE.

No board may be called complete merely because a placement CSV, netlist, SPICE deck or preliminary design note exists. No fabrication-ready claim without actual routing and checks.

## 3. Cabinet card electrical authority

- Preserve the validated R0.7 Twin/Bassman network values and topology.
- Use the TI TLE2074AIN PDIP14 package allocation already documented.
- THT passives and DIP sockets preferred.
- Preserve the 680 Ω series isolator on each cabinet output.
- Preserve the separate +12V, -12V, PWR_0V and AGND conductors and the current ground-star decision only after reviewing the complete system grounding scheme.
- Do not silently alter the filter values to make placement easier. Any circuit change requires the corresponding validation to be rerun.
- Existing R0.7 CSV is a source manifest, not a routed PCB or fabrication package.

## 4. Cabinet MAINBOARD authority

- MAINBOARD is the cabinet-card backplane and selector/interface board, not a PSU PCB.
- Reserve four physical dual-simulation cabinet-card positions.
- One 1P8T break-before-make selector selects among the eight cabinet-module outputs only.
- First card provides selector positions 1 (Twin) and 2 (Bassman); positions 3–8 remain reserved/open.
- Keep the central high-impedance input buffer and 1 MΩ input impedance as previously specified, subject to real-device validation.
- Distribute U6 BUFFER_OUT to all eight module inputs in parallel; select only one of the eight independent outputs with the 1P8T switch and route it directly to OUTPUT. Do not add a shared post-selector buffer.
- Preserve the cabinet card 2×8 logical interface and separate AGND/PWR_0V treatment.
- MAINBOARD receives provisional +12V / PWR_0V / -12V through a three-position THT screw terminal from a future/externally selected supply. Pin order 1=+12V, 2=PWR_0V, 3=-12V. This is a board interface requirement, not an instruction to design the PSU PCB now.
- Exact connector and mechanical dimensions must be checked against a real datasheet before final copper artwork.

## 5. Power scope — deferred

The existing adapter is marked adjustable 3–12 V DC, 1200 mA, 15 W. Its exact current-versus-voltage capability is unknown. Do not infer more than the label guarantees. Do not choose a converter, design a PSU PCB, or make the current PCB work dependent on buying a symmetric PSU now.

Keep the analogue rails provisionally ±12 V. Provide the specified screw-terminal interface and suitable board-entry decoupling. Before full-system power-up, revisit total simultaneous load, negative-rail generation, ripple/noise, current margin, startup and thermal checks. This is a later system-integration gate.

## 6. Subsequent project order

After the two cabinet PCBs are complete:
1. develop at least one microphone-model card;
2. develop the microphone manipulation/control paths and required selectors;
3. define the corresponding mainboard/backplane and interconnect;
4. only then close the full system power architecture and assemble/commission the whole system.

Do not start later board families while the two cabinet PCBs remain unfinished unless the user explicitly changes priority.

## 7. Single-source-of-truth / restore discipline

- Always resume from the latest file named `ACTIVE_RESTORE_POINT_*.md` linked by `ACTIVE_PROJECT_STATE.md`.
- Treat older restore points as historical records only. Never combine values from older revisions with the current source files.
- Each restore point must record the exact Git branch and HEAD commit, authoritative source paths, changed files, validation results, open blockers and next concrete action.
- When a source file is superseded, state that explicitly in the new restore point; do not delete useful historical evidence.
- Every PCB change must be accompanied by updated source mapping, BOM, reports and restore point in the same work package.
- Distinguish strictly: analytical PASS, SPICE PASS, ERC PASS, DRC PASS, routed, print-ready, fabrication-ready and physically tested. These are not interchangeable statuses.

## 8. Present repository reality at start of R3.36

At branch HEAD before this checkpoint:
- R0.7 circuit deck, TI TLE2074 deck R0.4, component manifest CSV and preliminary placement/ground plan exist.
- Preliminary MAINBOARD functional definition exists.
- The previous automatic placement generator is a rough deterministic placement prototype; it is not a routed board.
- No native KiCad schematic or routed KiCad PCB files were found in the repository tree.
- No verified ERC/DRC, drill, Gerber, SVG/PDF toner-transfer artwork or fabrication-ready package was found.
- The KiCad Python module/CLI was not available in the current execution environment when checked.
- The earlier PSU board documents are retained as historical/preliminary work but are outside the current deliverable scope. Do not continue PSU PCB design now.

This state is intentionally explicit so future conversations do not mistake documentation for finished PCB files.
