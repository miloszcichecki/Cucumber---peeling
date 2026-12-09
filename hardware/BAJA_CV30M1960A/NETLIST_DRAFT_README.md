# Register-derived KiCad netlist draft — NOT FOR FABRICATION

Generated 2026-12-10 from `R043_ACTIVE_PIN_NODE_REGISTER_DRAFT.csv` and `R043_MASTER_COMPONENT_INVENTORY_DRAFT.csv`.
This file is a connectivity interchange draft only. It is not a native `.kicad_sch`, not ERC-checked, and not an approved source netlist.

- 172 terminal assignments, 68 references, 48 nets.
- Known unresolved mismatch: R12 inventory calls it the corrected 12k right-hand series element, but the active register assigns R12 across IC3A_OUT–MID_IN, in parallel with P2. R14 is assigned MID_IN–IC4_N1. This netlist preserves the register literally and therefore preserves that unresolved conflict.
- Do not use this netlist to fabricate a PCB. Resolve R12/R14 and independently verify all endpoints against the original schematic first.
