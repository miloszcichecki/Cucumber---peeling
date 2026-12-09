# BAJA CV30M1960A — restore checkpoint 20:50 CET

Parent: `restore/baja-master-20261209-2045`.

## Netlist artifacts added
- `BAJA_CV30M1960A_R043_REGISTER_NETLIST.xml`
- `BAJA_CV30M1960A_R043_NET_ENDPOINTS.csv`
- `R043_REGISTER_NETLIST_AUDIT.md`

## Structural validation
- 172 endpoint rows read from the active R0.4.3 register.
- 68 unique component references.
- 47 named nets with 171 assigned terminals.
- 1 explicit NC terminal (S1 lug 9), excluded from named nets.
- 0 duplicate (reference, terminal) keys.

## Status / release limits
This is a register-derived machine-readable connectivity export. It is not yet a native KiCad schematic-generated netlist and is not proof of electrical correctness. It preserves current corrected source decisions, but the independent Vero cross-check is not required for the final PCB and remains a source-audit reference only. Exact S2 and pot/jack physical footprints, C23/C24 polarity, schematic ERC, PCB pad-number matching, DRC and single-sided routing remain open. No manufacturing release is claimed.
