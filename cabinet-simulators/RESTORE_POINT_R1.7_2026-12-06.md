# OPA1679 model acquisition — checkpoint R1.7 — 2026-12-06

## Source verification
TI's official OPA1679 product page lists:
- OPA167x PSpice Model, Rev. E, archive SBOMAC3E.ZIP (27 KB).
- OPA167x TINA-TI Spice Model, Rev. D, archive SBOMAC5D.ZIP (10 KB).
- OPA1679 is active, quad channel, 16 MHz typical GBW, 9 V/µs typical slew, unity-gain stable, rail-to-rail output; SOIC package has 14 pins.

Official source: https://www.ti.com/product/OPA1679

## Engineering status
The official model archives are identified but their contents have not yet been acquired, unpacked or checked for ngspice compatibility. No model is to be represented as imported or validated until the actual archive and subcircuit are inspected.

The ideal-VCVS complete Twin/Bassman validation from R1.6 remains the last passing circuit-level checkpoint. OPA1679 remains a candidate, not an approved production selection.

## Next step
Acquire the exact TI Rev. E PSpice archive and inspect the subcircuit, dependencies, pin order, syntax and model limitations. Preserve the untouched vendor source and make a separate ngspice-compatible copy only if required.
