# ACTIVE RESTORE POINT R3.44 — expanded cabinet manifest connectivity audit

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
HEAD before this restore-point commit: `fa8af9a92041eee17be28bbd0041ad97aaed2c03`
Previous active checkpoint: R3.43.

## Cabinet PCB pair — priority and actual status

The deliverable remains the matched pair:
1. Twin + Bassman dual cabinet-simulation daughtercard.
2. Four-slot MAINBOARD/backplane.

No PSU PCB. Keep provisional ±12 V and PWR_0V. Preserve validated R0.7 filter values/topology unless approved and revalidated.

### Audits now PASS

File: `pcb/CABINET_PCB_PRE_CAD_SOURCE_AUDIT_R0.1.md`

Daughtercard:
- 112 component records, 112 unique references.
- Counts 68 R, 38 C, 5 TLE2074AIN DIP14, 1 J1 interface record.
- All passives map pads 1 and 2.
- U1–U5 each cover physical DIP14 pins 1–14 exactly once; pin 4=+12V and pin 11=-12V.
- J1 active logical face maps +12V, -12V, PWR_0V, IN_TWIN, TW_JACK, IN_BASS, BASS_JACK, AGND; opposite logical face 9–16 NC.
- C1/C14 input endpoints and R33/R67 output endpoints match intended circuit nets.
- 65 distinct net names; every functional net has at least two mapped pad endpoints. Only one-endpoint name is deliberate J1 NC range 9–16.

MAINBOARD:
- Four slot records.
- Identical eight-function Face A mapping for every slot.
- All eight Face B logical positions NC for every slot.

These are manifest/function-map checks only. They are not KiCad ERC/DRC, physical footprint/pad verification, routed copper connectivity, mechanical verification or fabrication readiness.

### Native PCB and release status — NOT DONE

There are still no native KiCad schematic or routed `.kicad_pcb` files in the repository. No `kicad-cli`, `pcbnew` or KiCad Python module is installed in this execution environment. No copper routes, KiCad ERC/DRC, verified connector mechanical footprint, drill output, mirrored 1:1 artwork, assembly drawings or manufacturing package exist.

### Next concrete cabinet PCB actions

1. Create native editable KiCad schematic and PCB source for the daughtercard from the audited 112-reference physical manifest and R0.7 circuit authority.
2. Create matching MAINBOARD schematic and PCB source from the four-slot function map and 2P8T selector net map.
3. Keep 805 footprints provisional until exact connector dimensions, contact numbering/orientation, board thickness and card-edge pad geometry are verified.
4. Verify exact selector switch part/pinout and harness connector before freezing MAINBOARD footprints.
5. Route copper on both boards as a coordinated pair and document all THT jumpers.
6. Verify pad-to-net copper connectivity, feedback loops, rails, AGND/PWR_0V separation and mechanical fit.
7. Run ERC/DRC in a real KiCad environment; then generate drill, mirrored 1:1 artwork, assembly drawings, BOM and fabrication notes.

## Microphone workstream — SM57 first fit

User-confirmed system plan is in `microphone/MICROPHONE_CARD_SM57_MD421_CONCEPT_R0.1.md` (content R0.5):
- Stage 1: one selected cabinet, one selected microphone (SM57 or MD 421), one position/axis manipulator set and one active MIC 1 path.
- Stage 2: two independent mic channels on the SAME microphone-simulation card; each feeds its own separate position/axis path on separate control card(s), with buffered cabinet fan-out.
- Stage 3: separate BLEND/MASTER/MONITOR module. MIC 1, MIC 2, SUM and MONITOR level controls must be independent.

SM57 files:
- `microphone/SM57_ON_AXIS_CHARACTERIZATION_R0.1.md`
- `microphone/SM57_ON_AXIS_DIGITIZED_APPROX_R0.1.csv`
- `microphone/SM57_ON_AXIS_FIT_XSPICE_R0.1.cir`

Official source: Shure SM57 User Guide v3.6 (2025-A), https://pubs.shure.com/view/guide/SM57/en-US.pdf. Published data: 40 Hz–15 kHz, cardioid, 310 Ω output impedance, -56 dBV/Pa (1.6 mV/Pa) sensitivity; typical response graph and polar plots; proximity effect described as +6 to +10 dB below 100 Hz at ~6 mm.

A preliminary graph digitization and four-section continuous-time fit (HP + two peaking sections + LP) were added. Fit RMS ≈0.73 dB including the out-of-band 18 kHz point. This is only a fit to approximate graph readings, not measured hardware performance.

- Analytical fit: PASS as mathematical curve fit.
- ngspice XSPICE deck execution: OPEN; no ngspice binary is available in this environment. User can run in browser ngspice 47.
- Physical active-filter circuit, op-amp macromodel validation, tolerances, noise/headroom and listening comparison: OPEN.
- Position/axis modelling is separate and not included in this on-axis fit.

## Workstream discipline

Continue SM57 analysis in parallel, without changing cabinet PCB electrical source artifacts. The cabinet PCB pair remains the immediate build priority. Do not claim fabrication readiness until every release gate passes.
