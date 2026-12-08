# Variant 2 — toner-transfer copper-width and spacing policy R0.1
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Applies to: `MAINBOARD_VARIANT_2_PLACEMENT_BASE_R0.1_2026-12-08.kicad_pcb`

## User-confirmed fabrication priority

The numeric limits are hard lower bounds, not routing targets:
- F.Cu track width: **1.00 mm absolute minimum**.
- Copper edge-to-edge clearance: **1.00 mm absolute minimum**.
- Prefer wider tracks and larger clearances everywhere the geometry permits.
- Do not design the board around routinely running at either minimum.
- Do not trade width or clearance away merely to preserve the inherited placement. If necessary, move components, reorganize functional blocks, or revise the board outline (subject to the rack/mechanical envelope).

The user's principal concern is toner-transfer undercut/etching loss. Copper geometry must therefore be robust to transfer defects and lateral etch attack, not merely pass a nominal CAD clearance rule.

## Routing hierarchy

1. **Power entry and distribution:** size each rail from verified load/current and voltage-drop needs; use the widest practical copper corridors and generous spacing. Keep +12V, -12V, PWR_0V and AGND as separate nets. Never merge PWR_0V with AGND.
2. **High-current/return paths:** prioritize width and short, direct paths; avoid neck-downs and narrow bottlenecks.
3. **Audio signal paths:** use at least 1.00 mm, but make them wider where practical. Keep sensitive input paths away from switching/power return paths where geometry permits.
4. **Matched HOT/COLD paths:** preserve symmetry for LINE_HOT/LINE_HOT_AC and LINE_COLD/LINE_COLD_AC; do not make one leg needlessly narrower or longer.
5. **Eight selector feeds:** keep all eight signals electrically independent and route them to the preferred single 2×4 connector (two rows of four pins). Use two separate four-pin connectors only if the single 2×4 cannot be made mechanically and electrically sound; use four separate two-pin connectors only if both preceding arrangements fail.
6. **Local connections:** even short pad escapes must be checked for manufacturable width and copper separation; do not assume that a short neck-down is harmless.

## Geometry rules

- Avoid long parallel runs at the 1.00 mm minimum gap.
- Avoid narrow copper slivers, isolated islands, acute inside corners and sudden width reductions.
- Prefer smooth 45-degree bends and simple paths that are easy to transfer and etch.
- Do not route between tightly spaced THT pads where the required clearance cannot be maintained; escape sideways and reorganize placement if needed.
- Check track-to-pad and pad-to-pad copper clearances as well as track-to-track clearances. The 1.00 mm target applies wherever the actual pad geometry permits; any unavoidable fixed-pad exception must be identified explicitly, dimensioned and reviewed rather than silently waived.
- No B.Cu, vias or wire jumpers without the user's explicit approval.
- Do not use global widening on inherited copper. Variant 2 starts with zero tracks and requires a deliberate new routing plan.

## Required validation

Before any fabrication claim:
- Measure minimum and distribution of track widths, not just the design-rule minimum.
- Measure copper-edge clearances for track/track, track/pad and pad/pad.
- Report all exceptions with locations, nets, measured values and reason.
- Review narrow necks and long parallel sections manually.
- Run KiCad CLI parse and DRC on the exact candidate file.
- Review 3D/mechanical card insertion envelope and underside C5/C6 solder/body clearance.
- Produce a toner-transfer test coupon containing 1.00/1.00 mm and wider track/gap examples.

## Current known blockers (from R4.15 board and supporting scripts)

- The R4.15 Variant 2 PCB remains a placement base: 38 footprints, 0 track segments, 0 vias. It is not a fabrication file.
- The existing Variant 2 board was derived from the preserved Variant 1 electrical baseline. Its eight selector-feed nets exist, but the currently documented legacy placement/netlist uses a single 2x4 selector harness connector. The user's approved connector hierarchy is: (1) one 2×4 connector, two rows of four pins; (2) if that cannot fit/work, two separate four-pin connectors; (3) only if still necessary, four separate two-pin connectors. All options feed the same single external physical 1P8T selector. The existing Variant 2 board already contains one provisional 2×4 footprint, so retain it as the first candidate and test its full mating/cable envelope before considering fallbacks.
- The available R0.3 freerouting scripts target the older `MAINBOARD_4SLOT_PLACEMENT_R0.3.kicad_pcb` and use legacy 0.45 mm local routes / 0.50 mm copper-to-edge settings. They are not suitable as-is for Variant 2 or the user's 1.00/1.00 mm minimum.
- The available older placement scripts contain older connector/topology assumptions and must not be copied blindly into Variant 2.

## Next implementation order

1. Verify the existing J_SEL 2×4 pad map, connector footprint, mating cable part and full mechanical envelope against the one-selector architecture; only then evaluate the two-4P and four-2P fallbacks.
2. Re-plan physical placement around broad copper corridors, especially the four slot interfaces, the preferred 2×4 selector connector and its cable exit, power entry/distribution, audio input/output blocks and C5/C6 direct-solder lands.
3. Route the most constrained local networks first, then broad power/return paths, then audio paths and selector feeds.
4. Run independent geometry checks and KiCad DRC; revise placement rather than weakening the copper rules.
