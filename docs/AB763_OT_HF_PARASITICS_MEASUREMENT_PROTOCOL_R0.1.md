# AB763 / Hammond 1750W OT parasitic measurement protocol — R0.1

Date: 2026-12-03  
Repository: `miloszcichecki/Cucumber---peeling`, branch `main`  
Status: **METHOD DEFINED; NO 1750W PARASITIC VALUES MEASURED OR ACCEPTED**

## 1. Purpose and evidence boundary

This protocol closes the next research step identified in `AB763_OT_HF_PARASITICS_RESEARCH_R0.1.md`: obtain transformer-specific parasitic measurements before assigning numerical min/typ/max corners to the R0.7 OT proxy.

The reference replacement is Hammond 1750W, cross-referenced by Hammond to Fender 125A29A. The official Hammond 1750W specification publishes 2,000 ohm CT : 4 ohm, 100 W, paper winding, primary inductance 2.50 H at 1 kHz / 1 V open circuit, primary leakage inductance 1.31 mH at 1 kHz / 1 V short circuit, primary DCR 22.8 ohm, and secondary DCR 0.410 ohm. It does not publish winding or winding-to-core capacitance, nor a high-frequency impedance/phase curve adequate to extract them.

Do not label any generic transformer capacitance as a Hammond 1750W min/typ/max value. The published 210 pF example for an anonymous 3 kOhm-centre-to-end push-pull transformer is not a comparable 100 W 2 kOhm CT : 4 ohm unit. The OMICRON application note's worked C1/C2/C12 example is also a different transformer and is useful for method only.

## 2. Physical terminal map to use

Use the Hammond 1750W lead identities from its drawing/product specification:

- Primary: BLUE = one end, RED = centre tap, BROWN = other end.
- Secondary: BLACK = common, WHITE = 4 ohm.
- Core/frame: metal core/frame, electrically isolated from winding leads unless a measured continuity test proves otherwise.

Record the exact unit, serial/lot marking if present, temperature, lead lengths, fixture geometry, instrument, calibration, guard arrangement and test level. Do not assume the replacement winding is identical to an original Fender 125A29A production transformer.

## 3. Required measurements

### M1 — Primary-to-secondary capacitance C12

1. De-energize and disconnect the OT from the amplifier.
2. Short BLUE + RED + BROWN together as one primary group.
3. Short BLACK + WHITE together as one secondary group.
4. Measure between the two shorted groups using a calibrated impedance/capacitance fixture with documented lead/open compensation and guarding.
5. Sweep frequency and record complex impedance and the derived capacitance. Accept a reported scalar only over a frequency interval where the measured capacitance is approximately flat; preserve the full sweep.
6. Repeat with fixture lead orientation swapped and after reconnecting the fixture to quantify repeatability.

The OMICRON procedure shorts both windings so the magnetic transformer function is suppressed and C12 can be measured directly. Its worked example is not a 1750W value.

### M2 — Primary self / intrawinding capacitance C1

Follow the OMICRON resonant extraction topology, not a direct handheld-capacitance reading:

1. Short the secondary BLACK + WHITE.
2. Connect the BLUE primary end to the shorted secondary group; measure from BROWN to that joined node.
3. Sweep the primary-side impedance over the resonance region and preserve complex Z(f), not only the peak frequency.
4. Use independently established leakage/magnetizing terms and the documented equivalent-circuit reduction to solve the effective C1.
5. Repeat with primary end orientation reversed (BROWN measured against BLUE joined to the shorted secondary), because the centre-tapped winding is physically sectioned and a single end-to-end result may hide asymmetry.

The RED centre tap must also be characterized as a separate winding-section endpoint in a supplementary measurement. Do not assume the two half-primary capacitances are equal. Keep the two half-winding measurements separate if the terminal configuration permits a well-defined extraction.

### M3 — Secondary self / intrawinding capacitance C2

1. Short the primary BLUE + RED + BROWN group.
2. Connect BLACK to the shorted primary group.
3. Measure from WHITE to the joined node using the corresponding secondary-side resonant extraction.
4. Sweep through resonance, retain raw complex Z(f), and calculate C2 using the measured model terms and turns ratio.
5. Record that this is a single 4-ohm secondary; do not infer multi-tap winding sections.

### M4 — Winding-to-core/frame capacitance

This is a distinct common-mode measurement and is not interchangeable with C1, C2 or C12.

1. Measure primary group to core/frame with secondary group guarded/shorted in a documented state.
2. Measure secondary group to core/frame with primary group guarded/shorted in a documented state.
3. Repeat with the unmeasured winding floating and with it tied to the guard/reference, recording the exact state.
4. Record the frame grounding and fixture guard arrangement. Report the result as a configuration-dependent capacitance matrix/measurement, not as one universal capacitor unless the reduction is justified.

### M5 — Lead and feedback wiring capacitance

Do not fold these into the OT intrinsic capacitance. Measure or extract separately:

- OT primary lead-to-chassis and secondary lead-to-chassis capacitance for the actual installed lead routing.
- OUT_HOT / secondary hot lead coupling to the NFB divider lead.
- NFB divider / PI cold-grid lead coupling to chassis and adjacent output wiring.

These values depend on physical lead length, spacing, routing and chassis geometry. Hammond's minimum lead length alone is insufficient to assign a numerical capacitance.

## 4. Measurement quality and deliverables

For each measurement preserve:

- Raw frequency, real(Z), imag(Z), magnitude(Z), phase(Z).
- Derived capacitance versus frequency and the selected flat or resonance region.
- Open/short compensation, fixture parasitics, guard state and repeatability.
- Wiring diagram / photograph and terminal map.
- Instrument model, calibration date, test amplitude and temperature.
- Uncertainty or repeatability interval; do not manufacture a tolerance from a single measurement.

The deliverable must distinguish:
- measured value for the tested unit;
- repeatability / measurement uncertainty;
- population min/typ/max (only if multiple units or credible manufacturer tolerance evidence exists);
- diagnostic stress values (not accepted as physical bounds).

## 5. Consequence for SPICE and NFB

Until M1–M5 produce evidence, the R0.7 canonical OT model remains unchanged. Do not insert guessed capacitors into the canonical deck and do not use the 82.6 MHz crossing or the 100 MHz Nyquist endpoint as a physical stability verdict.

After measurements are available:
1. Build a diagnostic-only OT parasitic subcircuit with explicit C12, primary-section/self capacitance, secondary self capacitance, and separately measured winding-to-core / lead capacitances.
2. Use measured unit values and uncertainty for the first diagnostic run. Create population corners only when population evidence exists.
3. Run matched NFB return-ratio sweeps with the same loop break, injection polarity, output-stage operating point and speaker proxy as R0.3.
4. Validate convergence, all unity/phase crossings, high-frequency tail closure and open-loop RHP pole count before any stability conclusion.
5. Keep all new parasitic derivatives separate from the canonical R0.7 circuit until reviewed.

## 6. Source references

- Hammond 1750 Series catalog and 1750W cross-reference: https://www.hammfg.com/electronics/transformers/classic/1750
- Hammond 1750W product/specification page: https://www.hammfg.com/part/1750w
- OMICRON Lab, *Transformer modelling*, application note (2017), especially sections 2.4.1–2.4.3: https://www.omicron-lab.com/fileadmin/assets/Bode_100/ApplicationNotes/Transformer_modelling/App_Note_Transformer_modelling_V_2_0.pdf
- Tube CAD Journal, *High frequency anomalies in output transformer tests* (2000): https://www.tubecad.com/october2000/page5.html — useful cautionary example of test-fixture/grounding sensitivity; its 210 pF transformer is not a Hammond 1750W surrogate.
