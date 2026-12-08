# MAINBOARD selector and inter-board architecture R0.5
Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Supersedes R0.4. The selector connector is now one 2×4 IDC connector; electrical architecture and inter-board pinout remain unchanged.

## Binding topology

- Four physical CAB cards; two independent simulations per card; eight outputs total.
- MAINBOARD 1 presents exactly those eight outputs to the external mechanical 1P8T break-before-make selector.
- One 8-contact, 2×4 IDC connector J_SEL carries all eight throws.
- Physical row A (IDC pins 1,3,5,7) carries SIM_A from Slots 1,2,3,4.
- Physical row B (IDC pins 2,4,6,8) carries SIM_B from Slots 1,2,3,4.
- The selector common output CAB_SELECTED goes directly from the external selector to MAINBOARD 2. It does not land on MAINBOARD 1 and does not occupy a ninth contact.
- MAINBOARD 2 owns the microphone stage, microphone selection/position/axis controls, final output driver and system OUTPUT.
- No audio return from MAINBOARD 2 to MAINBOARD 1.

## MAINBOARD 1 to MAINBOARD 2 harness

Exactly four conductors:
1. +12V
2. PWR_0V
3. -12V
4. AGND

AGND remains distinct from PWR_0V. This harness carries no CAB_SELECTED audio, no MIC_OUT, no system OUTPUT, and no duplicated CAB outputs. J_PWR_OUT is a 4-position plug/header interface with this exact pin order.

## J_SEL connector — selected candidate pair

- PCB header: Amphenol FCI Quickie 75869-132LF, 8 positions, 2×4, 2.54 mm, straight THT.
- Cable receptacle: Amphenol FCI Quickie 71600-008LF, 8 positions, 2×4, 2.54 mm, IDC ribbon-cable plug with cable clamp.
- Both were listed by TME as available from stock when checked; stock and prices are dynamic.
- Exact TME links and pad-to-net table are recorded in `MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md`.

The earlier Anytek KE/KD pair is not selected because the mating KD cable plug showed zero TME stock and a 2,100-piece minimum order.

The 2×4 connector pair is the current procurement candidate, not a production lock. Verify exact mechanical drawings, keying, pin-1 orientation, cable clamp, mating direction and chassis clearance before manufacturing.

## Preserved constraints

- Four HONGQIWEI 805 16P card slots; retain settled 3.96 mm contact pitch / 5.04 mm row-spacing model.
- Two independent simulations per card; no duplicated outputs.
- ±12V rails; AGND separate from PWR_0V.
- THT parts and socketed DIP ICs only; single-sided F.Cu, no vias, no B.Cu.
- No unapproved circuit substitutions, no dummy/test parts.
- Keep existing CAB filter circuits and level references unchanged.
- MAINBOARD 1 remains as small as practical within the 140 × 170 mm target; any increase must be reported before adoption.
- Do not provide intermediate PCB files as manufacturing-ready. Require zero DRC violations, zero unconnected pads, validated connectors and complete manufacturing package before release.
