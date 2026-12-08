# MAINBOARD 1 — eight-simulation selector net map R0.2

Date: 2026-12-08  
Branch: `cab-fender-twin-bassman`  
Status: corrected logical map; PCB routing and full production validation remain open.

## Fixed system architecture

- There are **four physical CAB cards**: `J_SLOT1` through `J_SLOT4`.
- Each physical card contains **two electrically independent cabinet/speaker simulations**, called `SIM_A` and `SIM_B` at the system interface.
- Total: **eight independent simulations**, not eight physical cards.
- The first populated card may implement the two Fender circuits (Twin Reverb 2×12 Jensen and Bassman 4×10); those model names are not global slot identities. The MAINBOARD interface must remain generic so later cards can carry other pairs of simulations.
- All eight simulation inputs receive the common conditioned `CAB_INPUT` signal in parallel.
- All eight simulation outputs remain electrically distinct until the external 1P8T selector.
- The selector is output-only, external, break-before-make/non-shorting, and connected to MAINBOARD 1 only by THT wire-solder pads. No mounted switch footprint, plug-in header or loose jumper solution is allowed.
- The selector common `CAB_SELECTED` leaves MAINBOARD 1 directly for MAINBOARD 2, where microphone processing/selection and the final output driver/jack reside. There is **no audio return to MAINBOARD 1**.

## Card-edge function map

For each of the four 805 16P card connectors, the active contact face is:

| Pad | Net | Function |
|---:|---|---|
| 1 | +12V | Positive rail |
| 2 | -12V | Negative rail |
| 3 | PWR_0V | Power return |
| 4 | CAB_INPUT | Common input to simulation A |
| 5 | SLOTn_SIM_A_OUT | Independent output from simulation A |
| 6 | CAB_INPUT | Common input to simulation B |
| 7 | SLOTn_SIM_B_OUT | Independent output from simulation B |
| 8 | AGND | Audio reference |
| 9–16 | NC | Opposing spring/contact row not connected |

Replace `n` with slot number 1–4. The connector family and mechanical geometry remain the already selected HONGQIWEI 805 16P, nominal 3.96 mm pitch and 5.04 mm opposing-row model; do not reopen connector selection.

## External 1P8T selector harness J_SEL

J_SEL is nine isolated THT wire-solder pads. Pads 1–8 are the eight independent simulation throws; pad 9 is the common. The electrical assignment is:

| J_SEL pad | Net | Source |
|---:|---|---|
| 1 | SLOT1_SIM_A_OUT | Card 1, simulation A |
| 2 | SLOT1_SIM_B_OUT | Card 1, simulation B |
| 3 | SLOT2_SIM_A_OUT | Card 2, simulation A |
| 4 | SLOT2_SIM_B_OUT | Card 2, simulation B |
| 5 | SLOT3_SIM_A_OUT | Card 3, simulation A |
| 6 | SLOT3_SIM_B_OUT | Card 3, simulation B |
| 7 | SLOT4_SIM_A_OUT | Card 4, simulation A |
| 8 | SLOT4_SIM_B_OUT | Card 4, simulation B |
| 9 | CAB_SELECTED | 1P8T common → MAINBOARD 2 input |

The 2×4 physical solder-pad matrix is only a compact placement pattern for eight independent throws. It does not define two global model families and must not be labelled “four Twin outputs” and “four Bassman outputs”. Use the generic slot/simulation names above on the PCB, netlist, reports and wiring documentation. Confirm the external switch manufacturer's physical lug numbering and break-before-make specification before wiring; do not infer lug order from PCB pad numbering.

## One-way MAINBOARD 1 → MAINBOARD 2 interface

- J_MIC_IN pin 1: `CAB_SELECTED`.
- J_MIC_IN pin 2: `AGND`.
- J_PWR_OUT distributes `+12V`, `PWR_0V`, `-12V` onward to MAINBOARD 2.
- MAINBOARD 2 receives the selected cabinet output and provides microphone modules/selection/manipulation, final low-impedance output drive and the system OUTPUT jack.
- MAINBOARD 2 does not send audio back to MAINBOARD 1. MAINBOARD 1 has no MIC_OUT return connector and no system OUTPUT connector.

## Input and power rules

Preserve the separately conditioned instrument and balanced/unbalanced line paths and the approved external source selector. The selected source is buffered to `CAB_INPUT`, which fans out to both simulation inputs on all four cards. Power rails and AGND are not switched by the CAB selector. AGND remains distinct from PWR_0V.

## Manufacturing constraints

- Four sockets total; one socket per dual-simulation card.
- THT parts and socketed DIP ICs/adapters only.
- One-sided F.Cu copper, no vias, no B.Cu tracks/zones.
- No mounted panel switches and no unapproved loose wire jumpers.
- The existing selector pads must be routed with copper traces from the eight card outputs; retain the settled card-bank geometry and connector spacing.
- Do not claim production readiness until same-revision KiCad DRC, zero unconnected nets, electrical checks, mechanical verification and the complete manufacturing package are all passed.
