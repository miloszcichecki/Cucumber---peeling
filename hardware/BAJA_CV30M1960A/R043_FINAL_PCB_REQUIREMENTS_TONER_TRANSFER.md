# BAJA R0.4.3 — final PCB fabrication requirements (user decision, 2026-12-09)

## PCB technology — binding
- This is a new, normally routed copper-trace PCB, not a Vero/stripboard/perfboard design.
- Intended fabrication is single-sided copper for home toner-transfer/etching.
- Through-hole components throughout; four TL072 devices in DIP-8 sockets.
- No SMD parts or SMD-only footprints.
- Copper tracks, pads, clearances, drill diameters and component spacing must be suitable for DIY toner transfer, hand drilling and soldering. Avoid hairline tracks and unmanufacturable annular rings.
- The supplied Vero layout and cut diagram are source references only for electrical topology and cross-checking. They are NOT the PCB geometry and must not be copied as tracks or pad positions.
- Produce separate KiCad schematic, board, netlist, fabrication copper PDF (mirrored toner-transfer view), drill/coordinate drawing, and assembly/reference PDF. The copper PDF must contain actual routed tracks and pads, not a Vero drawing or image trace.

## R31 / optional input shunt provision
- The original Rev.1 drawing shows R31=1M5 between IN_SW and GND; author correction says omit it from the fitted final circuit.
- Keep a THT R31 footprint provision, value 1M5, DNP by default, so the resistor can be installed later without PCB rework if the original circuit is to be restored.
- Add a separate two-pad solder-jumper footprint SJ1 in parallel between IN_SW and GND, OPEN by default, clearly labelled "SJ1: SHORTS INPUT TO GND".
- Important: closing SJ1 is NOT electrically equivalent to fitting R31=1M5. It hard-shorts the input signal to ground and mutes it. SJ1 is only a deliberate test/mute/strap option. To restore the original 1M5 shunt, populate R31; leave SJ1 open.
- No solder bridge, wire link or jumper is fitted by default. Both options remain visibly accessible.

## PCB release gates
1. Freeze electrical netlist and reference/value BOM.
2. Resolve every physical footprint and pin-1/polarity orientation from selected manufacturer drawings.
3. Run KiCad ERC and DRC; no unexplained errors.
4. Verify one-sided routing has no crossovers. Any unavoidable crossing must use a documented THT insulated wire link with two explicit pads; do not silently introduce a second copper layer.
5. Check toner-transfer minimum track/clearance and drill sizes.
6. Generate real copper artwork and inspect the mirrored print orientation.
7. Perform node-by-node continuity and power-off resistance checklist before first power-up.

No Vero/stripboard mapping is a PCB deliverable or a prerequisite for the new board. Vero is only a reference against the source schematic.
