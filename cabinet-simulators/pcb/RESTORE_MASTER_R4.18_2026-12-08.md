# RESTORE MASTER R4.18 — 2026-12-08 — selector pad-map verification

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Parent checkpoint: `79cf0f43d8afc6d0c5e79f3d77b426b3d70e131f`

## Confirmed connector hierarchy

1. Preferred: one 2×4 connector (two rows of four pins).
2. Fallback: two separate four-pin connectors, only if the 2×4 cannot be used.
3. Last resort: four separate two-pin connectors, only if the first two options fail.

All eight independent throws feed one external physical 1P8T selector. No additional selector is introduced.

## Preferred 2×4 candidate

- Amphenol FCI 75869-132LF, 8-position, double-row, 2.54 mm vertical THT header.
- Listed mating half: 71600-008LF.
- Existing Variant 2 J_SEL footprint at (120.0,86.5) mm.
- Courtyard 18.4 × 10.2 mm.
- Pad size 1.70 mm, drill 1.02 mm, pitch 2.54 mm.
- Fixed pad-edge gap 0.84 mm. No routing between pads; lateral escapes only.
- Preliminary planar clearances: 10.8 mm to right board edge and 6.2 mm to Slot 4 facing surface. Mated cable/IDC body, bend, extraction and strain relief still require 3D/mechanical verification.

## Pin assignment audit

The actual KiCad J_SEL footprint pad nets and `MAINBOARD_PAD_NETLIST_R0.3.csv` were compared pin-for-pin. All eight assignments match:
- One physical row: pins 1/3/5/7 = SLOT1/2/3/4_SIM_A_OUT.
- Opposite physical row: pins 2/4/6/8 = SLOT1/2/3/4_SIM_B_OUT.

No pad/net changes are needed for the preferred 2×4 option.

## Fabrication constraints remain

- F.Cu only.
- Track width ≥1.00 mm; wider preferred.
- Copper edge clearance ≥1.00 mm; larger preferred.
- No B.Cu, vias or wire jumpers without approval.
- Keep PWR_0V separate from AGND.
- Maintain 16.0 mm local CAB-card insertion-path height limit using full physical envelopes.
- C5/C6 remain direct-solder, no-drill lands on F.Cu underside as approved.

## Files / state

- Variant 1 R0.4 remains untouched.
- Variant 2 placement base remains 38 footprints, 0 track segments, 0 vias.
- Updated geometry note: `MAINBOARD_SELECTOR_CONNECTOR_GEOMETRY_CHECK_R0.1_2026-12-08.md`
- Updated wide-copper policy, Variant 2 placement note and mechanical/toner-transfer spec all state the same connector hierarchy.

## Next steps

1. Verify 71600-008LF and cable exit/strain-relief envelope in the rack assembly.
2. Keep J_SEL 2×4 if the mechanical envelope clears; only then consider fallbacks.
3. Continue placement and routing redesign for broad copper corridors.
4. Route all networks on F.Cu while retaining the user's 1.00/1.00 mm absolute minima and preferring wider copper and larger gaps.
5. Run KiCad CLI parse, DRC, 3D and insertion-sweep checks before any fabrication release.

**NOT FABRICATION READY.** No new copper routing was added. No KiCad DRC, 3D assembly or physical mating test was performed.
