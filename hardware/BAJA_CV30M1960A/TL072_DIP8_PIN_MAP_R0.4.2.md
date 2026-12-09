# BAJA CV30M1960A — dual-op-amp DIP-8 pin map

This file records package-level pin mapping only. It does not assert the circuit nets for any pin; those must be transcribed from the corrected schematic.

## Standard TL072 / OPA2134 / NE5532 / LM833 dual-op-amp DIP-8 mapping

| Pin | Function |
|---:|---|
| 1 | A output |
| 2 | A inverting input |
| 3 | A non-inverting input |
| 4 | V− / negative supply |
| 5 | B non-inverting input |
| 6 | B inverting input |
| 7 | B output |
| 8 | V+ / positive supply |

Verify the exact manufacturer's datasheet and package suffix for the selected part before final footprint/BOM release. Do not assume every possible substitute shares identical electrical limits merely because the package pinout is compatible.

## Four dual packages shown on the source Vero layout

- IC1: TL072-labelled on supplied Vero layout
- IC2: TL072-labelled on supplied Vero layout
- IC3: TL072-labelled on supplied Vero layout
- IC4: TL072-labelled on supplied Vero layout

Bajaman separately reports that the actual pedal prototype used four OPA2134 devices and says TL072, NE5532 and LM833 also work; TL062 is mentioned as a low-current option. Keep the prototype variant and the Vero-labelled variant distinct.

## Schematic section labels visible in the Rev.1 source

- IC1a, IC1b
- IC2a, IC2b
- IC3a, IC3b
- IC4a, IC4b

The stage-to-pin endpoint table is intentionally not populated yet. Each endpoint must be read from the corrected schematic, then cross-checked against the corrected Vero and cuts. Do not fill nets by assuming the stage labels map to pin numbers in numerical order.
