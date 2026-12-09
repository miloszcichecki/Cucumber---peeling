# R31 integration check — restore/baja-master-20261209-1845

- Active register rows: 172
- Normalized terminal rows: 172
- Duplicate (reference, terminal) keys in active register: 0
- R31 pads: 2
- R31 pad map: pad1 -> IN_SW; pad2 -> GND
- R31 default population: DNP/open; optional 1M5 restoration resistor.
- R31 PCB pads mandatory; pad 1 IN_SW, pad 2 GND.
- A 0R short is explicitly prohibited.

This is a register-integrity check. It does not claim that a PCB footprint has already been placed or that the physical Vero-derived PCB has been routed. The footprint specification is `R043_R31_OPTIONAL_RESTORATION_FOOTPRINT.md`.
