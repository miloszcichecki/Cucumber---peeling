# RESTORE MASTER R4.33 — corrected 50 × 200 mm CAB card envelope

Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Parent checkpoint: `122e6238989ba26bc6094c7239a683a3974522de`

## Preserved MAINBOARD candidate

- `MAINBOARD_VARIANT_2_TOPSIDE_CAP_CANDIDATE_R0.3_2026-12-08.kicad_pcb`
- Blob SHA: `9983284ebdcfcbdf30cfb34b6891d6157768b923`
- 38 footprints, 155 pads, 20 F.Cu segments, 0 vias, 0 zones.
- C5/C6 remain top-side THT laydown candidates.
- No new tracks or wire links are added by this checkpoint.
- This is a partial-routing candidate, not a fabrication-ready PCB.

## Binding mechanical correction

- CAB speaker card vertical height: **50.0 mm**.
- CAB speaker card front-to-back length: **200.0 mm**.
- The former 58 × 175 mm and 160 × 78 mm card/layout dimensions are invalid and removed from the active design tree.
- The MAINBOARD 140 × 170 mm outline is a separate PCB dimension and is not the card size.

## What remains valid

- MAINBOARD nominal board outline: 140 × 170 mm.
- Slot centre references currently encoded in MAINBOARD: X=24.0, 50.6, 77.2, 103.8 mm; Y=137.0 mm; pitch 26.6 mm.
- One physical external 1P8T selector, one 2×4 harness connector, approved pin remap, separate PWR_0V and AGND.
- F.Cu-only home-etch design intent; no B.Cu, vias or wire links.
- Track width and copper clearance rules in HOME_ETCH_MANUFACTURING_RULES remain applicable.
- C5/C6 top-side THT laydown remains the first placement option.

## Mechanical rules carried forward

- The 14.0 mm MAINBOARD height target applies only inside the true insertion corridor; it is not a board-wide height limit.
- Rebuild the CAB card at 50 × 200 mm and place components on both faces before deriving the actual insertion corridor.
- Reconfirm the 805 mating edge, connector orientation, card seating datum, insertion depth, movement and tolerances against the delivered connector or a controlled drawing.
- Taller MAINBOARD components outside the actual corridor must clear both faces of the corrected CAB card.
- Do not rely on the deleted 58 × 175 mm or 160 × 78 mm placement models or any clearance result derived from them.

## Next engineering action

1. Create the corrected 50 × 200 mm CAB card outline and two-face component placement.
2. Verify the 805 connector mating datum and insertion path.
3. Rebuild the MAINBOARD swept-volume/collision audit using that corrected assembly.
4. Continue MAINBOARD F.Cu routing from the preserved 20-segment candidate, preserving the 1.00 mm minimum width/clearance and preferring 1.20–1.50 mm or wider.
5. Keep wire links at zero as the goal; use them only after placement and one-layer routing alternatives are exhausted.

## Verification and release

- This checkpoint changes project documentation and removes obsolete card-placement artifacts; it does not change MAINBOARD copper geometry.
- No KiCad parser/DRC, corrected-card 3D overlay, physical insertion test, Gerber/plot review or toner-transfer validation is claimed.
- Not a fabrication release.
