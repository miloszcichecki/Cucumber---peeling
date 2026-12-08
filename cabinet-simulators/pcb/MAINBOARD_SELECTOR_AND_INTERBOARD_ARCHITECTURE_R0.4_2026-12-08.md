# MAINBOARD selector and inter-board architecture R0.4
Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Status: incorporates the user's latest correction from 2026-12-08 17:15. Architecture/netlist baseline only; PCB regeneration, routing, DRC and connector verification remain open.

## Binding topology

- Four physical CAB cards; two independent simulations per card; eight outputs total.
- MAINBOARD 1 presents exactly those eight outputs to the external mechanical 1P8T break-before-make selector.
- Selector throw order is fixed: SLOT1_SIM_A_OUT, SLOT1_SIM_B_OUT, SLOT2_SIM_A_OUT, SLOT2_SIM_B_OUT, SLOT3_SIM_A_OUT, SLOT3_SIM_B_OUT, SLOT4_SIM_A_OUT, SLOT4_SIM_B_OUT.
- The selector common output CAB_SELECTED goes directly to MAINBOARD 2. It does not land on MAINBOARD 1, does not use a ninth contact on a MAINBOARD 1 connector, and is not routed through an extra MAINBOARD 1 output stage.
- MAINBOARD 2 owns the microphone stage, microphone selection/position/axis controls, final output driver and system OUTPUT.
- No audio return from MAINBOARD 2 to MAINBOARD 1.

## MAINBOARD 1 to MAINBOARD 2 harness

Exactly four conductors:
1. +12V
2. PWR_0V
3. -12V
4. AGND

AGND remains distinct from PWR_0V. This harness carries no CAB_SELECTED audio, no MIC_OUT, no system OUTPUT, and no duplicated CAB outputs. J_PWR_OUT is therefore a 4-position plug/header interface with this exact pin order.

## External selector harnesses

To avoid an unnecessarily large nine-position plug and keep extraction manageable, the eight selector throws are provisionally divided into two 4-position plug/header connectors:
- J_SEL_A: throws 1–4 (Slot 1 SIM_A, Slot 1 SIM_B, Slot 2 SIM_A, Slot 2 SIM_B).
- J_SEL_B: throws 5–8 (Slot 3 SIM_A, Slot 3 SIM_B, Slot 4 SIM_A, Slot 4 SIM_B).

The common contact of the physical selector is wired separately and directly to the MAINBOARD 2 CAB-selected input. AGND reference reaches MAINBOARD 2 through the four-conductor inter-board harness. No ninth CAB_SELECTED contact is present on MAINBOARD 1.

This 2×4 physical connector split is a mechanical proposal for review, not a change to the eight-way selector truth table. Connector family/order codes remain subject to finger-access, extraction-force, mating and sourcing verification.

## Candidate connector family for evaluation

Phoenix Contact COMBICON MC 1,5, 3.81 mm pitch is a candidate family only:
- 2-position header MC 1,5/2-G-3,81, order 1803277; mating plug MC 1,5/2-ST-3,81, order 1803578.
- 3-position header MC 1,5/3-G-3,81, order 1803280; mating plug MC 1,5/3-ST-3,81, order 1803581.
- 4-position header MC 1,5/4-G-3,81, order 1803293; candidate mating plug FRONT-MC 1,5/4-ST-3,81, order 1850686.

Manufacturer data gives approx. 4 N withdrawal force per position for the MC 1,5 plug family. A four-position plug is therefore approximately 16 N nominal; evaluate actual whole-plug extraction and finger access in the rack before locking. Do not assume the 8-position selector should be one plug. No tool/prying access should be required for unplugging the plug body.

Official product references:
- https://www.phoenixcontact.com/pl-pl/produkty/wtyk-plytki-drukowanej-mc-15-2-st-381-1803578
- https://www.phoenixcontact.com/en-pc/products/printed-circuit-board-connector-mc-15-4-g-381-1803293
- https://www.phoenixcontact.com/en-pc/products/printed-circuit-board-connector-mc-15-4-st-381-1850686

The custom KiCad connector footprints added with this revision are explicitly marked CANDIDATE. They are provisional drill/pitch geometry, not yet validated production footprints. Check the exact manufacturer mechanical drawings, body dimensions, pin dimensions, insertion direction, pin-1 orientation and cable clearance before fabrication.

## Preserved constraints

- Four HONGQIWEI 805 16P card slots; retain settled 3.96 mm contact pitch / 5.04 mm row-spacing model.
- Two independent simulations per card; no duplicated outputs.
- ±12V rails; AGND separate from PWR_0V.
- THT parts and socketed DIP ICs only; single-sided F.Cu, no vias, no B.Cu.
- No unapproved circuit substitutions, no dummy/test parts.
- Keep existing CAB filter circuits and level references unchanged.
- MAINBOARD 1 remains as small as practical within the 140 × 170 mm target; any increase must be reported before adoption.
- Do not provide intermediate PCB files as manufacturing-ready. Require zero DRC violations, zero unconnected pads, validated connectors and complete manufacturing package before release.
