# SM57 op-amp package and socket decision R0.1

Date: 2026-12-07
Status: user-confirmed mechanical requirement

## User requirement
The active SM57 PCB must use through-hole op-amps installed in ordinary through-hole IC sockets. The user must be able to insert/remove the amplifier IC without soldering SMD parts or commissioning adapter assembly.

## Preferred implementation
- Keep TI TLE2074AIN as the preferred candidate while electrical verification continues.
- Use the genuine PDIP-14 package and a matching 14-pin THT socket. The two quad amplifier packages in the current physical MFB topology are both socketed.
- Do not silently substitute the SOIC-8 OPA1656 package: it is not directly socket-compatible and requires a SOIC-to-DIP adapter.
- A preassembled SOIC-to-DIP adapter is acceptable only if it is commercially available as a ready-to-use item; do not make user-side SMD soldering a project requirement.
- If OPA1656 is retained as a candidate, verify a purchasable preassembled adapter and its physical height/clearance before PCB freeze.

## Electrical release gates remain open
The present A/B comparison is only a model-to-model equivalence check. It does not establish target-response accuracy or close headroom, noise integration, stability/ringing, or production-spread checks. Do not select an op-amp solely because the A/B regression passes.

## PCB implementation
Use DIP-14 socket footprints for the TLE2074AIN implementation, THT passive components, accessible socket orientation and service clearance. The PCB package decision is independent of the still-open acoustic/electrical validation.
