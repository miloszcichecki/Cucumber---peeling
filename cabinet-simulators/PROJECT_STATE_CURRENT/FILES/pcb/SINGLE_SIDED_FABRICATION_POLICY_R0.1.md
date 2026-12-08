# Cabinet Simulator PCB — single-sided fabrication policy R0.1

Date: 2026-12-07
Status: USER-CONFIRMED HARD CONSTRAINT

## Mandatory fabrication constraint
Every PCB in this project must be fabricated as a single-sided board. The user cannot reliably align two-sided toner-transfer artwork, so double-sided copper artwork, plated-through vias, and hidden backside routes are prohibited.

- Copper artwork: F.Cu only.
- B.Cu: no tracks, pads used as routing bridges, zones, or copper artwork.
- Vias: prohibited as an electrical routing method.
- Component mounting: THT preferred; IC sockets must be THT where serviceability requires socketed ICs.
- Crossovers: use explicit insulated wire links installed on the component side, with both endpoints on F.Cu pads. Record reference, net, endpoints, wire gauge/insulation, and approximate cut length in a jumper schedule.
- No undocumented component-lead crossovers or solder bridges.

KiCad may retain its standard internal two-copper-layer board-stack setting for file compatibility. That setting does NOT authorize B.Cu copper. The fabrication contract is verified from actual board objects and exported artwork: F.Cu only, zero B.Cu tracks/zones, and zero vias.

## Routing rules
- Preserve the functional signal-flow placement; do not revert to geometric/automatic packing.
- Keep high-impedance input and summing nodes short and away from output and switching harnesses.
- Route signal nets first, then local feedback loops, then power distribution and ground returns.
- Keep +12 V and -12 V separate from PWR_0V and AGND.
- Maintain the existing single-point AGND/PWR_0V bonding policy; do not create an unreviewed second bond.
- Use the established minimum trace/clearance design rules from the board-specific design plan. Widen power paths after current and thermal review.
- A jumper is acceptable only where the single-layer routing topology requires a crossover; minimize count but never replace a necessary crossing with an unsafe shared net.

## Board-specific dependencies
### CAB-FENDER
- Arrange the Twin signal path in consecutive functional zones: input/high-pass and low-frequency section, Twin MFB branches, Twin summer/low-pass, then output.
- Arrange the Bassman path similarly, keeping its low-frequency section, MFB branches, summer and output in signal-flow order.
- Place each IC's 100 nF bypass immediately at its supply pins. Keep bulk capacitors and the ground/star components at the power-entry region.
- The HONGQIWEI 805 connector copper interface remains provisional until the physical sample establishes contact tail geometry, row spacing, pin numbering, mounting and insertion dimensions.

### MAINBOARD
- Keep the existing functional placement; do not rearrange it merely to make the ratsnest look simpler.
- Route the input buffer locally, then the selector common/throw harness and slot interfaces as distinct nets.
- Preserve selector isolation: BUFFER_OUT goes only to Pole 1 common; selected Pole 1 throw feeds one card input. Pole 2 common is OUTPUT; each throw returns one card output. Never fan BUFFER_OUT directly to all card inputs.
- Route +12 V, -12 V and PWR_0V as separate distribution rails; AGND remains separate.
- The 805 physical pin map and 2P8T selector order code/pin map are still open. Do not release connector-facing copper until those interfaces are verified. Non-connector local sections may be routed and validated independently.

## Release gates
A board is not ready for toner transfer until all of the following exist:
1. Complete netlist with every pad accounted for.
2. F.Cu-only routed board, no B.Cu copper and no vias.
3. Explicit jumper schedule with unique IDs, nets, endpoints and wire lengths.
4. KiCad DRC review, with no unexplained unconnected pads or shorts.
5. Exported F.Cu artwork mirrored as required by the chosen transfer process, plus 1:1 drill/outline drawing.
6. Physical connector and switch interfaces verified against actual parts.
7. Print-scale check using a known dimension.

Placement-only builds and DRC on unrouted boards are diagnostic, not release evidence.
