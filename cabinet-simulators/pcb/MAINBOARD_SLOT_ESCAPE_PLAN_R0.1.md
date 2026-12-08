# MAINBOARD slot escape / selector routing plan — R0.2
Date: 2026-12-08
Status: supersedes R0.1. All R0.1 selector throw coordinates and pole-1 input paths are obsolete.

## Current approved topology
- U6 BUFFER_OUT is a shared fanout bus to all module inputs: J_SLOT1–4 pads 4 and 6.
- Eight outputs remain separate: J_SLOTx pads 5 and 7.
- J_SEL pads 1–8 receive the eight outputs in order (Twin then Bassman for each slot).
- J_SEL.9 is the 1P8T output common and connects to OUTPUT.
- The 1P8T switch is break-before-make/non-shorting.
- AGND is not switched. Supply and reference rails remain direct card-edge distribution.

## Current route ownership
The MAINBOARD pad netlist and the same-run Freerouting pass are authoritative for the new routes. Do not reuse the R0.1 coordinate list, which routed eight input signals to the old 2P8T pole-1 throws.

The updated Freerouting pass must close:
1. U6 BUFFER_OUT, TP5 and all eight slot input pads as one net;
2. eight distinct slot output nets to J_SEL.1–J_SEL.8;
3. J_SEL.9, J_OUTPUT.1 and TP6 as the OUTPUT net.

All routing remains F.Cu-only with zero vias. Any crossover requiring a physical insulated jumper must be documented from the same-run DRC-derived schedule and continuity-tested after assembly.

## Release gate
Do not use the historical R0.1 pad coordinates, old J_SEL input throw map, or old jumper schedule. The current board remains NOT FOR FABRICATION until fresh KiCad DRC, F.Cu-only validation, jumper review, selector lug verification and edge-connector mechanical validation are complete.
