# MID R12/R14/R15 resolution — source traced

Original Bajaman Rev.1 schematic and separate B25k correction graphic were visually compared at full resolution.

- P2 left/end terminal connects to IC3A_OUT.
- P2 wiper is strapped to right/end terminal; both are MID_POT_RIGHT.
- Corrected 12k resistor R12 is in series from MID_POT_RIGHT to MID_IN.
- R14 and R15 remain the next two 12k ladder resistors: MID_IN -> IC4_N1 -> IC4A_PLUS.
- C12/C13 (33nF) form the lower series branch; their midpoint returns through R13=5k6 to VBIAS.
- P2 is across the complete two-capacitor/5k6 mid network, as shown by the correction.

Thus R12 is not in parallel with P2 and does not duplicate R14. The earlier apparent duplication was caused by using one node name for both sides of the series resistor.

The pin-node register and register-derived connectivity export have been corrected. The export contains 172 endpoint rows, 68 component references and 49 nets.

LIMITATION: This closes the MID ambiguity only. The remaining whole-circuit endpoints are not independently ERC-verified. This is not yet a fabrication release or a native KiCad schematic.
