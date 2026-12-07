# Dual-channel microphone card — connector and pin budget R0.1

Date: 2026-12-07
Status: architecture estimate only; not a frozen pinout or fabrication interface.

## Global 805 contact-counting rule (confirmed)

All boards use single-sided copper and engage only one contact face of the 805 edge connector. Therefore the required number of usable contacts on the PCB face is half the connector's nominal total contact count: 8 usable = 805 16P (2×8); 10 usable = 805 20P (2×10); 12 usable = 805 24P (2×12); 15 usable = 805 30P (2×15). The opposite contact face remains unused/NC. Never count the nominal two-face total as available contacts on one PCB face.

## Fixed architecture carried forward

- One microphone-simulation card contains two independent analogue microphone-model paths: MIC 1 and MIC 2.
- Each channel independently selects SM57 or Sennheiser MD 421.
- Both channels receive the selected cabinet-simulator signal through a high-impedance/buffered fan-out; they are not passively paralleled.
- The card exposes separate MIC 1 OUT and MIC 2 OUT.
- Position and on/off-axis processing remain on separate manipulator/position-axis card(s), not on the microphone-model card.
- MIC 1 and MIC 2 must have independent position/axis control paths. The microphone card must not merge them.
- Stage 1 may populate/use MIC 1 only, but the PCB and connector budget must reserve MIC 2 from the beginning.

## Preliminary electrical pin budget

For one two-channel microphone-model card, use the user's expanded planning count as the working interface budget:

| Function | Contacts | Notes |
|---|---:|---|
| +12 V, -12 V | 2 | Analogue rails |
| PWR_0V | 1 | Supply return |
| MIC1_IN, MIC2_IN | 2 | Separate channel input contacts; whether they carry duplicated feeds from one CAB_SIM source or independent feeds remains open |
| MIC1_OUT+, MIC1_OUT-, MIC2_OUT+, MIC2_OUT- | 4 | Four contacts only if each microphone output is a differential/balanced pair; confirm before freezing |
| AGND | 1 | Separate audio reference/shield return |
| MODEL1_SEL, MODEL2_SEL | 2 | Independent SM57/MD421 selection if remote |
| **Working total** | **12** | Based on two inputs and two differential output pairs, with remote model selection; no spare contacts |

If the two model selectors are mounted directly on the microphone card, two contacts are freed. If the two outputs are single-ended rather than differential pairs, two contacts are also freed. The position/axis controls remain on the separate manipulator system and are not included here.

## Connector recommendation

- Retain the HONGQIWEI 805 family as the first mechanical candidate, but distinguish total contacts from contacts available on one PCB face.
- The already selected **805 16P is a 2×8 arrangement: eight spring contacts engage one PCB face and eight engage the opposite face**. The cabinet MAINBOARD uses eight active conductors on one face and leaves the opposite face NC. This remains appropriate for the cabinet cards, but does not provide 10–12 contacts on one face.
- Based on the user's actual two-channel interface count, reserve **at least 10 active contacts on the used PCB face** before remote model-selection controls. With two independent MODEL1_SEL and MODEL2_SEL lines carried on the same connector, plan for **12 active contacts**.
- Therefore the nominal connector class is **805 20P (2×10) minimum** if selectors are local or separate, and **805 24P (2×12) target** if both remote selector lines are included. A **30P (2×15)** is only needed if the final pinout grows beyond 12 contacts or a larger spare margin is deliberately wanted.
- The 805 16P (2×8) is not sufficient for the full microphone-card interface as currently counted.
- Do not use both faces as active contacts while retaining a single-sided copper manufacturing rule. That would require backside edge pads and a deliberately engineered two-face contact/connection strategy.
- Keep the existing four MAINBOARD slot interfaces unchanged: 805 16P, eight active logical conductors on one selected face, eight opposing NC positions.

## Separate manipulator-card interface

Each two-channel position/axis manipulator system must receive MIC1 and MIC2 independently and return two independently processed audio paths. A first-pass card-to-card signal/power budget is:

- MIC1_IN, MIC2_IN
- MIC1_PROCESSED_OUT, MIC2_PROCESSED_OUT
- +12 V, -12 V, PWR_0V, AGND

That is **8 functional conductors** before any optional control/status lines. The two position controls and two axis controls are local to / routed through the manipulator system; they are not extra audio pins on the microphone-model card's CAB_SIM_IN/MIC_OUT interface. Exact placement of potentiometers, control voltages, and inter-card connectors remains open pending the position/axis circuit design.

## System-scale planning

The current long-term target is four microphone-simulation cards, each with two independent microphone channels: eight microphone paths total. Connector and chassis planning must therefore allow four two-channel cards and the corresponding independent manipulator paths. Do not size the enclosure around a single prototype card.

## Open before pinout freeze

- Whether MODEL1_SEL and MODEL2_SEL are front-panel controls wired to the card or switches mounted directly on the card.
- Whether one shared CAB_SIM_IN is the final signal source or whether a future independent input per channel is required.
- Exact connector gender, pin numbering, selected contact face(s), edge-pad geometry, PCB thickness, and retention.
- Whether the two-channel manipulator is one card per microphone card or a separate shared backplane arrangement.
- Signal level, impedance, grounding and crosstalk validation for the full eight-channel system.

No connector pinout or edge-pad artwork is fabrication-authorized by this estimate.
