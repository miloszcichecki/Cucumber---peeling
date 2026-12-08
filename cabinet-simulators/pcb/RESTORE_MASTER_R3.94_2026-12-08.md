# RESTORE MASTER R3.94 — 2026-12-08 — mechanical audit (corrected)

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Correction commit: `5d928dced665bbc07c91c34e479f901dcba1d043`
Previous electrical checkpoint: `RESTORE_MASTER_R3.93_2026-12-08.md`

## Authoritative mechanical dimensions and arrangement

- **CAB card outline: 58 x 175 mm — APPROVED.**
- The 120 x 58 mm value mentioned in the initial R3.94 audit was stale and erroneous. It is withdrawn and must not be used.
- Four cards are vertical and insert/remove from above.
- Four slot axes at MAINBOARD coordinates (24.0,137.0), (50.6,137.0), (77.2,137.0), (103.8,137.0) mm.
- Slot pitch: 26.6 mm.
- CAB card laminate: 1.6 mm; nominal adjacent-card free gap: 25.0 mm.
- MAINBOARD R0.3 candidate outline: 140 x 170 mm.
- One active F.Cu 1x8 finger row; opposite 805 spring row unused.
- Preserve single-sided F.Cu and R3.93 electrical topology.

## R3.94 scope

Mechanical audit only. R3.93 electrical PCB candidate and export files remain unchanged. The corrected detailed report is:
`MECHANICAL_AUDIT_R3.94_2026-12-08.md`

## Mechanical work still open

1. Add MAINBOARD chassis mounting holes using the actual rack mounting datum and verified clearances.
2. Verify delivered HONGQIWEI 805 dimensions and define card seating datum, contact engagement and exposed finger height. Existing copper pad length is 5.5 mm; it is not proof of actual engagement depth.
3. Check full swept insertion/removal path of the entire 58 x 175 mm card in all four slots against all MAINBOARD components, connector bodies, solder tails, plugs and wires.
4. Dimension the upper retaining bar/guide and its groove for 1.6 mm laminate plus sliding clearance and positive retention.
5. Verify the 2U enclosure stack-up and card top-edge clearance.
6. Re-run mechanical validation and KiCad DRC after changes.

## Release status

CAB card envelope 58 x 175 mm is approved and is not a discrepancy. Mechanical production release remains open only for mounting, connector engagement, insertion clearance, upper retention and enclosure stack-up. No PCB card-outline shortening is authorized or required.
