# RESTORE MASTER R4.32 — 14 mm card insertion-axis height target

Date: 2026-12-08  
Repository: `miloszcichecki/Cucumber---peeling`  
Branch: `cab-fender-twin-bassman`

## Preserved board
- `MAINBOARD_VARIANT_2_TOPSIDE_CAP_CANDIDATE_R0.3_2026-12-08.kicad_pcb`
- Blob SHA: `9983284ebdcfcbdf30cfb34b6891d6157768b923`
- 38 footprints, 155 pads, 20 F.Cu segments, 0 vias, 0 zones.
- C5/C6 remain top-side THT laydown candidates. No tracks or jumpers were added in this checkpoint.

## Mechanical decision captured
- Target maximum MAINBOARD assembly height inside each true CAB-card insertion corridor: 14.0 mm above the MAINBOARD component-side surface.
- This is a local corridor rule, not a global board height cap.
- Components taller than 14 mm must be moved outside the insertion corridor; outside it, their complete 3D envelopes must clear CAB-card components on both faces.
- Low-profile components are not to be moved merely because their 2D footprints cross a card-plane projection.
- Card envelope record: 58 mm vertical × 175 mm front-to-back.
- Slot axes: X=24.0, 50.6, 77.2, 103.8 mm; Y=137 mm; pitch 26.6 mm.
- Provisional 805 seating stack in the existing 2U study: 16 mm socket projection + 2 mm tongue overtravel = 18 mm card lower-edge datum. Actual delivered connector projection remains unmeasured; the 14 mm target leaves 4 mm nominal margin under this provisional stack.

## Capacitor status
- C5/C6: top-side THT laydown, nominal 11.5 mm body height; below the 14 mm target.
- Keep this top-side arrangement as first choice. Do not default to underside mounting.
- Body-to-CAB-card component clearance remains unverified because the existing CAB R07 KiCad placement is 160×78 mm and is explicitly not a final 58×175 mm model.
- If top-side body clearance cannot be achieved, first explore relocation/rotation and reroute the four affected nets. Underside mounting is a later fallback requiring full stack measurement.

## Audit
- `MAINBOARD_CARD_INSERTION_ENVELOPE_AUDIT_R0.2_2026-12-08.md`
- This supersedes the prior R0.1 audit wording on height/corridor interpretation.

## Routing / release status
- Partial routing only: 20 F.Cu segments.
- No wire links implemented. Zero is the goal; up to six is only an emergency ceiling after routing/placement alternatives are exhausted.
- F.Cu only; no B.Cu/vias.
- No KiCad parser/DRC, final 58×175 CAB-card two-face 3D overlay, physical insertion test or fabrication release is claimed.
