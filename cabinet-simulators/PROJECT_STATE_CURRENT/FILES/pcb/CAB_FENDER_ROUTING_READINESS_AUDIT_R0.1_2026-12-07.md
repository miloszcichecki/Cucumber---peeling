# CAB-FENDER R0.7 TWO-COLUMN PLACEMENT / ROUTING AUDIT — 2026-12-07

## Controlling mechanical envelope
- Board outline is **58 × 175 mm**. The earlier 58 × 120 mm note was obsolete and is withdrawn.
- Five TLE2074AIN PDIP-14 packages and the controlled THT component manifest remain the electrical/package baseline.
- The design requirement is two side-by-side functional columns on one card: Twin on the left, Bassman on the right.
- U3 is the shared boundary package; its Twin and Bassman bypass capacitors remain on their respective sides.
- J1 is a placeholder for the purchased 2×8 edge-contact connector. Do not invent a connector family or substitute EDAC geometry.
- Mainboard 805 footprint: 3.96 mm contact pitch along each row and 5.04 mm pad-row spacing (nominal connector measurement 5.08 mm). The 5.04 mm value is the current PCB footprint datum.

## Required placement structure
- Twin column: x=2.5..25.0 mm, y=7..140 mm.
- Bassman column: x=33.0..55.5 mm, y=7..140 mm.
- Central seam: 8 mm for the shared U3 DIP14 and its two bypass capacitors.
- Shared supply components C37/C38/R68 are placed in the lower common power region.
- J1 connector datum remains at the card edge; no copper fingers or mechanical release until its actual dimensions are checked against the purchased part.

## Electrical and fabrication constraints
- Single-sided F.Cu only; no B.Cu tracks, no vias.
- Crossovers must be explicit insulated THT wire links and documented.
- Twin and Bassman signal nets remain isolated. Only +12V, -12V, PWR_0V and AGND are shared where the controlled netlist specifies.
- The placement generator is now the two-column partitioned generator used by CI. The older global-packing generator is not the active build path.
- Local links are only a routing start. Full signal and power routing, DRC clearance/short checks, unconnected-pad closure and final connector mechanics remain required before fabrication.

## Release gate
No fabrication release until the active two-column KiCad board has zero shorts and clearance violations, all required nets are routed or have documented insulated wire links, and J1 mechanics are verified against the actual purchased connector.
