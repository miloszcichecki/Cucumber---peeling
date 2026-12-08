# RESTORE MASTER R4.01 — 2026-12-08 — full stack-up correction / orientation hold

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous restore master: R4.00
Previous commit: `7d6343c009e12ba25c63b70dc256a9573fbb7f3f`
New mechanical analysis: `cabinet-simulators/pcb/MECHANICAL_STACKUP_AND_CARD_ORIENTATION_CONFLICT_R4.01_2026-12-08.md`

## Current confirmed data
- MAINBOARD PCB thickness: 1.6 mm.
- CAB-FENDER PCB Edge.Cuts: 58 × 175 mm.
- CAB-FENDER J1 edge-finger footprint is placed at (29,175) mm on the 58 mm-long Y=175 edge.
- This is consistent with a 53 mm-long 805 socket mating along the 58 mm short edge.
- If that edge is inserted downward into an upward-facing socket, the card's vertical extent is 175 mm.
- That cannot fit inside a 2U vertical internal envelope of about 86.5 mm.

## User-defined retainer and top clearance
- Aluminium retainer comb: 3 mm thick, approximately 30 mm wide.
- Notches: approximately 2 mm, no additional comb design requested.
- Clearance from comb top to inside top cover: 5 mm.

## Correct vertical stack equation
`Hreq = Cs + 1.6 + Hc - Di + Hk + 3 + 5`
where Cs is floor-to-lowest-solder clearance, Hc is connector height from MAINBOARD top to card seating datum, Di is card insertion depth, and Hk is vertical card dimension above inserted edge.

For intended 58 mm vertical card, preliminary remaining budget:
`Cs + (Hc - Di) <= 18.9 mm`
using nominal internal height 86.5 mm. This is before final tolerances.

If current J1 edge is inserted and Hk=175 mm, the 2U fit fails outright.

## Blocking issue
Earlier assumption said 58 mm vertical × 175 mm front-to-back. The actual KiCad card PCB has edge fingers on the 58 mm short edge. That is inconsistent with a 58 mm-tall card inserted from below into an upward-facing socket. Resolve card orientation / connector edge before any mechanical holes or production fit claim.

## Files
- `cabinet-simulators/pcb/MECHANICAL_STACKUP_AND_CARD_ORIENTATION_CONFLICT_R4.01_2026-12-08.md`: complete stack equation, conditional budgets, source geometry evidence and required resolution.
- `NOTCHED_RETAINER_4SLOT_INTERFACE_GAUGE_R0.1.scad`: historical prototype coupon only; not required for retainer design and not a production bar.

## Release status
- No PCB geometry, copper or routing changed.
- No MAINBOARD mounting holes added.
- 805 connector vertical datum and insertion depth not verified.
- Bottom solder clearance not yet dimensioned.
- Full 2U mechanical assembly **NOT PASSED**.
- Fabrication release **NOT AUTHORIZED**.
