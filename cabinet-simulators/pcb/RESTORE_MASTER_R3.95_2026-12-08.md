# RESTORE MASTER R3.95 — 2026-12-08 — coordinated mechanical audit

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous restore: corrected R3.94
Mechanical audit: `MECHANICAL_AUDIT_R3.95_2026-12-08.md`

## Preserved approved baseline

- CAB-FENDER card outline remains **58 x 175 mm**; no shortening, rotation or geometry edits made.
- MAINBOARD R0.3 candidate outline remains 140 x 170 mm.
- Four slot centres remain (24.0,137.0), (50.6,137.0), (77.2,137.0), (103.8,137.0) mm.
- Slot pitch remains 26.6 mm; nominal clear gap between 1.6 mm card laminates remains 25.0 mm.
- Single-sided F.Cu architecture and R3.93 electrical topology are preserved.

## R3.95 findings

- The card-bank note's vertical insertion geometry implies the 175 mm card axis is vertical, while the 2U requirements allow less than 60 mm usable card height. This is a critical unresolved axis-orientation/stack-up conflict. Do not change the approved card outline; resolve chassis X/Y/Z mapping first.
- MAINBOARD has no chassis NPTH mounting holes.
- HONGQIWEI 805 footprint remains a placeholder; seller dimensions are not a controlled drawing for the delivered part.
- Card seating, spring engagement, swept insertion clearance, top-retainer dimensions and 2U stack-up remain unverified.
- CAB-FENDER's current DRC report still lists 133 unconnected pads, separate from the mechanical audit.
- MAINBOARD R0.3 electrical DRC remains 0 violations, 0 unconnected pads and 0 footprint errors; mechanical release is not implied.

## Scope of this checkpoint

Documentation-only mechanical audit. No KiCad PCB, copper, footprints, electrical topology, component values or fabrication exports were changed.

## Release status

Mechanical production release: **HOLD** pending axis orientation, actual connector measurement, chassis mounting datum, insertion swept-volume check, top retention and 2U stack-up.

See `MECHANICAL_AUDIT_R3.95_2026-12-08.md` for findings and required actions.
