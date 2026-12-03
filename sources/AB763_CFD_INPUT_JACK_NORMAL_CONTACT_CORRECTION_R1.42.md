# AB763 input-jack normal-contact correction — R1.42

**Date:** 2026-12-03  
**Scope:** correct the two-input HIGH/LOW jack normal-contact topology in both Normal and Vibrato channels.  
**Previous ledger:** R1.33 is superseded for Input 2 NORMAL contact.  
**Restore point:** `restore/AB763-before-R0.7-input-normal-contact-correction-20261203`

## 1. Correct functional contact map

The factory AB763 input network uses two 68 kΩ grid-stopper paths per channel and a 1 MΩ leak at Input 1 TIP, jack side of its 68 kΩ resistor.

The two NORMAL contacts are not identical:

- **Input 1 NORMAL:** when Input 1 is unplugged, TIP1 is shorted to SLEEVE/ground. Inserting a plug opens this short.
- **Input 2 NORMAL:** when Input 2 is unplugged, TIP2 is connected to TIP1. Inserting a plug opens this connection. It does **not** short TIP2 directly to ground.

This yields the familiar Fender HIGH/LOW input behavior:

| Plug state | Input 1 NORMAL | Input 2 NORMAL | Electrical result |
|---|---|---|---|
| Input 1 only | open | TIP2→TIP1 | Two 68 kΩ resistors parallel: 34 kΩ series into the grid; 1 MΩ jack-side input load |
| Input 2 only | TIP1→ground | open | 68 kΩ / 68 kΩ divider; approximately −6 dB and 136 kΩ input load |
| Both plugged | open | open | Each input has its own 68 kΩ series path; no LOW-input divider |
| Both unplugged | TIP1→ground | TIP2→TIP1 | Both input tips grounded through the Input 1 normal contact |

The same topology applies independently to the Normal and Vibrato channels.

## 2. Source cross-check

Primary authority remains the Fender C-FD schematic and matching chassis layout:
- https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
- https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

Independent circuit cross-checks explicitly describe the 34 kΩ Input 1 series path with Input 2 empty, and the 68 kΩ/68 kΩ divider for Input 2 with Input 1 empty:
- https://bench.swellamps.com/preamp-reverb-twin-1963/
- https://circuitcodex.com/amps/ab763-twin/

These secondary sources support interpretation of the factory drawing; they do not override it.

## 3. R0.7 netlist correction

R0.6 incorrectly represented Input 2 NORMAL as a switch from TIP2 directly to ground. R0.7 changes only the Input 2 NORMAL switch destination:
- Normal channel: `S_NORM2_NORMAL JN2 JN1 NORM2_CTRL 0 SWPED`
- Vibrato channel: `S_VIB2_NORMAL JV2 JV1 VIB2_CTRL 0 SWPED`

Input 1 NORMAL remains:
- `S_NORM1_NORMAL JN1 0 NORM1_CTRL 0 SWPED`
- `S_VIB1_NORMAL JV1 0 VIB1_CTRL 0 SWPED`

R0.6 is retained as a restore point. The corrected full decks are:
- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.7_NORMAL.cir`
- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.7_VIBRATO.cir`

The corrected smoke decks are:
- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.7_NORMAL_SMOKE.cir`
- `circuits/AB763_FACTORY_REFERENCE_FULL_R0.7_VIBRATO_SMOKE.cir`

## 4. Input test methodology correction

The first R0.1 Input 2 AC test left the unused Input 1 ideal voltage source at AC=0. That source itself grounded TIP1 and therefore could imitate the Input 1 normal contact. The R0.1 result is not accepted as proof of the normal-contact switch state.

R0.3 tests are derived from the corrected R0.7 full decks:
- Input 1 test: source only at TIP1; Input 1 plugged; Input 2 unplugged and normalled TIP2→TIP1.
- Input 2 test: source only at TIP2; Input 1 unplugged and grounded by its normal contact; Input 2 plugged.
- The inactive channel has both jacks unplugged and no ideal source connected.
- Idle test: all four input jacks unplugged, no input voltage sources, and the full 3.0 s transient is measured only from 2.8–3.0 s after the HT supply has settled.

R0.3 decks:
- `tests/AB763_INPUT_NORMAL_IN1_AC_R0.3.cir`
- `tests/AB763_INPUT_NORMAL_IN2_AC_R0.3.cir`
- `tests/AB763_INPUT_VIBRATO_IN1_AC_R0.3.cir`
- `tests/AB763_INPUT_VIBRATO_IN2_AC_R0.3.cir`
- `tests/AB763_INPUT_IDLE_NORMAL_R0.3.cir`
- `tests/AB763_INPUT_IDLE_VIBRATO_R0.3.cir`

The R0.3 CI workflow is `.github/workflows/ngspice-input-diagnostic.yml`. It checks that both idle simulations reach 3.0 s and that the measurement window is after the B+ ramp.

## 5. Status

R0.7 is the corrected input-jack topology candidate. It must pass:
1. HIGH/LOW input impedance and grid-divider AC tests for both channels.
2. Both 3-second no-input idle tests, with output RMS/min/max measured after B+ settles.
3. Full 3-second Normal and Vibrato integrated transient tests, confirming the R0.6 NFB-stable polarity and bias balance remain intact after the jack correction.

Do not use the earlier R0.1/R0.2 input tests as final normal-contact evidence. Do not remove the R0.6 restore point.
