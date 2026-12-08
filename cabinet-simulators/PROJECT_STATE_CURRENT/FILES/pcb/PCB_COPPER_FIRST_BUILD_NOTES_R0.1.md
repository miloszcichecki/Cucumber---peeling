# PCB build direction — copper-first / transfer-print R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`

## Manufacturing preference

The physical board artwork is copper-first. Do not spend scarce board area or toner-transfer resolution on reference designators, values, logos or decorative silkscreen. Keep component identifiers and values in the separate KiCad layout/assembly documentation (F.Fab and the placement report). F.SilkS is intentionally not used for this prototype.

## Fabrication layers

- F.Cu: the primary single-sided copper-transfer artwork (pads, tracks and any assigned copper zone).
- B.Cu: unused in the current home-etch design unless a later, explicit two-sided board revision is approved; do not assume plated vias.
- Edge.Cuts: mechanical outline after connector and mounting geometry are frozen.
- F.Fab: reference designators, component values and footprint outlines for assembly/layout viewing and PDF output; excluded from copper-transfer artwork.
- F.SilkS: intentionally blank; footprint silk graphics are moved to F.Fab by the generators.

## Routing order

1. Confirm connector pin maps, package footprints and board mechanical dimensions.
2. Route power rails and ground returns with widths chosen from current and temperature-rise limits.
3. Route signal nets by functional block, keeping high-impedance nodes short.
4. Use bottom-layer transitions only where necessary; keep via count and return-path interruptions low.
5. Add ground copper only after signal and power routing; define thermal reliefs and clearances.
6. Run KiCad DRC with zero unconnected pads, no shorts, no clearance violations and no board-edge violations.
7. Generate separate F.Cu/B.Cu/Edge.Cuts transfer PDFs at 1:1 with mirrored copper artwork and a separate F.Fab assembly/layout PDF.

## Current release boundary

The generated R0.1 files are component placements/ratsnest, not routed boards. They are useful for reviewing footprint geometry and pad/net assignment. They are not yet suitable for etching. The CAB-FENDER connector J1 and MAINBOARD slot sockets still include explicit mechanical placeholders; those interfaces must be frozen before final routing/fabrication.
