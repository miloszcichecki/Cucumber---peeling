# PCB PRE-ROUTE ENGINEERING AUDIT R0.2 — 2026-12-07

Branch: `cab-fender-twin-bassman`  
Baseline: R3.46  
Purpose: record verified CAD blockers before replacing provisional placement with a functional layout. This is not a fabrication release.

## 1. Daughtercard: CAB-FENDER R0.7

Verified source inputs:
- `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv` (112 manifest rows including J1; 111 fitted components plus connector placeholder).
- `generate_cab_fender_placement.py`.
- `CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md`.

Current generated-board evidence:
- 120 × 58 mm provisional outline.
- 112 footprints placed.
- 0 tracks, 0 vias.
- Latest stored KiCad DRC report: 112 violations, dominated by silk overlap and silk-to-copper.
- The generator's MaxRects area packing is not the functional-zone arrangement required by the placement/ground plan. Components are scattered in arbitrary packing order; references overlap.
- The current J1 footprint is a generic 2×8, 2.54 mm header. This is explicitly only a placeholder and is incompatible with the selected HONGQIWEI 805 16P opposing-face card-edge socket.
- The physical pin map for TLE2074AIN is corrected in the manifest, but the generated placement does not constitute a complete schematic or proof of circuit connectivity.

Required action:
1. Replace area packing with deliberate signal-flow zoning: Twin LF/HP → Twin MFB bank → Twin summer/LP → Bassman LF/HP → Bassman MFB bank → Bassman summer/LP.
2. Place C27–C36 adjacent to the corresponding U1–U5 supply pins; place C37/C38 and R68 at power entry/star.
3. Reserve connector geometry until authoritative 805 dimensions/contact map and board thickness are verified.
4. Re-run KiCad CLI DRC and review actual silk/clearance results after each layout change.

## 2. MAINBOARD four-slot

Verified source inputs:
- `MAINBOARD_PAD_NETLIST_R0.1.csv`.
- `generate_mainboard_placement.py`.
- `MAINBOARD_4SLOT_SELECTOR_NETMAP_R0.1.md`.

Current generated-board evidence:
- 100 × 140 mm provisional outline.
- 20 provisional footprints.
- 0 tracks, 0 vias.
- Latest stored geometric DRC report: 0 geometry violations; 55 unconnected pads remain, as expected for unrouted placement.
- Four 805 connectors are still generic placeholders. Their footprint uses a guessed 53 × 8.7 mm body and guessed 3.96 mm row spacing, without mounting holes or validated solder-tail geometry.
- The 18-way selector harness footprint is generic; actual 2P8T selector model and terminal numbering are not frozen.
- The pad netlist is a logical allocation only. In particular, face-A / face-B contact numbering and how the actual 16 physical contacts map to the eight logical nets must be established from the real socket drawing/sample before copper routing.

Required action:
1. Confirm actual 805 contact/tail and mounting-hole map; then replace all four placeholders with one verified footprint.
2. Confirm selector manufacturer's part number and pin map; replace J_SEL placeholder.
3. Keep the existing selector isolation rule: BUFFER_OUT → Pole 1 common → selected slot input; Pole 2 common → selected slot output. Never fan BUFFER_OUT directly to all eight cabinet inputs.
4. Only after mechanical and connector maps are frozen, create complete schematic, route nets and validate ERC/DRC.

## 3. Release boundary

Neither board is routed or fabrication-ready. Do not generate toner-transfer copper artwork, drill files, or a production BOM from these provisional placements. A DRC report on an unrouted placement is diagnostic only and cannot be called a routing pass.

## 4. Immediate build validation

The existing `.github/workflows/cab-fender-kicad.yml` workflow is path-triggered by changes under `cabinet-simulators/pcb/`. This audit file intentionally triggers the current reproducible build so that both manifest validators and the KiCad placement generators are re-executed against the active branch. The workflow output is a placement diagnostic, not a fabrication release.
