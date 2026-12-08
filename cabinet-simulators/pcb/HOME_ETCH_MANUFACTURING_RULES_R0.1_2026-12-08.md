# Home-etch manufacturing rules — R0.1
Date: 2026-12-08
Project: Cabinet Simulator
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`

## Design intent
The boards are intended for single-sided home toner transfer and chemical etching, not industrial imaging/etching. CAD geometry must therefore include margin for toner pinholes, edge roughness, undercut and imperfect drilling.

## Rules for production PCB artwork
1. **Track width:** 1.00 mm absolute minimum. Prefer 1.20–1.50 mm on ordinary audio/control nets when layout allows. Use wider copper for power rails and longer runs.
2. **Copper-to-copper clearance:** 1.00 mm absolute minimum between copper edges. Prefer 1.20–1.50 mm where possible. Do not design long parallel runs at the minimum.
3. **No neck-downs:** do not taper a wide trace into a narrow bottleneck below 1.00 mm to squeeze through. Reposition blocks or use a wider path.
4. **No hairline copper:** remove tiny slivers, acute notches and narrow isolated islands. Avoid narrow acute-angle corners; use 45-degree or rounded transitions.
5. **Pad fanout:** leave enough room for a broad trace to leave the pad. Do not route between adjacent pads when their pad-edge gap is below 1.00 mm. A fixed pad gap under 1.00 mm is documented as a pad-geometry exception, not permission to route there.
6. **THT pads:** retain a robust annular ring and solder area. Never shrink pads solely to make a clearance number pass. Prefer pad diameters that leave at least 0.25–0.30 mm radial copper around the drilled hole, subject to the actual component lead and drill tolerance.
7. **Trace-to-pad joins:** use smooth, broad transitions. Where supported and validated in KiCad, teardrops may be used to reinforce the track/pad junction, but must not reduce the clearance to neighboring copper.
8. **No soldering onto narrow tracks as a planned repair:** solder component leads at their THT pads. Do not rely on a thin track as a solder terminal.
9. **One-sided constraint:** F.Cu only. No B.Cu, vias or wire links unless explicitly approved. The separately approved underboard C5/C6 solder-land construction remains its own exception.
10. **Routing priority:** if the rules cannot be met, move/reorder functional blocks or revise the board outline; do not silently relax the home-etch limits.

## Toner-transfer repair and inspection
- The marker/PCB resist pen is a **pre-etch correction tool** for visible toner gaps or scratches. Inspect the transferred image under strong light and magnification before etching; touch up only the defective resist line, let it dry according to its maker's instructions, then etch.
- A resist pen does not repair copper after etching. After etching, inspect both sides under magnification and use a multimeter for continuity and isolation checks.
- Do not accept a visually thin/porous track merely because it has continuity. A track with pinholes, severe undercut, a narrowed neck or lifting copper is rejected.
- If a copper track is broken after etching, do not build a solder blob on a narrow trace. The preferred repair is a short insulated wire link or a properly anchored tinned wire, but only where the single-sided architecture and project rules permit an explicitly documented repair.
- THT pad damage is more serious than a small track blemish: pad lifting or insufficient annular ring can compromise component retention. Replace/rework the board rather than relying on marker ink or a solder blob.

## Calibration coupon
Companion file: `TONER_TRANSFER_ETCH_TEST_COUPON_R0.1_2026-12-08.kicad_pcb`.
It includes:
- five pairs of 1.00 mm tracks with edge gaps 0.6, 0.8, 1.0, 1.2 and 1.5 mm (clearance ladder), separated vertically to prevent overlap;
- isolated track-width samples 0.8, 1.0, 1.2, 1.5 and 2.0 mm, separated vertically.
The 0.6/0.8 mm gaps and 0.8 mm trace are **test-only calibration features**, not production design permissions.
Print/transfer/etch the coupon using the same laminate, toner, paper, iron/press, exposure, etchant, temperature and agitation intended for the real boards. Check for shorts, opens, undercut and repeatability. Use the narrowest reliably reproduced dimensions only as evidence; project production rules remain 1.00 mm minimum width and clearance unless explicitly revised after repeatable coupon results.

## Status
These are design and process rules, not a validated manufacturing result. No physical coupon has yet been etched. No KiCad DRC or plot verification is claimed for the coupon file.
