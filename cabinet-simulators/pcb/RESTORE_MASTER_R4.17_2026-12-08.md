# RESTORE MASTER R4.17 — 2026-12-08 — preferred single 2×4 selector connector

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Prior checkpoint: R4.16 (corrected selector hierarchy)
Latest engineering note commit: `7a2ee1a5f62834c55f5d17456a26b4a16b2728d0`

## User-confirmed design rules

### Copper / toner transfer
- F.Cu track width: 1.00 mm absolute minimum, not a target; wider is better.
- Copper edge-to-edge clearance: 1.00 mm absolute minimum, not a target; larger is better.
- Plan for toner-transfer defects and lateral etch undercut.
- Avoid narrow necks, long minimum-gap parallels, slivers and isolated copper islands.
- Do not use B.Cu, vias or jumpers without explicit approval.
- Keep PWR_0V and AGND separate.

### Selector connector hierarchy
1. Preferred: one connector with 2 rows × 4 pins (2×4).
2. Fallback only if the 2×4 is not mechanically/electrically viable: two separate four-pin connectors.
3. Last resort only if the preceding options fail: four separate two-pin connectors.
- One external physical 1P8T selector only.
- Eight selector-feed nets remain independent until that selector.
- CAB_SELECTED is the separate selector-common connection to MAINBOARD 2.

## Current preferred connector candidate and calculation

- Amphenol FCI 75869-132LF, 8-position double-row 2.54 mm vertical THT header.
- Listed mating half: 71600-008LF.
- Existing Variant 2 footprint reference J_SEL is already the 2×4 candidate at (120.0,86.5) mm.
- Candidate courtyard: 18.4 × 10.2 mm.
- Candidate pad drill: 1.02 mm; pad diameter: 1.70 mm.
- Fixed adjacent pad-edge gap: 2.54 − 1.70 = 0.84 mm. Do not route between adjacent pads; escape laterally and preserve 1.00 mm track width / 1.00 mm track-edge clearance on all routes.
- Preliminary planar clearances: 10.8 mm from courtyard to right board edge; 6.2 mm from Slot 4 facing surface to courtyard. These do not prove cable/mating connector clearance.
- Existing pad map: row A pins 1/3/5/7 = Slot1/2/3/4 SIM_A; row B pins 2/4/6/8 = Slot1/2/3/4 SIM_B.

See `MAINBOARD_SELECTOR_CONNECTOR_GEOMETRY_CHECK_R0.1_2026-12-08.md` for the calculation and outstanding mating-cable checks.

## Preserved files / board status

- Variant 1 `MAINBOARD_4SLOT_MOUNTING_CANDIDATE_R0.4.kicad_pcb` remains untouched.
- Variant 2 `MAINBOARD_VARIANT_2_PLACEMENT_BASE_R0.1_2026-12-08.kicad_pcb` remains the current placement base.
- Variant 2 remains 38 footprints, 0 track segments, 0 vias.
- The preferred J_SEL 2×4 footprint already exists in Variant 2. Do not replace it with two or four connectors unless the mating cable/mechanical checks demonstrate a real conflict.
- C5/C6 direct-solder lands remain underboard, no holes, F.Cu only, as previously approved.
- CAB-card local insertion path height limit remains 16.0 mm and applies to complete physical envelopes.

## Corrected / added documentation

- `VARIANT_2_WIDE_COPPER_TONER_TRANSFER_POLICY_R0.1_2026-12-08.md`
- `MAINBOARD_VARIANT_2_PLACEMENT_BASE_R0.1_2026-12-08.md`
- `MAINBOARD_TONER_TRANSFER_AND_CARD_EDGE_CLEARANCE_SPEC_R0.1_2026-12-08.md`
- `MAINBOARD_SELECTOR_CONNECTOR_GEOMETRY_CHECK_R0.1_2026-12-08.md`

## Next work

1. Confirm the physical 71600-008LF mating receptacle/cable envelope and strain relief against the rack and slot-4 insertion corridor.
2. Keep J_SEL 2×4 if it clears; evaluate fallbacks only if it does not.
3. Re-plan power, audio and selector blocks to maximize track width and copper spacing.
4. Route +12V, -12V, PWR_0V, AGND, CAB_INPUT, balanced line conditioning and all eight selector feeds on F.Cu only.
5. Verify C5/C6 pad escapes and HOT/COLD symmetry.
6. Run independent copper width/clearance checks, KiCad CLI parse and DRC, and 3D assembly/mechanical review.

## Validation status

**NOT FABRICATION READY.** No new copper routing was added in this checkpoint. The connector geometry calculation is preliminary and does not include the mating plug/cable 3D envelope. No KiCad DRC, 3D collision check, physical fit test or toner-transfer coupon test has been completed.
