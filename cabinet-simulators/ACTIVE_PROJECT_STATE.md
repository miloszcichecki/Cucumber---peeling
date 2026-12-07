# ACTIVE PROJECT STATE — CAB-FENDER PCB PAIR + SM57

**Current restore point:** `RESTORE_CHECKPOINT_R3.63_2026-12-07.md`  
**Scope authority:** `ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `cab-fender-twin-bassman`

## Current decision
- MAINBOARD: continue verified non-805 routing only; current last verified partial route is 41 F.Cu segments, 0 geometric DRC violations, 41 unconnected pads.
- CAB-FENDER: retain 58 × 120 mm outline and 5 mm top keepout; do not add long copper to current global-packed placement. Functional placement is not yet spatially grouped; see `pcb/CAB_FENDER_ROUTING_READINESS_AUDIT_R0.1_2026-12-07.md`.
- SM57: latest configured ngspice/XSPICE regression 47862460217 passed. Stability, internal quad-package crosstalk, physical parasitics, full tolerance corners and hardware checks remain open. The 1 Ω shared-rail stress case is deferred, not passed.
- Manufacturing: F.Cu only, no vias/B.Cu tracks/zones, THT parts and sockets, F.SilkS blank. No board is fabrication-ready.

## Resume order
1. Rework CAB-FENDER functional 2-D placement within 58 × 120 mm before routing.
2. Continue MAINBOARD only on verified geometry; keep 805-facing copper blocked until the physical connector is confirmed.
3. Close SM57 stability, true package crosstalk, tolerance and hardware gates.
4. Save restore points after meaningful validated stages and within 15–20 minutes of substantive work.
