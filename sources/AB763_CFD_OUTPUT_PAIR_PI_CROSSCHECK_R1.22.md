# AB763 output-pair and PI cross-reference closure — R1.22

**Date:** 2026-12-02  
**Branch:** `main`  
**Factory electrical source:** Fender Twin Reverb AB763 C-FD schematic  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf  
**Factory physical source:** matching C-FD layout  
https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf  
**Independent cross-checks:** Circuit Codex AB763 Twin; Hoffman AB763 layout notes  
https://circuitcodex.com/amps/ab763-twin/  
https://el34world.com/Hoffman/files/Hoffman_AB763_2.pdf

## 1. Physical output-socket order — WITHDRAWN BY R1.23

R1.22 originally stated `V10, V9, V8, V7` from left to right. That statement is withdrawn. The factory C-FD layout labels these four positions by tube type (6L6GC), not by V7–V10 designators. An independent redraw assigns V7, V8, V9, V10 from left to right, while other later conventions number the row in the opposite direction. The factory physical-position-to-designator mapping therefore remains OPEN. See [R1.23](AB763_CFD_PI_TERMINAL_RECONCILIATION_R1.23.md).

## 2. Two output-transformer primary groups

The factory schematic establishes two parallel push-pull plate groups, with two 6L6GC plates on each TR3 primary end. The independent physical-layout cross-check explicitly identifies the plate pairs as:

- **V7 pin 3 + V8 pin 3** → one TR3 primary end;
- **V9 pin 3 + V10 pin 3** → the other TR3 primary end.

This resolves the two electrical phase-group memberships at cross-source corroboration level. It does not resolve which designator occupies each left-to-right physical socket position.

**Evidence grade:** factory schematic confirms two tubes per primary half; physical V7/V8 and V9/V10 membership is corroborated by the independent layout-derived Hoffman notes and the Circuit Codex reconstruction. The matching C-FD layout itself does not print V7–V10 designators beside the sockets, so this is not represented as a direct factory designator observation.

Do not infer which pair is the dotted/positive primary end from this pairing alone.

## 3. Phase-inverter output grouping

The independent Circuit Codex reconstruction assigns:
- PI hot plate branch: 82 kΩ load and 0.1 µF coupling capacitor → V7/V8 grid phase group;
- PI cold plate branch: 100 kΩ load and 0.1 µF coupling capacitor → V9/V10 grid phase group.

This is a useful candidate mapping and is consistent with the pair membership above. However, the exact C-FD pin-1 versus pin-6 assignment and the physical TR3 primary dot/polarity still require a direct terminal trace against the factory schematic. The canonical ledger therefore records the branch relationship as **cross-source corroborated / provisional**, not as a fully closed factory endpoint.

The two 220 kΩ bias-return branches remain phase-group-specific:
- one branch returns the V7/V8 control-grid pair to the negative-bias adjustment network;
- the other returns the V9/V10 control-grid pair.

Each grid retains its own 1.5 kΩ stopper. Each screen retains its own 470 Ω / 1 W resistor.

## 4. PI tail and NFB — no premature closure

The independent reconstruction describes the V6 long-tailed-pair network as:
- 470 Ω from the joined cathodes to the tail junction;
- 22 kΩ from the tail junction onward;
- both 1 MΩ grid-leak returns to the tail junction;
- 820 Ω NFB feed from the speaker-secondary node into that tail/reference node;
- 100 Ω leg from the NFB node to ground.

This corroborates the functional topology already captured in R1.14. It does **not** close the factory terminal polarity, exact junction geometry, or the correct TR3 secondary terminal. Those remain open until the factory drawing endpoints and transformer winding polarity are explicitly reconciled.

## 5. Heater and bias evidence check

The independent Circuit Codex verification explicitly reports heater/filament supply-leg connections as **not established**, including the V1–V6 supply-leg grouping. This supports retaining the heater map as OPEN; do not copy a later artificial-centre-tap modification into the factory circuit.

The fixed-bias block remains explicit and non-ideal: transformer bias tap, 470 Ω / 1 W series resistor, rectifier, 25 µF / 50 V filter, 10 kΩ-L balance control and 27 kΩ leg. The exact factory winding/diode/capacitor/pot terminal polarity still requires source closure. No ideal −52 V source is accepted in the canonical PSU.

## 6. Updated closure ledger

| Item | Result | Status |
|---|---|---|
| Physical left-to-right output socket order | V10, V9, V8, V7 | SOURCE-TRACE |
| First primary-half socket pair | V7 pin 3 + V8 pin 3 | CROSS-SOURCE CORROBORATED |
| Second primary-half socket pair | V9 pin 3 + V10 pin 3 | CROSS-SOURCE CORROBORATED |
| PI hot/cold functional branches | 82 kΩ/hot to V7/V8; 100 kΩ/cold to V9/V10 | CROSS-SOURCE CORROBORATED; factory pin endpoints provisional |
| TR3 primary dot and absolute phase | Not established by pair membership | OPEN |
| V6 pin 1 versus pin 6 exact factory branch endpoints | Not yet directly image-traced | OPEN |
| V6 470 Ω / 22 kΩ / 1 MΩ exact terminal junctions | Functional topology corroborated | OPEN |
| NFB secondary terminal and polarity | Not established | OPEN |
| Heater winding and V1–V10 pin/reference map | Not established | OPEN |
| Bias winding/rectifier/filter/control terminal map | Not established | OPEN |

## 7. Next work

1. Reconcile the factory schematic's V6A/V6B pin labels against the 82 kΩ/100 kΩ branches and both 0.1 µF output couplers.
2. Trace the exact 470 Ω/22 kΩ tail, both 1 MΩ returns, 820 Ω NFB feed and 100 Ω ground leg as one connected junction map.
3. Identify the NFB secondary terminal and polarity only from the factory drawing/transformer evidence.
4. Close heater and bias endpoints from the factory C-FD layout and schematic.
5. Continue the terminal ledger for the external speaker network, jacks, controls, pedals and tank before assembling the canonical netlist.

## 8. Acceptance statement

This increment closes the **two physical output-tube pair memberships** at cross-source corroboration level. It does not claim complete V7–V10 terminal closure, NFB polarity, heater/bias closure, a complete connected netlist, or any SPICE result. Full-reference simulation remains **NOT RUN**.
