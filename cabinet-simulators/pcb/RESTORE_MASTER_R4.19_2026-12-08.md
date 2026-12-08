# RESTORE MASTER R4.19 — 2026-12-08 — low-profile 2×4 IDC mating option

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Parent checkpoint: `4eae00787602743b099374f7f577dc36ac426b7e`

## Locked selector architecture and connector hierarchy

1. Preferred: one 2×4 connector, two rows of four pins.
2. Fallback: two separate four-pin connectors only if the 2×4 cannot be made mechanically/electrically sound.
3. Last resort: four separate two-pin connectors only if both preceding options fail.

All eight signals remain independent and feed one external physical 1P8T selector. CAB_SELECTED remains a separate common connection to MAINBOARD 2.

## Preferred PCB header

- Amphenol FCI 75869-132LF, 8-position double-row 2.54 mm vertical THT header.
- Existing Variant 2 footprint J_SEL at (120.0,86.5) mm.
- Courtyard 18.4 × 10.2 mm.
- Pad diameter 1.70 mm, drill 1.02 mm, pitch 2.54 mm.
- Fixed pad-edge gap 0.84 mm. No routing between adjacent pads; escape laterally.
- Pad map matches CSV pin-for-pin: row A pins 1/3/5/7 = Slot1/2/3/4 SIM_A; row B pins 2/4/6/8 = Slot1/2/3/4 SIM_B.

## Mating IDC receptacle options

- Standard-strain-relief option: Amphenol FCI 71600-008LF.
- Lower-profile option: Amphenol FCI **71600-208LF**, 8-position 2×4 IDC with low-profile strain relief.
- Amphenol drawing lists low-profile strain-relief profile height 14.8 mm max versus 16.8 mm max for standard strain relief.
- These are receptacle profile dimensions, not a verified total mated height above the PCB.
- The 71600 IDC receptacle family is for 28–30 AWG ribbon cable and is listed at 1 A continuous; treat the mated cable assembly as 1 A-rated unless its exact specification states otherwise.
- Low-profile 71600-208LF is the preferred mechanical candidate for 3D checking; no connector purchase or mechanical approval is implied.

## Preliminary board clearances

- Board outline: 140 × 170 mm.
- J_SEL courtyard: X=110.8…129.2 mm, Y=81.4…91.6 mm.
- Right-edge courtyard gap: 10.8 mm.
- Slot 4 facing surface to J_SEL courtyard: 6.2 mm planar distance.
- These distances do not validate the full mated plug/cable, cable bend, extraction or strain relief.

## Copper rules

- F.Cu only.
- Track width 1.00 mm absolute minimum; wider preferred.
- Copper edge clearance 1.00 mm absolute minimum; larger preferred.
- Do not route between J_SEL pads (fixed pad gap 0.84 mm).
- No B.Cu, vias or wire jumpers without approval.
- Keep PWR_0V and AGND separate.

## Board status

- Variant 1 R0.4 remains untouched.
- Variant 2 remains 38 footprints, 0 track segments, 0 vias.
- No new copper routing was added.
- No KiCad DRC, 3D assembly or physical mating test was performed.
- CAB-card local insertion path height limit remains 16.0 mm, checked using complete physical envelopes.

## Next steps

1. Add/import the exact 71600-208LF 3D model and verify its mated orientation with J_SEL.
2. Check ribbon-cable exit, bend radius, clamp/strain-relief and extraction clearance in the real rack.
3. If 2×4 clears, keep it; do not use fallback connector layouts.
4. Continue broad-copper block placement and F.Cu routing.
5. Run KiCad CLI parse, DRC, static copper geometry audit and full mechanical checks before fabrication.

**NOT FABRICATION READY.** The connector mating envelope is still under review and the Variant 2 board remains unrouted.
