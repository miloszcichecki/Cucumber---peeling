# R31 — optional restoration footprint specification

- Reference: R31
- Default assembly: DNP / OPEN
- PCB presence: mandatory, two THT pads.
- Pad 1 net: IN_SW
- Pad 2 net: GND
- Installed restoration part: 1M5 axial resistor.
- Nominal lead pitch: 7.62 mm; nominal finished drill 1.8 mm (verify before fabrication).
- Silkscreen: R31 RESTORE 1M5 — OPEN=MOD
- BOM: optional/not fitted by default.
- Netlist: both pads and nets remain present when DNP.

Do not fit a 0-ohm wire jumper. That would short IN_SW to GND. Fit 1M5 to restore the original Rev.1 shunt.
