# OPA1679 SOIC-14 pinout audit — R0.1

**Device/package:** TI OPA1679, SOIC-14 (D), top view.  
**Primary source:** TI datasheet SBOS855E, Rev. E, December 2022, Figure 5-5 and Pin Functions table, page 5.  
**Official PDF:** https://www.ti.com/lit/ds/symlink/opa1679.pdf

## Verified physical pin mapping

| Pin | Function |
|---:|---|
| 1 | OUT A |
| 2 | -IN A |
| 3 | +IN A |
| 4 | V+ |
| 5 | +IN B |
| 6 | -IN B |
| 7 | OUT B |
| 8 | OUT C |
| 9 | -IN C |
| 10 | +IN C |
| 11 | V- |
| 12 | +IN D |
| 13 | -IN D |
| 14 | OUT D |

The mapping above is the SOIC-14/TSSOP-14 D/PW top-view mapping. Do not apply the 16-pin QFN numbering to the SOIC-14 package.

## Electrical constraints relevant to the ±12 V cabinet-card supply

- Recommended dual-supply range: ±2.25 V to ±18 V.
- Input common-mode range: (V-)+0.5 V to (V+)-2 V.
- Output swing under the datasheet specified load is not rail-to-rail; budget at least 0.8 V from either rail in the stated conditions.
- Typical GBW 16 MHz; typical slew rate 9 V/µs; unity-gain stable.
- Typical quiescent current 2 mA/channel (8 mA per quad package nominal).

## Status / limits

This audit verifies the physical package pinout only. It does not establish the order of external pins in TI's encrypted/behavioral SPICE subcircuit. The model subcircuit declaration must be inspected before any instance is wired. Do not infer the model's pin sequence from the physical pin order.

## Next
Acquire and inspect TI SBOMAC3E Rev. E archive, identify model subcircuit names/pin order and dependencies, then run isolated model sanity benches before inserting it into either cabinet channel.
