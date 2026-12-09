# BAJA R0.4.3 — IC3 / IC4 filter and balanced-output trace (working transcription)

Source: supplied Rev.1 schematic crop, right-hand filter/output section. This is a working pin-to-node transcription of the visible connections; do not treat any edge cropped from the image as a verified net until checked against the complete original PDF.

## Package pin convention

IC3 and IC4 are TL072 dual op-amps, DIP-8:
- section A: pin 1 OUT, pin 2 IN−, pin 3 IN+;
- section B: pin 7 OUT, pin 6 IN−, pin 5 IN+;
- pin 4 = V− (schematic ground);
- pin 8 = V+ (+9V).

## IC3a input filter / follower

Visible signal path from the previous tube-filter section enters the first series resistor of this block. The crop shows:
- R-series 12k → intermediate RC node with 6n8 capacitor to GND;
- next series 12k → IC3a non-inverting input (IC3 pin 3);
- IC3a inverting input (pin 2) is in its local feedback path;
- 820p capacitor from the IC3a input-side node to VBIAS;
- IC3a output = pin 1.

**Hold point:** the crop truncates the incoming left-side net label and the feedback return geometry is not fully legible at the image boundary. Do not assign a numeric node ID to the leftmost source connection or close IC3a pin 2 feedback until the full schematic page is overlaid. The two 12k resistors and 6n8 / 820p values are legible.

## IC3a output into mid-emphasis network

The crop visibly shows:
- IC3a pin 1 output node feeds a 15k series resistor toward the next RC network;
- a 33n capacitor from the IC3a output node to the 5k6/33n junction;
- 5k6 from that junction to VBIAS;
- second 33n from that junction to the node after the 15k series resistor;
- the 15k series resistor terminates at the node before the two 12k resistors leading to IC4a.
- Mid-emphasis network is therefore 33n — 5k6-to-VBIAS — 33n, not two arbitrary shunt capacitors.

## IC4a input ladder

From the post-15k node:
- 12k series resistor to a node with 6n8 shunt capacitor to GND;
- second 12k series resistor to IC4a non-inverting input (IC4 pin 3);
- 820p capacitor from the IC4a non-inverting input node to VBIAS.
- IC4a output is IC4 pin 1.

## IC4a feedback / active filter

The visible crop shows a 15k feedback resistor from the lower IC4a input/feedback node to IC4a output, and a lower capacitive branch containing two 22n capacitors. The lower branch is partially cut off in the supplied crop; do not fabricate the junction numbering or connect the 22n pair until the full page confirms their other endpoints and the exact pin-2 junction. Preserve the explicit 15k and 22n/22n components in the component inventory pending full trace.

## IC4a output coupling and IC4b buffer

Visible connections:
- IC4a pin 1 output → 220n series capacitor → node A.
- node A → 1k resistor to IC4b output/feedback net.
- node A → 330n series capacitor → IC4b non-inverting input (IC4 pin 5).
- IC4b non-inverting input node → 27k resistor to VBIAS.
- IC4b pin 7 output is fed back to IC4b pin 6 (voltage follower) and also connects to the 1k feedback leg from node A.
- IC4b pin 7 is the buffered output of this section and continues to the balanced-output network at the right edge (cropped in the supplied image).

## Numeric node names for the master netlist (provisional aliases)

- IC3A_OUT: IC3 pin 1 and input to the 15k / 33n mid-emphasis network.
- MID_EMPH: junction of 5k6, first 33n and second 33n.
- IC4A_PLUS: IC4 pin 3 and node after the second 12k.
- IC4A_OUT: IC4 pin 1, output of the active filter.
- IC4B_PRE: node between 220n and 330n; also top of 1k feedback leg.
- IC4B_PLUS: IC4 pin 5 and bottom of 330n; also 27k to VBIAS.
- IC4B_OUT: IC4 pin 7 / IC4 pin 6 follower node.

These are descriptive node labels only; numeric node IDs will be assigned only after the remaining feedback and balanced-output connections are fully resolved.

## Verification gates

1. Re-open the full source schematic PDF and inspect the uncropped IC3a pin-2 return and IC4a 22n feedback branch.
2. Trace the IC4b output and XLR balanced line-driver network from the full right edge.
3. Independently compare every resistor/capacitor endpoint against the corrected Vero strip rows/cuts.
4. Only then merge these nodes into the final XML netlist and run ERC/electrical checks.
