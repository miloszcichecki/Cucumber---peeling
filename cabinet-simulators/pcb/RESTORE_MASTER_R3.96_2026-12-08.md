# RESTORE MASTER R3.96 — 2026-12-08 — corrected daughtercard orientation

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous checkpoint: RESTORE MASTER R3.95
Mechanical audit: `MECHANICAL_AUDIT_R3.95_2026-12-08.md` (corrected findings, revision 3.96)
Card-bank geometry: `MAINBOARD_CARD_BANK_GEOMETRY_R0.2.md` (axis clarification revision R0.3)

## Binding mechanical orientation

- CAB-FENDER daughtercard outline remains **58 x 175 mm**.
- **58 mm is vertical (chassis Z).**
- **175 mm is front-to-back depth (chassis Y).**
- Daughtercard stands vertically, plane parallel to chassis YZ, lower 58 mm edge seated in an upward-facing edge socket on horizontal MAINBOARD.
- Cards insert downward from above and extract vertically upward after removing top cover and common aluminium retainer.
- This is the intended 2U arrangement. The previous R3.95 suggestion that 175 mm could be vertical is withdrawn as an error.
- No PCB outline, placement, copper, footprint, electrical topology or fabrication export has been changed in this correction.

## Preserved baseline

- MAINBOARD R0.3 candidate outline: 140 x 170 mm.
- Four slot centres: (24.0,137.0), (50.6,137.0), (77.2,137.0), (103.8,137.0) mm.
- Slot pitch 26.6 mm; nominal 25.0 mm clear gap between 1.6 mm card laminates.
- Single-sided F.Cu architecture and approved electrical topology preserved.
- CAB card J1: eight active edge fingers, nominal 3.96 mm pitch, 2.8 x 5.5 mm pads; connector engagement still requires physical verification.

## Mechanical status

- 2U card orientation: **CONFIRMED**.
- Actual 2U vertical stack-up (floor, standoffs, MAINBOARD, connector, seating depth, retainer, cover): **OPEN — MEASURE / VERIFY**.
- HONGQIWEI 805 exact part and seating geometry: **OPEN — HOLD**; seller dimensions are provisional only.
- MAINBOARD chassis mounting holes: **OPEN**.
- Full insertion/removal swept-volume check: **OPEN**.
- Top retention bar dimensions and extraction clearance: **OPEN**.
- Front-panel exclusion and rear cable bend radius: **OPEN**.
- CAB electrical completion: **OPEN — 133 unconnected pads in current R0.7 report**.
- MAINBOARD R0.3 electrical DRC: 0 violations, 0 unconnected pads, 0 footprint errors; does not imply mechanical release.

## Next mechanical work

1. Dimension the real 2U vertical stack-up using actual chassis and connector measurements.
2. Measure the delivered 805 connector and verify a 1:1 mating coupon before freezing the footprint.
3. Produce a coordinated assembly section and full card swept-volume check.
4. Derive MAINBOARD mounting holes from chassis datums, then check fasteners, component and cable clearances.
5. Dimension the shared top retainer and verify front/rear clearances.
6. Re-run mechanical validation and KiCad DRC after approved geometry changes.

No guessed chassis dimensions, mounting holes or connector details have been introduced.
