# MAINBOARD — capacitor mounting and emergency wire-link policy R0.2

Date: 2026-12-08  
Repository: `miloszcichecki/Cucumber---peeling`  
Branch: `cab-fender-twin-bassman`

## C5/C6 mounting priority
1. First choice: mount C5/C6 on the component side of MAINBOARD, using their normal THT leads and a horizontal/laydown body orientation.
2. Check the real capacitor body dimensions, lead exit geometry, lead bends, solder fillets, adjacent component bodies, connector mating envelope and CAB-card insertion path.
3. Do not assume a clearance from a plan-view gap alone. Evaluate the complete physical stack and the card's full insertion/extraction sweep.
4. Only if the top-side arrangement cannot be made to fit, evaluate underside mounting. For underside mounting, measure the complete stack from the copper face to the CAB card and its connector, including bent leads, insulation, solder, body, tolerances and movement. The underside is not subject to a made-up 1 mm clearance rule; actual geometry governs.
5. Preserve the selected arrangement in the CAD footprint, assembly drawing and mechanical cross-section before fabrication release.

## Current top-side candidate
- PCB: `MAINBOARD_VARIANT_2_TOPSIDE_CAP_CANDIDATE_R0.3_2026-12-08.kicad_pcb`
- C5/C6: SR PASSIVES MPEM-4U7R20/100, 4.7 uF, 100 V, 20 mm lead pitch.
- Body dimensions from TME/SR PASSIVES: 22 × 11.5 × 19.6 mm.
- Laydown envelope: 19.6 × 22 mm footprint, 11.5 mm nominal height above PCB.
- THT pad candidate: 2.2 mm copper diameter, 1.0 mm drill, 20 mm pitch, F.Cu/F.Mask only.
- Candidate locations retained at C5 (35.6,64.0) and C6 (35.6,92.0) mm.
- This is not yet a mechanical pass: body-to-neighbour and CAB-card insertion clearances must be checked in the complete stack.

## Wire links — last resort
- First preference is a clean single-layer F.Cu route with sensible component placement and broad copper.
- If a route appears blocked, first investigate component rotation/relocation, endpoint remapping, alternate fanout and local board-layout changes.
- Only after these options reach a genuine dead end may a short insulated wire link be accepted to cross an unavoidable single-layer conflict.
- Six links is an emergency ceiling for this iteration, not a target, quota or pre-approved plan. Aim for zero.
- Never add a link just to save routing effort if a reasonable F.Cu solution exists.
- Any eventual link must have numbered endpoints, a documented physical path, insulation, strain relief and an assembly/continuity checklist.
- Keep audio links away from long parallel runs with power wiring. PWR_0V and AGND remain separate.

## Fabrication constraints
- Single-sided F.Cu copper only; no B.Cu copper, vias or plated-through assumptions.
- Tracks at least 1.00 mm; prefer 1.20–1.50 mm or wider.
- Copper-edge clearance at least 1.00 mm wherever practical; avoid narrow slivers and neck-downs.
- No routing between adjacent pads whose pad-edge gap is below 1.00 mm.
- Keep robust annular rings suitable for hand drilling and toner transfer.
