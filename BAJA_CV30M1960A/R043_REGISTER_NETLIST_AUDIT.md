# BAJA R0.4.3 — register-derived machine netlist

Generated from `R043_ACTIVE_PIN_NODE_REGISTER_DRAFT.csv` (blob b58a8e3), branch `restore/baja-master-20261209-2040`.

- Input endpoint rows: 172
- Unique references: 68
- Named nets: 47
- Terminals assigned to named nets: 171
- NC terminals excluded from nets: 1
- Duplicate (reference, terminal) keys: 0

## Included source corrections
- Q1: 2SK117 pins 1=D, 2=G, 3=S.
- IC1–IC4: TL072 DIP-8 physical pin mapping.
- S1: corrected Taiway lug map; no phantom power and no false 3–6 link.
- S2: logical SPDT PRE / COMMON / TUBE assignment; exact physical footprint remains unresolved.
- P2: 25kB rheostat, wiper strapped to MID_IN.
- R31: optional 1M5 restoration pads, DNP by default.
- XLR: balanced AC-coupled pins 2/3; pin 1 ground.

## Limitations — not fabrication release
This is a machine-readable connectivity export of the current logical register, not a fully native KiCad schematic-generated netlist. It does not prove that every endpoint assignment is electrically correct, nor that the PCB footprint pad numbers match these logical terminal labels. Exact physical S2 and pot/jack footprints, C23/C24 polarity and full schematic ERC/PCB DRC remain open. No routing or copper connectivity is implied.
