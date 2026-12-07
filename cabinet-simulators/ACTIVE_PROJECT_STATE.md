# ACTIVE PROJECT STATE — CAB-FENDER PCB PAIR + SM57

**Current restore point:** `RESTORE_CHECKPOINT_R3.64_2026-12-07.md`  
**Scope authority:** `ACTIVE_PROJECT_SCOPE_AND_RELEASE_ORDER_R3.36.md`  
**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `cab-fender-twin-bassman`

## Current decision
- MAINBOARD: continue verified non-805 routing only; latest generated board has 41 F.Cu segments, 0 vias, 0 geometric DRC violations, 41 unconnected pads and 0 footprint errors. Do not route 805-facing copper until physical mating connector is verified.
- CAB-FENDER: retain 58 × 120 mm outline and 5 mm top keepout. Partition validator now passes all 112 manifest rows and confirms disjoint Twin/Bassman signal nets, but current generator/placement remains global-packed and must be corrected before long routing. Latest diagnostic DRC: 0 geometric violations, 223 unconnected pads, 0 footprint errors.
- SM57: latest configured ngspice/XSPICE regression 47862460217 passed. Stability, internal quad-package crosstalk, physical parasitics, full tolerance corners and hardware checks remain open. The 1 Ω shared-rail stress case is deferred, not passed.
- Manufacturing: F.Cu only, no vias/B.Cu tracks/zones, THT parts and sockets, F.SilkS blank. No board is fabrication-ready.

## Active execution priorities (user-confirmed 2026-12-07; checkpoint R3.64)
1. **MAINBOARD:** finish all safe, verified non-805 routing and close remaining known local nets. Keep all 805-facing copper and selector throws isolated until the mating connector and pin geometry are verified.
2. **CAB-FENDER:** correct the physical partition and placement so Twin IN → complete Twin chain → Twin OUT and Bassman IN → complete Bassman chain → Bassman OUT remain two independent modules. Only +12V, -12V, PWR_0V and AGND are shared. Keep the 58 × 120 mm outline and 5 mm top keepout. U3 is one physical DIP14 with separate Twin and Bassman amplifier sections; it is a boundary package, not a shared signal stage.
3. **SM57:** continue stability/loop-gain, true quad-package crosstalk, physical parasitics, passive corners and hardware gates in parallel with the PCB work. Do not production-freeze prematurely.
4. Preserve completed results; do not restart completed electrical validation or overwrite the known-good baselines. Save restore points after meaningful validated stages.

