# BAJA R0.4.3 — PCB footprint and copper assignment gate

Checkpoint branch: `restore/baja-master-20261209-1940`

## What is actually present

The current `BAJA_CV30M1960A_VERO_TRANSFER_R03.kicad_pcb` is a Vero copper-strip/cut geometry transfer only. It has board outline and B.Cu strip segments, but no component footprints, pads, net declarations, or electrical pad-to-track assignments. It is not a component PCB.

## Mandatory design intent for the next PCB build

- Preserve the existing 55.88 × 73.66 mm / 2.54 mm Vero grid as a reference only; do not assume copper strips are correct nets until every component terminal is mapped to a strip/hole and cut.
- Place all passive components as THT axial/radial footprints; TL072 devices in four DIP-8 sockets; Q1 TO-92 per Toshiba 2-5F1D pinout.
- R31 must have a physical two-pad THT footprint, pad 1=IN_SW, pad 2=GND, default DNP/open, with 1M5 restoration resistor. Never install a 0-ohm bridge.
- S1 Taiway FS 3P-1 is a 9-lug off-board footswitch connection unless the actual mechanical drawing confirms PCB mounting; represent it with a 9-way THT wire/header footprint or explicit terminal pads, not an invented switch body.
- S2 is only a logical SPDT ON-ON in the source register; exact manufacturer, body dimensions, terminal numbering and footprint are unresolved. Do not invent its physical pad map.
- P1/P2 potentiometer physical models, shaft/body orientation and terminal numbering are not fixed. P2 must preserve the wiper-to-end strap. Do not place a guessed footprint as manufacturing-ready.
- J1/J2 input/output jacks and J3 XLR are external chassis connectors in the source architecture; PCB wire terminals/pads require a defined connector/terminal-block model and mechanical interface.
- C23/C24 are 220uF output coupling capacitors; polarity and voltage rating remain unresolved pending DC operating-point confirmation.

## Release gate

A fully placed and routed KiCad board cannot be truthfully generated from the current assets without inventing S2/P1/P2/jack footprints and without the exact source Vero component-placement image. A blind route on top of the R03 strip geometry could short adjacent component nodes. The current R03 copper transfer has no electrical nets; assigning tracks by guessing would be unsafe.

## Current deliverable status

This checkpoint records the exact footprint and routing gate. No manufacturing-ready PCB is claimed. Next required input is the original Vero component-layout image (not just the cut map) and the exact physical part numbers/drawings for S2, P1, P2, and the board-side jack terminals. With those fixed, place all footprints, assign every pad to named nets, route the single copper layer and run KiCad ERC/DRC.
