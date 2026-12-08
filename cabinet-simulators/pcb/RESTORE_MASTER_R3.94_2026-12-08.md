# RESTORE MASTER R3.94 — 2026-12-08 — mechanical audit and dimensional conflict isolated

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Checkpoint commit before this file: `e4a56fd6c05d99a48b8c271ad1a4d5f100bdae69`
Previous electrical checkpoint: `RESTORE_MASTER_R3.93_2026-12-08.md`

## Scope of R3.94

Mechanical review only. The R3.93 electrical candidate is preserved unchanged. No PCB copper, footprint placement, electrical topology, component values or manufacturing exports were modified.

New report:
- `MECHANICAL_AUDIT_R3.94_2026-12-08.md`

## Recovered approved mechanical constraints

- Four cards vertical, planes parallel to enclosure side walls and perpendicular to enclosure bottom/front panel.
- Cards insert/remove from above.
- Slot-axis pitch 26.6 mm; 25.0 mm clear between adjacent 1.6 mm card laminates.
- MAINBOARD candidate outline 140 x 170 mm.
- Slot centers: (24.0,137.0), (50.6,137.0), (77.2,137.0), (103.8,137.0) mm.
- CAB card hard envelope previously approved as 120 x 58 mm, with 5 mm mounting zone.
- One active F.Cu 1x8 card-finger row; opposite 805 spring row unused.

## Critical discrepancy found

The current branch file `CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb` has a 58 x 175 mm outline and populated placement extending to approximately Y=151 mm. This conflicts with the recovered 120 x 58 mm hard envelope. It cannot be fixed by changing Edge.Cuts alone.

Current J1 pads are 2.8 x 5.5 mm on 3.96 mm pitch, reaching the existing board edge. The 5.5 mm value is contact-pad length in the current PCB, not verified connector engagement depth.

MAINBOARD R0.3 has no chassis NPTH mounting-hole pattern. The exact 805 connector mounting pattern/height is not yet manufacturer-drawing verified. Full insertion-path clearance against all components, connector bodies, solder tails and cables remains OPEN.

## Status / release gate

- MAINBOARD electrical DRC: 0 violations, 0 unconnected pads, 0 footprint errors (R3.93).
- Mechanical release: OPEN.
- No guessed chassis-hole coordinates, tongue height, upper-guide height or final 805 footprint has been adopted.
- Do not use the R3.93 export package as final mechanical production release.
- Preserve the R3.93 electrical files until the card-envelope discrepancy is reconciled and mechanical checks are complete.

See `MECHANICAL_AUDIT_R3.94_2026-12-08.md` for the detailed audit and remaining checks.
