# AB763 C-FD input-jack terminal ledger — R1.34

**Date:** 2026-12-03  
**Branch:** `main`  
**Authority:** Fender AB763 C-FD schematic/layout, cross-checked against the documented Input 1 HIGH / Input 2 LOW behavior.  
**Supersedes:** R1.33 input-jack normal-contact interpretation. R1.33 remains unchanged as historical evidence.

## 1. Correction

R1.33 incorrectly described both input-jack NORMAL contacts as grounding their own TIP when unplugged. That is not the correct two-jack network for the Fender Input 1 / Input 2 pair.

The correct functional connection is asymmetric:

- **Input 1 (HIGH):** its own NORMAL contact grounds its TIP when Input 1 is empty; it opens when a plug is inserted.
- **Input 2 (LOW):** its NORMAL contact connects its TIP to Input 1 TIP when Input 2 is empty; it opens when a plug is inserted.

This gives the intended factory input behavior and the documented 1 MΩ / 136 kΩ loading distinction.

## 2. Functional truth table

| Input 1 | Input 2 | Input 1 NORMAL | Input 2 NORMAL | Effective 68 kΩ network |
|---|---|---|---|---|
| Empty | Empty | Input 1 TIP → ground | Input 2 TIP → Input 1 TIP | Both 68 kΩ branches ultimately return to ground |
| Plugged | Empty | Open | Input 2 TIP → Input 1 TIP | Two 68 kΩ resistors in parallel from Input 1 TIP to the grid: 34 kΩ series path; HIGH input |
| Empty | Plugged | Input 1 TIP → ground | Open | One 68 kΩ series path from Input 2 TIP to grid plus one 68 kΩ shunt to ground: approximately 6 dB pad; LOW input |
| Plugged | Plugged | Open | Open | Both input tips feed the grid through their separate 68 kΩ resistors; interaction depends on both source impedances |

The 1 MΩ leak is connected from Input 1 TIP to signal ground, on the jack side of the grid-stopper network. Do not move it to the grid side or replace the 68 kΩ network with a generic single series resistor.

## 3. Source cross-check

The independent AB763 circuit description explicitly states:
- With nothing plugged into Input 2, its resistor is in parallel with Input 1's resistor, so Input 1 sees 34 kΩ to the grid.
- With nothing plugged into Input 1, Input 1's tip is grounded, and the two 68 kΩ resistors form the Input 2 LOW divider.
- Input 1 has 1 MΩ loading; Input 2 has approximately 136 kΩ loading and is about 6 dB lower.

Reference: [AB763 Twin Reverb input and preamp component notes](https://bench.swellamps.com/preamp-reverb-twin-1963/), especially the input resistor descriptions. The factory C-FD schematic/layout remains the primary topology authority; the independent description is a functional cross-check.

## 4. Correct SPICE switch representation

For each channel, with plug-state control convention:
- Input 1 plugged: its NORMAL switch is OPEN.
- Input 2 empty: its NORMAL switch is CLOSED from Input 2 TIP to Input 1 TIP.

Therefore the correct switch topology is:
`S_INPUT1_NORMAL J1_TIP 0 INPUT1_PLUG_CTRL 0 SWPED`  
`S_INPUT2_NORMAL J2_TIP J1_TIP INPUT2_PLUG_CTRL 0 SWPED`

For the common test state Input 1 plugged / Input 2 empty, set Input 1 switch OPEN and Input 2 switch CLOSED. Do not tie Input 2 TIP directly to ground in this state.

## 5. Impact on existing R0.7 evidence

The following R0.7 diagnostic fixtures used the incorrect Input 2 empty-to-ground state and must not be used as the final HIGH-input reference:
- B00 input-network transfer/impedance and any complete-input transfer derived from it;
- V2A large-signal source-to-grid mapping in M-036;
- any input sensitivity result explicitly using Input 1 plugged / Input 2 empty.

The isolated V2A block transfer, V2A input/output impedance measured directly at its own grid/plate boundary, and downstream block measurements are not automatically invalidated by this jack correction. Reuse them unless a test's own fixture changed its boundary or operating point.

Do not rerun unrelated completed tests. Correct the canonical reference in a new revision, then repeat only the affected input-network and V2A large-signal tests.

## 6. Implementation rule

Keep the factory HIGH/LOW jack topology in the original reference. The final product's user-facing input labels and connector count must follow the user's explicit product decision; do not silently substitute a different jack arrangement while correcting the reference topology.
