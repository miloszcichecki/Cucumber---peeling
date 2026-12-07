# Dual-channel microphone card — connector and pin budget R0.1

Date: 2026-12-07
Status: architecture estimate only; not a frozen pinout or fabrication interface.

## Fixed architecture carried forward

- One microphone-simulation card contains two independent analogue microphone-model paths: MIC 1 and MIC 2.
- Each channel independently selects SM57 or Sennheiser MD 421.
- Both channels receive the selected cabinet-simulator signal through a high-impedance/buffered fan-out; they are not passively paralleled.
- The card exposes separate MIC 1 OUT and MIC 2 OUT.
- Position and on/off-axis processing remain on separate manipulator/position-axis card(s), not on the microphone-model card.
- MIC 1 and MIC 2 must have independent position/axis control paths. The microphone card must not merge them.
- Stage 1 may populate/use MIC 1 only, but the PCB and connector budget must reserve MIC 2 from the beginning.

## Preliminary electrical pin budget

For one two-channel microphone-model card, the minimum backplane interface is:

| Function | Contacts | Notes |
|---|---:|---|
| +12 V | 1 | Analogue supply |
| -12 V | 1 | Analogue supply |
| PWR_0V | 1 | Supply return |
| AGND | 1 | Signal reference; star relationship to PWR_0V is handled on the system side |
| CAB_SIM_IN | 1 | One selected cabinet signal, buffered/fanned out locally to both channels |
| MIC1_OUT | 1 | Independent channel 1 output to its manipulator path |
| MIC2_OUT | 1 | Independent channel 2 output to its manipulator path |
| MODEL1_SEL | 1 | Independent SM57/MD421 selection for MIC 1, if selection is remote |
| MODEL2_SEL | 1 | Independent SM57/MD421 selection for MIC 2, if selection is remote |
| RESERVED | 3 | Future enable/status/control or additional interface margin |
| **Planning total** | **12** | 9 used + 3 reserved when model selection is remote |

If the two model selectors are mounted directly on the microphone card, the backplane requirement falls to 7 used contacts plus 1 spare. The model-select controls must not be conflated with the separate position/axis controls.

## Connector recommendation

- Retain the HONGQIWEI 805 family as the first mechanical candidate so the card system can share one connector family.
- Do not copy the cabinet-card 8-active-contact pinout blindly. The microphone card needs two separate audio outputs and may need two independent model-select control lines.
- Budget **12 active contacts** for the microphone-card interface, with a **16-contact connector class** as the sensible target. This leaves four contacts of margin.
- If the selected 805 16P implementation is restricted to eight active contacts on one PCB face, either keep model selection local to the card and use a separate small THT control header, or explicitly validate a two-face edge-pad implementation. Do not silently assume the opposing spring contacts are common.
- Keep the existing cabinet-card decision unchanged: its current 805 interface remains eight active logical conductors on the selected face and eight opposing NC positions until its mechanical sample is verified.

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
