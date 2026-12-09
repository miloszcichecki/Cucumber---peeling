# R043 THT placement draft — 2026-12-09

This is a new KiCad PCB draft generated from the currently available component reference inventory, because the user confirms no original populated Vero component-layout image exists and instructs us to base the layout on supplied source materials.

- Board outline: 100 x 125 mm provisional, expanded to allow workable THT component spacing; not claimed to match original Vero board outline.
- Footprints placed: 30 axial resistor positions, 24 radial/axial capacitor positions, 4 DIP-8 socket patterns, Q1 TO-92, S1 9-way off-board connection, S2/P1/P2 3-way terminal patterns, LED1, J1/J2 2-way, J3 3-way, R31 two-pad optional 1M5 restoration position.
- All pads are through-hole.
- Every pad currently has net 0 (unassigned); no copper tracks are routed.
- Footprints for S1/S2/P1/P2/J1/J2/J3 are generic terminal patterns, not verified purchased-part footprints.
- R31 pads are present as a 7.62 mm two-hole position; intended nets are pad1=IN_SW, pad2=GND, default DNP/open, fit 1M5 to restore Rev.1. In this initial placement-only draft these pads are not yet assigned to nets.
- The current file is a placement draft for mechanical review and continued electrical completion, not fabrication-ready.

Next engineering step: replace generic connector/pot/switch footprints with exact physical parts or agreed terminal blocks, bind each pad to the verified pin-node register, then route and run KiCad DRC/ERC.
