# MAINBOARD BUFFER_OUT → SELECTOR COMMON LINK — R0.1

Date: 2026-12-07  
Status: candidate route added to `route_mainboard_known_nets.py`; KiCad DRC validation pending.

## Purpose

The current MAINBOARD DRC showed a disconnected `BUFFER_OUT` route group:
- existing feedback-loop track endpoint at (6.20, 62.50) mm;
- existing J_SEL.1/TP5 spur track endpoint at (80.00, 48.41) mm.

Both are assigned to the same `BUFFER_OUT` net in `MAINBOARD_PAD_NETLIST_R0.1.csv`. The missing connection is from the U6 output/feedback node to the selector pole-1 common. It is not a slot-throw fanout.

## Candidate F.Cu path

Three 0.50 mm segments:
1. (80.00, 48.41) → (80.00, 58.00) mm
2. (80.00, 58.00) → (6.20, 58.00) mm
3. (6.20, 58.00) → (6.20, 62.50) mm

The route joins the existing selector-common spur at its first endpoint and the existing feedback-loop track at its final endpoint. It passes below the provisional J_SLOT2 body/pad field and remains clear of the OUTPUT trunk at x=94 mm. No footprint is moved and no connector-facing 805 pad is used as a routing reference.

## Validation gate

- KiCad DRC must show no new geometric violations.
- F.Cu-only validator must pass; no via or B.Cu track/zone is permitted.
- Confirm the DRC unconnected count decreases by one and the BUFFER_OUT track-to-track missing-connection entry disappears.
- If the DRC reports any collision or the missing connection remains, revert this candidate and do not call the route complete.

This document does not authorize fabrication. The HONGQIWEI 805 connector geometry and slot-facing copper remain provisional.


## R0.2 follow-up from CI run #313 — dangling spur diagnosis

The #313 MAINBOARD DRC reported one non-zero dangling BUFFER_OUT track: a 55.59 mm segment from (78.00,48.41) to (78.00,104.00). Inspection of the imported board showed that this vertical TP5 spur was disconnected at its upper endpoint. The old route definition also duplicated the selector-to-spur segment in two overlapping route calls, and its upper corridor passed beside the S4_BASSMAN_IN escape.

The live route_mainboard_known_nets.py has been revised (not yet validated at the time of this note) to create one unambiguous connected tree:

- J_SEL.1 (88.00,48.41) → (82.00,48.41) → (82.00,74.00) → (17.80,74.00) → (17.80,71.27), joining the existing BUFFER_OUT feedback loop.
- Branch from (82.00,74.00) → (78.00,74.00) → (78.00,104.00) → TP5.1 (88.00,104.00).

This keeps the TP5 spur below the crowded selector-pin escape corridor and avoids duplicating the upper segment. It remains a candidate until a fresh KiCad DRC confirms that the dangling-track warning disappears without creating any clearance violations. Do not remove the 55.59 mm track by itself; the TP5 branch must remain connected to BUFFER_OUT.
