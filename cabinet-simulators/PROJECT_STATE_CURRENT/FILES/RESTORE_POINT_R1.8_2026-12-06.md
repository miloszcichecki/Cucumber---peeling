# CAB FENDER — restore point R1.8 — 2026-12-06

**Branch:** cab-fender-twin-bassman  
**Parent:** R1.7 official OPA1679 model-source identification  
**This step:** OPA1679 SOIC-14 package pinout verified from TI datasheet SBOS855E Rev. E, page 5.

## Verified
The SOIC-14 physical pin mapping is recorded in:
- cabinet-simulators/OPA1679_SOIC14_PINOUT_AUDIT_R0.1.md

Mapping:
1 OUT A; 2 -IN A; 3 +IN A; 4 V+; 5 +IN B; 6 -IN B; 7 OUT B; 8 OUT C; 9 -IN C; 10 +IN C; 11 V-; 12 +IN D; 13 -IN D; 14 OUT D.

Relevant datasheet operating constraints:
- ±2.25 V to ±18 V recommended dual supply.
- Input common-mode range: V- + 0.5 V to V+ - 2 V.
- Output swing must not be assumed rail-to-rail; use at least 0.8 V rail margin for the stated datasheet load conditions.
- Typical 16 MHz GBW, 9 V/µs slew, 2 mA/channel quiescent current.

## Not verified
- TI model archive SBOMAC3E Rev. E has been identified on TI's product page but archive bytes were not acquired in this step.
- SPICE subcircuit name, pin order, model dependencies, ngspice syntax compatibility and model validity remain OPEN.
- No real-op-amp circuit run has been performed. R1.6 ideal-VCVS PASS remains the last validated circuit baseline.

## Next
Acquire and inspect the official TI archive, confirm the model's declared pin order (which must not be inferred from package pin numbering), then build isolated OPA1679 model sanity tests.
