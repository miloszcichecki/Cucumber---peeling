# RESTORE CHECKPOINT R3.55 — 2026-12-07

## Confirmed CI results

### CAB-FENDER / MAINBOARD KiCad build
Workflow run: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47838400400
Result: **SUCCESS**.
- Controlled CAB-FENDER physical netlist validator: passed.
- MAINBOARD selector-isolation / pad-netlist validator: passed.
- Both native KiCad placement generators ran successfully.
- F.Cu-only validator passed on both generated boards: no vias, no non-F.Cu tracks/zones.
- KiCad DRC geometry: 0 violations on both boards.
- This is NOT a routed-board pass. DRC still reports 226 unconnected pads on CAB-FENDER and 55 unconnected pads on MAINBOARD.
- Both boards contain zero copper tracks. Neither board is ready for etching.

### Placement audit finding — CAB-FENDER
The generated CAB-FENDER board still uses the MaxRects packing routine. The report confirms ICs and passives are grouped by footprint size/reference sorting, not by signal flow. Examples: U1–U5 are packed at the far left; many MFB capacitors are pushed into the bottom edge; passives for Bassman and Twin blocks are interleaved. This violates the approved functional-zone placement plan in `CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md`.
**Action:** do not route or release this generated placement. Replace MaxRects with deliberate block placement; if the 120 × 58 mm provisional envelope cannot contain sensible grouped placement with adequate wire-jumper/routing access, document the area shortfall and propose a larger envelope rather than squeezing the layout.

### MAINBOARD routing boundary
The current MAINBOARD placement is to remain unchanged, as requested. The 805 16P footprints and selector harness are still provisional placeholders. Exact HONGQIWEI socket tail map, pad row geometry, mounting holes, card thickness, edge-pad dimensions and insertion depth are not verified against a physical sample.
**Action:** preserve placement and selector isolation. Route only nets/regions whose physical pads and connector mapping are already authoritative; keep connector-facing copper provisional until the physical 805 sample is measured. Do not claim a complete board route while these data remain open.

## SM57
Workflow run: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47838291223
Last observed state: still building XSPICE-enabled ngspice 47; later simulation and A/B steps had not started. The corrected measurement-label parser is in the workflow commit, but no final regression result is available yet.
Preferred package candidate remains TI TLE2074AIN PDIP-14 in ordinary THT sockets. OPA1656 remains a comparison candidate only; the numerical A/B run is not a target-response, noise, headroom or stability sign-off.

## Single-sided manufacturing rules remain mandatory
- Copper only on F.Cu.
- No B.Cu tracks/zones and no vias.
- Any crossover must be an explicit insulated THT wire jumper with documented net, endpoints and wire length.
- Prefer THT components; no bare SMD footprint as default.
- Keep silkscreen out of toner-transfer copper artwork; assembly/layout drawing is separate.

## Immediate next work
1. Replace CAB-FENDER MaxRects placement with signal-flow functional zones and rerun KiCad DRC/placement diagnostics.
2. Keep MAINBOARD component coordinates unchanged; prepare a net-by-net route plan, marking connector-dependent routes as blocked pending physical 805 measurement.
3. Once the SM57 workflow finishes, inspect logs/artifacts and resolve any real model/parser errors before interpreting A/B results.
4. Never equate zero geometric DRC violations with electrical connectivity or fabrication readiness.
