# LS-Cab BOM count correction

Recounted directly from the source PDF page 2 list:

- Resistors: **30 pcs** (not 27).
- Trimmer: **1 × 3362P, 500 kΩ**.
- Capacitors: **27 pcs**.
- ICs: **3 × TL072 DIP-8**.
- PCB jack: **1 × NMJ6HCD2**.

Resistor quantity arithmetic: 13 single-quantity values + 4 × 20 kΩ + 4 × 22 kΩ + 2 × 24 kΩ + 3 × 36 kΩ + 1 each of 82 kΩ, 100 kΩ, 200 kΩ and 240 kΩ = 30.

Capacitor quantity arithmetic: 2 + 2 + 6 + 5 + 4 + 2 + 2 + 1 + 1 + 2 = 27.

This corrects the preliminary counts stated in `LS_CAB_R1.2_SCHEMATIC_AUDIT_FINDINGS.md`.