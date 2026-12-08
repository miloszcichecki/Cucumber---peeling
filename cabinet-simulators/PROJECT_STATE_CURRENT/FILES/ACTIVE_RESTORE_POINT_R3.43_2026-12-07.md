# ACTIVE RESTORE POINT R3.43 — SM57 first fit + cabinet PCB source audit

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
HEAD before this restore-point commit: `bddae8abc480d6a5721890a5d9c0248eef3f4b9b`
Previous active checkpoint: R3.42.

## 1. Cabinet PCB pair — still immediate priority

The matched deliverable remains:
1. Twin + Bassman dual cabinet-simulation daughtercard.
2. Four-slot MAINBOARD/backplane.

Do not design a PSU PCB. Keep provisional +12 V / PWR_0V / -12 V. Preserve the R0.7 cabinet filter topology and values unless user explicitly approves a change and the corresponding SPICE validation is rerun.

### New source audit result

File: `pcb/CABINET_PCB_PRE_CAD_SOURCE_AUDIT_R0.1.md`

- Daughtercard manifest: PASS, 112 unique refs (68 R, 38 C, 5 IC, 1 connector); passive pad maps, physical DIP14 pin mapping, supply pins, J1 logical mapping and selected endpoints all pass.
- MAINBOARD slot function map: PASS, four slots use identical Face A function mapping; Face B positions remain NC.
- This is a manifest/function-map audit only. It is not KiCad ERC/DRC, footprint validation, copper connectivity, mechanical verification or fabrication readiness.

### Native PCB status — NOT DONE

The repository PCB source tree still has no native KiCad schematic or routed `.kicad_pcb` files. The current execution environment has no `kicad-cli`, `pcbnew`, or KiCad Python module. No copper routing, ERC/DRC, verified mechanical footprint, drill output, mirrored 1:1 toner-transfer artwork or fabrication package exists.

### Next concrete cabinet PCB actions

1. Build native editable schematic and PCB source for the daughtercard from the audited 112-reference physical manifest and R0.7 circuit authority.
2. Build matching MAINBOARD schematic and PCB source from the four-slot function map and 2P8T selector net map.
3. Keep 805 connector footprints provisional and non-release until exact connector dimensions, contact numbering/orientation, board thickness and card-edge pad geometry are verified.
4. Verify exact selector switch part/pinout and harness connector before freezing MAINBOARD footprints.
5. Route copper for both boards as a coordinated pair; document any THT jumpers.
6. Verify pad-to-net copper connectivity, feedback paths, rail/ground separation and mechanical fit.
7. Run ERC/DRC in a real KiCad environment; only then generate drill, mirrored 1:1 copper artwork, assembly drawings and BOM/fabrication notes.

## 2. Microphone workstream — SM57 first characterization started

User-confirmed staged plan is recorded in `microphone/MICROPHONE_CARD_SM57_MD421_CONCEPT_R0.1.md` (content R0.5):
- Stage 1: one selected cabinet, one selected microphone model (SM57 or MD 421), one position/axis manipulator set, one active path MIC 1 OUT.
- Stage 2: MIC 1 and MIC 2 are two independent paths on the SAME microphone-simulation card; each has its own model selection and its own position/axis path on separate control card(s). Both receive the selected cabinet source through buffered fan-out. The second mic channel is not a second microphone-simulation card.
- Stage 3: separate BLEND/MASTER/MONITOR module. MIC 1, MIC 2, SUM and MONITOR level controls must be electrically independent.

### SM57 source/model files added

- `microphone/SM57_ON_AXIS_CHARACTERIZATION_R0.1.md`
- `microphone/SM57_ON_AXIS_DIGITIZED_APPROX_R0.1.csv`
- `microphone/SM57_ON_AXIS_FIT_XSPICE_R0.1.cir`

Primary source: official Shure SM57 User Guide v3.6 (2025-A), https://pubs.shure.com/view/guide/SM57/en-US.pdf

Published source facts: 40 Hz–15 kHz response, cardioid pattern, 310 Ω output impedance, -56 dBV/Pa (1.6 mV/Pa) open-circuit sensitivity. The guide publishes the typical response curve and polar plots; it also describes proximity effect (+6 to +10 dB below 100 Hz at approximately 6 mm).

A preliminary curve was visually digitized from the official graph and fitted with a continuous-time four-section behavioural transfer target (HP + two peaking sections + LP). Fit RMS is approximately 0.73 dB across all listed points, including the out-of-band 18 kHz roll-off point. This is a fit to approximate digitized graph points, not a physical measurement or hardware accuracy claim.

### SM57 validation state

- Official source review: PASS.
- Approximate graph digitization: preliminary; source graph is typical and not tabulated.
- Analytical transfer fit: PASS as a mathematical fit only.
- ngspice XSPICE deck execution: OPEN; no ngspice binary is available in this execution environment. Run in browser ngspice 47.
- Physical active-filter topology, real op-amp model, tolerance/corner validation, noise/headroom and listening comparison: OPEN.
- Position/axis response is deliberately not included in this first on-axis fit.

## 3. Workstream separation and release discipline

SM57 analysis must continue in parallel but must not interrupt or mutate cabinet PCB release artifacts. Cabinet PCB pair remains the priority. Do not mark any PCB fabrication-ready until all required native sources, copper, ERC/DRC, mechanical and manufacturing gates pass.
