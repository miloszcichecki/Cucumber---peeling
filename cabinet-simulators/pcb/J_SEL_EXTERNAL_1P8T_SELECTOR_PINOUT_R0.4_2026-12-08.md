# J_SEL external 1P8T selector harness pinout — R0.4 remap
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`

## Physical connector
- MAINBOARD connector: J_SEL, Amphenol FCI 75869-132LF candidate, 2x4, 2.54 mm.
- One physical 8-position harness connects to one external 1P8T selector.
- This pinout uses connector pin numbers as defined by the component drawing and PCB pad numbering. Do not infer pin numbers from viewing orientation alone; identify pin 1 from the connector's physical marking/key and verify continuity before final harness assembly.

## Approved mapping
| J_SEL pin | CAB slot | Signal |
|---:|---:|---|
| 1 | 1 | SLOT1_SIM_B_OUT |
| 2 | 1 | SLOT1_SIM_A_OUT |
| 3 | 2 | SLOT2_SIM_B_OUT |
| 4 | 2 | SLOT2_SIM_A_OUT |
| 5 | 3 | SLOT3_SIM_B_OUT |
| 6 | 3 | SLOT3_SIM_A_OUT |
| 7 | 4 | SLOT4_SIM_B_OUT |
| 8 | 4 | SLOT4_SIM_A_OUT |

Odd-numbered pins carry SIM_B; even-numbered pins carry SIM_A. This is intentionally a harness pinout choice to eliminate four A/B crossings on the single-sided MAINBOARD. It does not change the function of either cab output.

## Assembly / identification
- Mark the connector on the PCB as J_SEL and mark the cable ends 1–8.
- Label each cable branch by CAB slot and SIM_A/SIM_B before termination.
- Use the exact same pin assignment at both ends of the harness.
- Perform a continuity check pin-by-pin and verify no shorts between adjacent conductors before plugging into the board.
- The external selector remains one physical 1P8T selector. This document does not introduce a second selector.

## Revision control
This mapping is implemented in:
- `MAINBOARD_VARIANT_2_ROUTING_CANDIDATE_R0.1_2026-12-08.kicad_pcb`
- `MAINBOARD_PAD_NETLIST_R0.4_SELECTOR_REMAP.csv`

The older `MAINBOARD_PAD_NETLIST_R0.3.csv` is retained unchanged as a historical baseline and must not be used to wire this candidate.
