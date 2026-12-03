# AB763 C-FD 6L6GC screen-feed source correction and DC check — R0.1

**Date:** 2026-12-03  
**Authority:** Fender AB763 C-FD electrical schematic and matching chassis layout.  
**Schematic:** https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf  
**Layout:** https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

## 1. Direct answer: where G2 is connected

The factory drawing does show the screen connection. The C-FD power-supply node map (R1.17) identifies it unambiguously:
- Reservoir rail / TR3 primary centre tap: nominal +460 V.
- TR2 choke output: factory node **B**, nominal +458 V.
- Each of the four 6L6GC screen-grid pins (pin 4, G2) is fed **individually through its own 470 Ω / 1 W resistor** from node B.
- Correct path: **B → individual 470 Ω resistor → 6L6GC pin 4 (G2)**.
- The four screen resistors are not connected to C or D; C (+450 V) is the V6 phase-inverter supply and D (+410 V) is the preamp plate supply.

This is source-traced in `AB763_CFD_BPLUS_BIAS_NODE_MAP_R1.17.md` and `AB763_CFD_OUTPUT_STAGE_TRACE_R1.13.md`. The R0.7 deck implements this as R_SCREEN_V7..V10 from B to S7..S10 and connects each S node to the G2 subcircuit terminal. There is no unknown or floating G2 supply connection.

## 2. Narrowing the prior warning

The C-FD drawing's nominal B label is +458 V, and the 6L6GC data-sheet pentode screen rating cited in the project is 450 V. This is a rating comparison, not an unresolved wiring question. Actual pin-4 voltage is downstream of its individual 470 Ω resistor and depends on screen current and signal conditions. Compare the modeled voltage at each G2 pin, not the B rail alone.

The R0.7 transient result reported about 454–459 V at the screen nodes in the 20 mVpk pre-positive-G1 cases. It is a model result, not a factory measurement. The imported CC0 6L6GC model has an approximate screen-current branch (Bg2), no G1 current branch, and no heater physics. Screen current and the 470 Ω drop are therefore model-dependent.

## 3. Focused DC diagnostic R0.2

The R0.1 diagnostic failed because ngspice does not expose `i(Rxxx)` vectors for resistor current in this batch context. It nevertheless solved the operating point and printed:
- B = 459.316 V;
- S7 = S8 = S9 = S10 = 458.910 V;
- G1 nodes = −52.010 V.

The corrected R0.2 diagnostic avoids unsupported resistor-current vectors. It derives each screen current from the directly solved voltage drop: `I_G2 ≈ (V(B)-V(Sn))/470 Ω`. This remains a model-derived estimate, not measured tube data.

## 4. Disposition

- Factory B→four individual 470 Ω→four G2 pins: **SOURCE-TRACE PASS**.
- R0.7 SPICE node topology for all four screen feeds: **NETLIST TRACE PASS**.
- First diagnostic DC solve: **SOLVER PASS / REPORTING SCRIPT FAIL** (unsupported `i(R)` print syntax); preliminary numerical values retained above.
- Corrected R0.2 DC diagnostic: **PASS — ngspice-45.2 batch run and artifact upload succeeded** (workflow run 47054878881).
- Corrected R0.2 model-derived operating point: B = 459.316177 V; each G2 node S7–S10 = 458.909894 V; each 470 Ω feed drop = 0.406283 V; estimated current per screen = 0.864431 mA. The four results are identical because the current fixture uses matched tube models and symmetric circuit conditions.
- Screen-rating comparison at actual G2 pins: **OPEN**. The solved 458.910 V remains above the 450 V published pentode screen rating. This is a model-derived discrepancy requiring source/model review, not a basis for altering the factory topology.
- No semiconductor replacement design is authorized by this diagnostic.
