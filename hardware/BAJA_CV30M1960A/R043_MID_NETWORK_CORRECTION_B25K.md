# BAJA R0.4.3 — author/user correction graphic: mid-peaking control

Source attachment: `Новый точечный рисунок - копия.png` (Gmail attachment in the Bajaman source thread). The image explicitly shows a B25k potentiometer, two 33n capacitors, a 5k6 resistor to VBIAS, and a 12k series resistor at the right.

## Electrical interpretation

The corrected mid-peaking section is:
- IC3A_OUT = left input node.
- C12 = 33n from IC3A_OUT to MID_N1.
- C13 = 33n from MID_N1 to MID_IN.
- R13 = 5k6 from MID_N1 to VBIAS.
- R12 = 12k from MID_IN onward to the next filter stage (the earlier draft's 15k value is superseded).
- P2 = 25kB rheostat connected between IC3A_OUT and MID_IN; wiper is strapped to the MID_IN end (rheostat connection as drawn).
- P2 is an added control and must be included in the component inventory. Do not model this as a fixed 15k resistor, and do not omit P2.

## Terminal notation pending exact purchased pot

Logical terminals:
- P2.1 = left/end terminal → IC3A_OUT.
- P2.2 = wiper → MID_IN.
- P2.3 = right/end terminal → MID_IN (wiper strap).

The above are logical electrical roles. Physical pin numbering/footprint must wait for the exact B25k potentiometer manufacturer's drawing and the chosen shaft/body orientation.

## Supersedes

This correction supersedes the earlier fixed-network interpretation in:
- `R043_IC3_IC4_FILTER_OUTPUT_TRACE.md`
- `R043_MASTER_PIN_NODE_REGISTER_DRAFT.csv`
- `R043_NORMALIZED_PIN_NODE_REGISTER_DRAFT.csv`
- `R043_MASTER_COMPONENT_INVENTORY_DRAFT.csv`

The 33n / 5k6 / 33n values remain. The right-hand series resistor is 12k, and the B25k pot is added.
