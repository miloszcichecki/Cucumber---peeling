# BAJA R0.4.3 — input/JFET and bypass trace

Source: supplied Rev.1 schematic image (3934×1076), upper-left input block, cross-checked against Bajaman's author correction that 1M5 is omitted from the final circuit and corrected Vero.
This file records only connections that can be followed unambiguously on the drawing.

## Input and S1a/S1b bypass poles

- Input jack TIP → S1a lug 1 (effect throw) and S1b lug 6 (bypass throw).
- S1a lug 2 (common) → circuit input node IN_SW.
- S1a lug 3 (bypass throw) → GND. Thus the unused effect input is grounded in bypass.
- S1b lug 5 (common) → output jack TIP.
- S1b lug 4 (effect throw) ← 1k series resistor from level-pot wiper.
- S1b lug 6 (bypass throw) ← input jack TIP directly.
- There is no S1a/S1b cross-link between lugs 3 and 6.
- S1c lugs 8 common, 7 effect-to-ground, 9 open in bypass, as documented in the pin closure.

## Input/JFET signal chain

- IN_SW → C1 1uF (series coupling capacitor).
- C1 other terminal = Q1_G.
- Q1_G → R1 1M → VBIAS.
- Q1 = Toshiba 2SK117: pin 1 DRAIN → +9V; pin 2 GATE → Q1_G; pin 3 SOURCE → Q1_S.
- Q1_S → R2 100k → GND.
- Q1_S → C2 1uF (series coupling capacitor) → IC1a non-inverting input, pin 3.
- IC1a non-inverting input node → R3 1M → VBIAS.
- Historical 1M5 shunt at the S1a/circuit-input node is omitted per Bajaman's explicit confirmation; do not include it in BOM or netlist.

## Node names reserved for the master netlist

- IN_JACK: input jack tip.
- IN_SW: S1a common / C1 input.
- Q1_G: Q1 gate / C1 output / R1.
- Q1_S: Q1 source / R2 / C2.
- IC1A_PLUS: IC1a pin 3 / C2 output / R3.
- EFFECT_OUT: output of the effect level chain, via 1k to S1b lug 4.
- OUT_JACK: output jack tip.

## Evidence and limits

The corrected Vero row G route applies to S2 PRE OUT, not to the input bypass poles. The exact S1 physical lugs use Taiway Series FS 3P-1 numbering from its manufacturer's datasheet. The 1M5 omission is an author-confirmed correction. Do not mark later analog stages verified based on this input-block trace.
