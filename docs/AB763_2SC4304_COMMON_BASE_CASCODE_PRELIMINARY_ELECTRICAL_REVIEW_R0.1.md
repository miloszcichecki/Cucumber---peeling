# 2SC4304 common-base cascode — preliminary electrical review R0.1

**Date:** 2026-12-03  
**Branch:** `main`  
**Status:** analytical screening only; no SPICE, SOA, thermal, startup, or connected-load PASS. 2SC4304 remains a research candidate, not a selected BOM part.

## 1. Decision carried forward

Continue evaluating one Sanken 2SC4304 in common-base above each already-characterized Central 2N5088 load cell. This is the preferred first topology to test because it preserves the accepted low-voltage current-setting cell and uses a THT high-voltage device.

Do not yet call the topology safe or production-ready. The manufacturer data has significant gaps exactly at the intended 1.3–1.4 mA linear operating point.

## 2. Fixed reference values (reuse accepted M-034; do not rerun tube reference)

| Quantity | V1A | V1B |
|---|---:|---:|
| Factory plate node | 270.549640 V | 276.549742 V |
| Target load current | 1.384643 mA | 1.324642 mA |
| Existing isolated-cell collector voltage | 15 V | 15 V |
| Existing isolated-cell emitter voltage | 3.462948 V | 3.507833 V |

Factory rail D = 409.013943 V. Factory plate feed remains 100 kΩ from D to each plate node.

The accepted isolated 15 V 2N5088 tests are characterization evidence only. They are not direct factory-node compatibility evidence.

## 3. Proposed topology (not yet a validated schematic)

For each V1A/V1B cell:

- Q_HV = candidate Sanken 2SC4304, NPN, TO-220F THT.
- Q_HV collector → actual factory plate node PN1 or PN2.
- Q_HV emitter → Q_MID.
- Q_HV base → low-impedance, defined reference initially studied near +15 V, with local physical bypass and explicit discharge path.
- Existing Q_LOAD = Central 2N5088 remains below Q_HV; its collector connects to Q_MID.
- Existing 2N5088 base-bias, 1 kΩ emitter resistor, physical AC shunt/coupling network, KN1/KA networks remain as characterized.
- All resistors/capacitors/diodes/transistors are THT. No direct SMD soldering is required. Any IC used for a reference/buffer must be supplied on a THT-pin adapter.

The base reference must not float during startup or power-down. The final reference source and its bypass network must be physical production components, not ideal voltage sources.

## 4. First-order nominal voltages and power

For an initial Q_HV base reference of 15.0 V, assume V_BE,H​​V approximately 0.7 V only as a first-order estimate:

- Q_HV emitter / Q_MID ≈ 14.3 V.
- 2N5088 VCE is then approximately 14.3 V − 3.46…3.51 V = 10.8…10.9 V, below its 30 V absolute VCEO and near the accepted isolated-cell operating region. This is arithmetic, not a simulated result.
- Q_HV VCE at V1A ≈ 270.549640 V − 14.3 V = 256.25 V.
- Q_HV VCE at V1B ≈ 276.549742 V − 14.3 V = 262.25 V.
- Q_HV nominal dissipation: approximately 0.355 W (V1A) and 0.347 W (V1B).
- If a startup condition momentarily places the plate node near rail D while current remains near target, the simple product is approximately 0.57 W per cell.

The actual operating point must be solved with the transistor model and full 100 kΩ factory feed. Do not assume Q_MID is exactly 14.3 V; base current, beta, bias-source impedance, leakage, temperature and startup all affect it.

## 5. Manufacturer-data review — important limitations

Official Sanken product page lists 2SC4304 as ACTIVE and TO220F-3L, VCEO 800 V, VCBO 900 V, IC 3 A, PC 35 W (case at 25 °C). Official datasheet states:

- V(BR)CEO minimum 800 V is tested at IC = 10 mA.
- hFE = 10…30 is specified at VCE = 4 V and IC = 0.7 A.
- ICBO maximum is 100 µA at VCB = 800 V.
- C_OB typical is 50 pF at VCB = 10 V, 1 MHz.
- The forward-bias SOA plot's lowest displayed current is 5 mA. The intended operating current, 1.32…1.38 mA, is below the plotted range.
- The device is described as a high-voltage, high-speed switching transistor for switching regulators/general purpose, not as a linear pass transistor.

Consequences:

1. 800 V VCEO is not proof of safe linear operation at 256–262 V and 1.3 mA.
2. The published DC SOA plot does not directly cover the target current. Do not extrapolate its boundary and call it PASS.
3. The specified hFE test point is far above the intended current. Low-current beta and base current are unknown.
4. The 100 µA ICBO maximum is specified at 800 V VCB. It is not a leakage bound at the actual 255–262 V VCB, but it demonstrates that leakage must be explicitly investigated; it may be material relative to 1.3 mA, especially with temperature.
5. The 50 pF C_OB is measured at 10 V. The capacitance at 250+ V and its impact on plate-node AC loading must be modeled from a documented junction-capacitance law or measured; do not blindly use 50 pF as the high-voltage value.
6. Sanken's public SPICE model listing was checked; no 2SC4304 model was identified there. No manufacturer-validated 2SC4304 SPICE model is currently available in this project.

A generic Gummel-Poon card may be used only as a sensitivity instrument, with explicit uncertainty ranges and no claim that it is a vendor model. It cannot replace the independent DC-SOA gate.

## 6. Required next simulation/measurement package

Create a separate cascode fixture using the official Central 2N5088 model and a clearly labelled provisional 2SC4304 model. Keep the fixture separate from any production netlist.

### A. Low-current model sensitivity

At minimum sweep:
- Q_HV beta at 1.3 mA: deliberately broad sensitivity cases (e.g. 5, 10, 20, 50, 100); these are analysis assumptions, not datasheet guarantees.
- VBE over temperature and device spread.
- leakage from negligible to a conservative stress case informed by manufacturer limits; clearly distinguish the 800 V ICBO limit from the actual VCB operating point.
- high-voltage CCB/CJC with a bounded voltage law.
- series resistance and Early effect where relevant.

Report Q_HV base current, Q_MID, 2N5088 VCE, actual current error and the required base-reference source/sink current. If the design only works for a narrow guessed beta/leakage value, reject it.

### B. DC and startup

Use factory D = 409.013943 V, original 100 kΩ feed and both real plate nodes. Test:
- rail ramp from 0 to nominal and allowed high rail;
- 15 V reference ramping before, with, and after the HV rail;
- power-down and brownout;
- open/short base-bias resistor and capacitor faults;
- hot/cold device corners and passive tolerances.

Record peak VCE/VBE/IC for both Q_HV and Q_LOAD, plus base current and reference-node movement. Q_LOAD VCE target remains <=15 V; 30 V is an absolute maximum, not a design target.

### C. SOA and thermal

- Obtain a defensible manufacturer DC SOA limit at the actual operating point and temperature. Current below the published graph range is an OPEN gate.
- Calculate worst-case steady-state and transient dissipation.
- Use TO-220F thermal resistance/derating with the actual board, copper, mounting and ambient assumptions.
- If the required operating point cannot be supported by the manufacturer's SOA evidence or a suitably qualified physical test, reject 2SC4304 for this linear duty even if SPICE converges.

### D. AC and connected-load matching

Include Q_HV capacitances, physical base-reference impedance and bypass components. Compare the full differential plate-to-cathode impedance and connected MIX magnitude/phase with accepted M-030/M-034 data over 20 Hz–20 kHz. Keep the original 47 nF / 220 kΩ MIX branch and all physical cathode networks unchanged.

## 7. Candidate disposition

- 2SC4304: leading THT candidate for further investigation; **NOT SELECTED**.
- BUX87: THT fallback only; its 450 V VCEO gives inadequate single-device rail margin. Two-device stack remains a separate fallback study.
- DSSHV8560E: SMD comparison only; not a default production choice under the user's THT serviceability requirement.
- No BOM or PCB footprint is frozen for Q_HV.

## 8. Official references

- Sanken 2SC4304 product page: https://www.semicon.sanken-ele.co.jp/ctrl/en/product/category/Transistor/detail/?product=2SC4304
- Sanken 2SC4304 datasheet: https://www.semicon.sanken-ele.co.jp/sk_content/2sc4304_ds_en.pdf
- Sanken SPICE model download list: https://www.semicon.sanken-ele.co.jp/en/spice/spice.html
- Sanken design models overview: https://www.semicon.sanken-ele.co.jp/en/support/designmodels.html

## 9. Explicit status

This review closes only the preliminary arithmetic and datasheet-gap review. It does **not** close the model, DC, startup, SOA, thermal, AC, or physical validation gates. Do not integrate the cells into the connected Normal/Vibrato circuit yet.


## 10. Cascode current relation — mandatory correction

The upper transistor's base current is not zero. For Q_HV in common-base operation:

- Factory plate-node current is approximately Q_HV collector current, I_C.
- The current entering Q_HV emitter and therefore the lower 2N5088 collector is I_E = I_C + I_B = I_C × (1 + 1/β).
- Thus the lower 2N5088 current-setting cell cannot simply retain its isolated 15 V bias unchanged and still guarantee the original factory plate current. Its current must be re-trimmed in the full cascode fixture to compensate for the upper-device base current.
- The base reference must source the upper-device base current without moving enough to disturb VBE, Q_MID or the 2N5088 VCE. This current must be included in the power/reference budget.

Illustrative sensitivity at the accepted target currents (not 2SC4304 datasheet beta guarantees):

| Assumed β_HV | I_B at V1A 1.384643 mA | I_E into 2N5088 | I_B at V1B 1.324642 mA | I_E into 2N5088 |
|---:|---:|---:|---:|---:|
| 5 | 276.9 µA | 1.6616 mA | 264.9 µA | 1.5896 mA |
| 10 | 138.5 µA | 1.5231 mA | 132.5 µA | 1.4571 mA |
| 20 | 69.2 µA | 1.4539 mA | 66.2 µA | 1.3909 mA |
| 50 | 27.7 µA | 1.4123 mA | 26.5 µA | 1.3511 mA |
| 100 | 13.8 µA | 1.3985 mA | 13.2 µA | 1.3379 mA |

This exposes a meaningful sensitivity: if beta at 1.3 mA were as low as 5–10, the lower 2N5088 would conduct roughly 10–20% more current than the target plate current. The existing base-bias network and cathode-node voltage would move unless retuned. Do not ignore this or use the isolated-cell bias values as the final cascode settings.

### Required extra measurements in the cascode fixture

- Measure I_C(Q_HV), I_B(Q_HV), I_E(Q_HV), and I_C(Q_LOAD) separately.
- Verify Kirchhoff current consistency and tune the lower 2N5088 bias so the **external plate-to-cathode current** matches M-030, not merely the lower transistor current.
- Record how the lower-cell emitter/cathode operating points and incremental impedance change after retuning.
- Sweep the 15 V reference source impedance and measure reference-node movement with both cascodes connected.
- Confirm that the base-bias network remains stable during startup, brownout and power-down.

The nominal Q_HV emitter voltage estimate remains only a starting value. Its actual VBE and base current must come from the bounded model and ultimately physical characterization.
