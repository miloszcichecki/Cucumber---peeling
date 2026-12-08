#!/usr/bin/env bash
set -euo pipefail

PCB="cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_R0.3.kicad_pcb"
DRC="cabinet-simulators/pcb/MAINBOARD_4SLOT_PLACEMENT_DRC_R0.3.txt"
OUT="cabinet-simulators/pcb/MAINBOARD_R0.3_EXPORTS"

test -f "$PCB"
mkdir -p "$OUT/GERBER" "$OUT/DRILL"

# Re-run DRC against the exact committed board before producing any outputs.
kicad-cli pcb drc --severity-all --exit-code-violations --output "$DRC" "$PCB"
python3 cabinet-simulators/pcb/validate_mainboard_drc_r03.py

# Standard, unmirrored fabrication Gerbers: one copper layer plus board outline.
kicad-cli pcb export gerbers \
  --layers F.Cu,Edge.Cuts \
  --use-drill-file-origin \
  --output "$OUT/GERBER" \
  "$PCB"

# Excellon drill data in millimetres, plated and non-plated holes separated.
kicad-cli pcb export drill \
  --format excellon \
  --drill-origin plot \
  --excellon-units mm \
  --excellon-separate-th \
  --generate-map \
  --map-format pdf \
  --output "$OUT/DRILL" \
  "$PCB"

# Mirrored 1:1 F.Cu artwork for home toner-transfer. The SVG page is fit to
# the exact board outline; printer scaling must remain 100% / actual size.
kicad-cli pcb export svg \
  --layers F.Cu,Edge.Cuts \
  --mirror \
  --fit-page-to-board \
  --exclude-drawing-sheet \
  --mode-single \
  --output "$OUT/MAINBOARD_R0.3_F_Cu_MIRRORED_1TO1.svg" \
  "$PCB"

# Non-mirrored counterpart for visual inspection only.
kicad-cli pcb export svg \
  --layers F.Cu,Edge.Cuts \
  --fit-page-to-board \
  --exclude-drawing-sheet \
  --mode-single \
  --output "$OUT/MAINBOARD_R0.3_F_Cu_VIEW_1TO1.svg" \
  "$PCB"

cat > "$OUT/PRINT_AND_FABRICATION_NOTES.txt" <<'EOF'
MAINBOARD R0.3 — DRC-clean electrical candidate export

BOARD OUTLINE: 140 x 170 mm candidate.
COPPER: F.Cu only. No B.Cu copper, no vias.
DRC: re-run on the exact board before export; zero DRC violations,
zero unconnected pads, zero footprint errors required.

HOME TONER TRANSFER:
- Use MAINBOARD_R0.3_F_Cu_MIRRORED_1TO1.svg.
- The SVG is mirrored already. Do not mirror it again.
- Print at 100% / Actual Size. Disable Fit to Page / Shrink to Printable Area.
- Measure the printed board outline: 140 mm x 170 mm before transferring.
- The non-mirrored *_VIEW_1TO1.svg is for visual inspection, not toner transfer.

PCB FABRICATION:
- GERBER contains F.Cu and Edge.Cuts only.
- DRILL contains Excellon files in millimetres and a drill map.
- Use the Gerbers and drill data only after mechanical connector and chassis
  review. The board currently has no rack mounting-hole pattern.
- J_SEL FCI 2x4 footprint and J_PWR_OUT MC 1.5 4P footprint are still
  candidate footprints pending physical mating/clearance confirmation.
- Do not order or etch as a production board until those mechanical checks,
  board mounting-hole design and final connector checks are completed.
EOF

test -s "$OUT/GERBER/MAINBOARD_4SLOT_PLACEMENT_R0.3-F_Cu.gbr" || find "$OUT/GERBER" -maxdepth 1 -type f -print
test -s "$OUT/MAINBOARD_R0.3_F_Cu_MIRRORED_1TO1.svg"
test -s "$OUT/MAINBOARD_R0.3_F_Cu_VIEW_1TO1.svg"
find "$OUT" -maxdepth 2 -type f -printf '%p %s bytes\n' | sort
