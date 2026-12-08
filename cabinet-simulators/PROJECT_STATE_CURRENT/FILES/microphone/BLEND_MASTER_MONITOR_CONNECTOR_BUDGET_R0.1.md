# BLEND / MASTER / MONITOR card — connector budget R0.1

Date: 2026-12-07
Status: preliminary interface budget only; not a frozen pinout or fabrication interface.

## Global 805 rule

All cards use single-sided copper and engage only one contact face of the 805 edge connector. Required usable contacts on the PCB face are doubled to obtain the nominal total contact count: 8 usable = 805 16P (2×8); 10 usable = 805 20P (2×10); 12 usable = 805 24P (2×12). The opposite contact face remains unused/NC.

## Preliminary signal and power budget

Based on the current system discussion, the BLEND / MASTER / MONITOR card receives two independent microphone signals and provides separate programme outputs plus monitor feed.

| Function | Contacts | Status |
|---|---:|---|
| +12 V, -12 V | 2 | Required |
| PWR_0V | 1 | Required |
| MIC1_IN, MIC2_IN | 2 | Required, remain independent |
| AGND | 1 | Reserve a separate audio reference |
| Output 1 | 1 | Required |
| Output 2 | 1 | Required |
| MONITOR_OUT | 1 | Required |
| **Subtotal** | **9** | If outputs are single-ended and share AGND |
| Extra independent output/return or control | 1–3 | To be confirmed from final routing/control scheme |
| **Planning target** | **10–12** | One used PCB face |

## Connector recommendation

- 805 16P (2×8) is insufficient for the current 9-contact subtotal.
- 805 20P (2×10) is the absolute minimum only if the final netlist stays at 10 contacts and no extra control/spare is needed.
- **805 24P (2×12) is the preferred planning target** for this card, giving up to 12 usable contacts on the single copper face.
- Do not use opposing contact faces as if they were additional same-face pins. Do not assign signals to the unused face.

## Open before pinout freeze

- Confirm whether Output 1 and Output 2 are mono single-ended paths, balanced pairs, or stereo L/R pairs.
- Confirm whether monitor is one mono output or a stereo pair.
- Confirm if programme outputs are split into MIC1 direct, MIC2 direct, SUM, or another arrangement.
- Confirm any blend, mute, monitor-level or selector control lines and their reference.
- Confirm actual 805 20P/24P product availability, pitch, body, spring-contact arrangement, PCB thickness, edge-pad length, and insertion/retention geometry before drawing the footprint.

Do not order the final connector quantity or release edge-pad artwork solely from this preliminary budget.
