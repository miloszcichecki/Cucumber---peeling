# RESTORE CHECKPOINT R3.54 — 2026-12-07

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Baseline HEAD at checkpoint creation: `3d539c57d45e86a5e350be7bb8c9adcf63458ae8`

## User-confirmed hard constraints
- Every PCB must be single-sided. F.Cu only; no B.Cu routing, no plated vias, no two-sided toner-transfer alignment.
- Crossovers must be explicit insulated THT wire links and listed in a jumper schedule.
- SM57 op-amps must be socketable THT DIP parts in ordinary IC sockets. A ready-assembled SOIC-to-DIP adapter is acceptable only if commercially purchasable; no user SMD soldering requirement.
- Prefer THT components; F.SilkS is not required for toner-transfer copper artwork.

## Changes committed
- `SINGLE_SIDED_FABRICATION_POLICY_R0.1.md`: mandatory F.Cu-only fabrication policy, wire-link rules, board-specific restrictions and release gates.
- `validate_single_sided_boards.py`: KiCad pcbnew validation that rejects vias and non-F.Cu tracks/zones.
- `cab-fender-kicad.yml`: invokes the single-sided validator after generating both provisional boards.
- Both placement generators now state the F.Cu-only intent and document that their current output is unrouted.
- `SM57_OPAMP_PACKAGE_AND_SOCKET_DECISION_R0.1.md`: THT DIP socket requirement; TLE2074AIN PDIP14 is the preferred package candidate pending full electrical closure.
- SM57 A/B parser now maps frequency measurement names to the actual ngspice deck labels (20, 100, 1k, 5360, 10513, 15k, 18k).

## Validation status at checkpoint
- CAB-FENDER KiCad placement workflow run `47838224777` succeeded for the generator single-sided-intent changes before the dedicated validator was added.
- CAB-FENDER run `47838400400` is in progress with the single-sided validator included; do not claim PASS until complete.
- SM57 run `47838291223` is in progress with the corrected measurement-name mapping; do not claim A/B PASS until complete.
- Earlier A/B failures were parser/measurement-name failures, not demonstrated circuit-response mismatches. The A/B comparison remains only an equivalence check, not full microphone response validation.

## PCB status — explicitly NOT routed
- CAB-FENDER: the existing 120 x 58 mm MaxRects placement remains provisional and still needs deliberate functional-zone placement according to `CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md`. It has no tracks or vias.
- MAINBOARD: preserve the existing provisional component placement. It has no tracks or vias. The 805 socket contact/tail geometry and physical pin numbering remain unverified; 2P8T selector part and pin map also remain open.
- Existing DRC counts (CAB-FENDER 226 unconnected pads; MAINBOARD 55 unconnected pads) belong to the earlier unrouted placement and are not release checks.
- Do not generate toner-transfer artwork, Gerbers or drill release until full single-sided routing, jumper schedule, DRC and connector verification are complete.

## Next actions
1. Inspect completion/logs for runs `47838400400` (PCB) and `47838291223` (SM57).
2. Replace CAB-FENDER automatic MaxRects placement with signal-flow functional zones:
   Twin LF chain → Twin MFB bank → Twin summer/LP/output → Bassman LF chain → Bassman MFB bank → Bassman summer/LP/output.
3. Route CAB-FENDER on F.Cu only; minimize and document insulated wire crossovers. Keep R68 as the sole AGND/PWR_0V bond and keep decouplers close to IC supply pins.
4. Route MAINBOARD local power, input buffer and selector harness as isolated nets, preserving the 2P8T isolation. Do not route 805 mating copper until physical socket measurements are available.
5. Produce per-board jumper schedules and run F.Cu-only validation plus KiCad DRC.
6. Continue SM57 response-target correlation, headroom, noise integration and stability/ringing tests before freezing the op-amp.

No PCB is fabrication-ready at this checkpoint.
