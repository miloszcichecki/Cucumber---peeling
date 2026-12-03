# High-voltage cascode THT policy and candidate screen — R0.1

**Date:** 2026-12-03  
**Branch:** `main`  
**Status:** preliminary screening only; no transistor or cascode is selected or validated.

## 1. Binding assembly and serviceability requirement

The user prefers through-hole (THT) mounting because they cannot solder SMD and need straightforward repair/service.

- All discrete resistors, capacitors, diodes, transistors, connectors and other passive/discrete components should be THT wherever a suitable part exists.
- ICs may be SMD only when supplied/pre-mounted on a suitable adapter that presents THT pins to the main PCB.
- Do not require the user to solder any SMD package directly.
- A discrete SMD transistor is not an acceptable default merely because it has better electrical ratings. It may be retained as a research comparison, not silently placed in the production BOM.
- PCB footprints, spacing and mechanical support must permit component replacement and probing.

This requirement applies to the physical implementation and BOM, not to SPICE-only test instruments.

## 2. Context and electrical stress

The accepted M-034 factory reference has:
- Rail D = 409.013943 V.
- PN1 = 270.549640 V, target current 1.384643 mA.
- PN2 = 276.549742 V, target current 1.324642 mA.

The existing 2N5088 load devices are rated VCEO = 30 V and must remain protected. The cascode/load-stack is a reference-load implementation, not evidence that the final low-voltage product must contain a 409 V supply.

## 3. Candidate screen

### A. Sanken 2SC4304 — leading THT research candidate (not selected)

- Manufacturer status: ACTIVE on Sanken's official product database.
- Package: TO-220F-3L, fully insulated, through-hole.
- Ratings: VCEO=800 V, VCBO=900 V, IC=3 A, PC=35 W at Tc=25°C.
- The official datasheet includes a forward-bias SOA plot with a DC boundary and a no-heatsink/natural-cooling derating plot.
- At the reference points, first-order Q_HV dissipation is approximately 0.355 W (V1A) and 0.348 W (V1B) at nominal plate voltages. If the plate node temporarily approaches rail D=409.014 V while current remains near target, the conservative product is about 0.57 W. These are arithmetic estimates, not transient simulation results.
- The datasheet's SOA graph lower current axis is 5 mA; the target 1.3–1.4 mA is below the plotted range. The graph therefore does not directly certify the operating point. Its DC curve must not be extrapolated without qualification.
- hFE is specified at IC=0.7 A, and typical hFE plots begin at approximately 10 mA. The target current is below the published gain-characterization range. Low-current beta, leakage, VBE, capacitance and temperature behavior remain uncertain.
- No manufacturer SPICE model has been confirmed in this screen. Build a transparent, bounded model and retain a separate datasheet/thermal SOA gate.
- The official Sanken product page lists the part as ACTIVE; distributor lead time/stock must be checked again at procurement.

This is the leading THT device to evaluate in the **single high-voltage common-base cascode** already described in the design gate: collector at PN1/PN2, base held near the 13–15 V low-voltage reference, emitter feeding the existing 2N5088 collector. This is not a selection or PASS.

### B. STMicroelectronics BUX87 — THT fallback only

- Package: SOT-32 / TO-126, through-hole, tube packaging.
- VCEO = 450 V; VCES = 1000 V only with VBE = 0 (do not confuse VCES with VCEO).
- IC = 0.5 A; datasheet provides a forward-bias SOA plot explicitly including a DC-operation boundary.
- The manufacturer product page lists BUX87 as active/in volume production; TME lists it as a THT NPN part.
- The datasheet hFE electrical test points are at 40–50 mA, well above the approximately 1.3–1.4 mA operating current here. Low-current model fitting and corner coverage are therefore mandatory.
- No manufacturer SPICE model has been confirmed in this screen. Do not treat a generic model as vendor-validated.

A single BUX87 directly spanning the full 409 V rail is **not accepted**: its 450 V VCEO leaves only about 41 V nominal headroom before any startup/line/surge allowance. The 1000 V VCES rating does not rescue that direct connection when the base-emitter condition is not zero.

### C. Two-device BUX87 THT cascode stack — fallback architecture to test

Investigate two series common-base high-voltage devices per load cell, above the already characterized 2N5088. A first-order target is to bias the lower HV device around a 15 V emitter/base reference and the upper HV device around a 140 V emitter/base reference. This gives roughly 125–135 V nominal VCE per device at PN1/PN2 and keeps the lower 2N5088 collector near its previously characterized ~14 V region.

This is only a starting topology, not a finished bias design. It must be simulated with:
- Actual 100 kΩ factory plate feed and 409.014 V rail, not the isolated 15 V / 100 kH fixture.
- Both nominal and worst-case PN1/PN2 startup trajectories; do not assume the plate node remains at its nominal 270–277 V during power-up.
- Base-divider loading, bias-reference stiffness, base current, base-emitter discharge paths and bypass capacitor charging.
- Worst-case VCE of both BUX87 devices and the 2N5088, including rail tolerance and transients.
- DC SOA read-off/digitization at actual VCE/IC and temperature derating; thermal resistance and real board/copper conditions.
- Low-current beta/leakage/capacitance ranges and a transparent datasheet-bounded model.
- AC port impedance, phase and connected MIX transfer from 20 Hz–20 kHz.

No PASS is implied by the first-order voltage split. If the stack cannot maintain a conservative voltage margin and verified DC SOA across all corners, reject it and continue searching for a suitable THT device/topology.

### D. Diodes Incorporated DSSHV8560E — comparison only, not primary BOM candidate

- 600 V NPN, SOT-223 (SMD).
- Official datasheet includes a DC SOA curve and PCB-dependent power/thermal derating.
- The official product page states that additional technical documents are available on request; no public manufacturer SPICE model was confirmed.
- It conflicts with the user's preference against direct SMD soldering. Keep it as an electrical comparison only unless the user explicitly accepts a factory-assembled THT adapter solution.

### E. UTC N5027 / onsemi KSC5027OTU / ST BUV48A / BUL742C / MJE13007 — comparison only

UTC N5027 and onsemi KSC5027OTU are THT TO-220 candidates with 800 V VCEO and published DC SOA, but the onsemi KSC5027OTU is listed EOL/obsolete by distributors and N5027 sourcing/model status is unresolved. Keep them as comparisons, not preferred BOM choices. ST BUV48A, BUL742C and MJE13007 have 400–450 V VCEO and are not suitable as a single device across the 409 V startup envelope. Do not choose from headline power or VCES alone.

## 4. Required decision gates

1. Confirm a THT device/stack architecture with adequate VCEO margin at every startup and signal condition.
2. Digitize the manufacturer's DC SOA graph and document the actual current/voltage/temperature margin.
3. Build a datasheet-bounded low-current SPICE model with explicit uncertainty; model agreement is not SOA proof.
4. Calculate worst-case junction temperature using the actual PCB and ambient assumptions.
5. Verify the low-voltage 2N5088 VCE remains conservatively below its 30 V absolute maximum (design target remains <=15 V).
6. Run connected DC, transient and AC port tests against accepted M-030/M-034 data. Reuse original tube reference data; do not repeat it.
7. Only after every gate passes may the device be selected in the physical BOM.

## 5. References

- Sanken 2SC4304 official product page: https://www.semicon.sanken-ele.co.jp/ctrl/en/product/category/Transistor/detail/?product=2SC4304
- Sanken 2SC4304 official datasheet: https://www.semicon.sanken-ele.co.jp/sk_content/2sc4304_ds_en.pdf
- onsemi KSC5027 official datasheet: https://www.onsemi.com/download/data-sheet/pdf/ksc5027-d.pdf
- ST BUX87 official product page: https://www.st.com/en/power-transistors/bux87.html
- ST BUX87 official datasheet (Doc ID 4508 Rev 5): https://www.st.com/resource/en/datasheet/bux87.pdf
- TME BUX87 THT listing: https://www.tme.eu/en/details/bux87/npn-tht-transistors/stmicroelectronics/
- Diodes DSSHV8560E official product page: https://www.diodes.com/part/view/DSSHV8560E
- Diodes DSSHV8560E official datasheet (DS47776 Rev. 1-2): https://www.diodes.com/datasheet/download/DSSHV8560E.pdf
- ST BUL742C official datasheet: https://www.st.com/resource/en/datasheet/bul742c.pdf
- onsemi MJE13007 official datasheet: https://www.onsemi.com/download/data-sheet/pdf/mje13007-d.pdf

## 6. Explicit non-claims

- BUX87 is a research candidate, not an accepted production part.
- The two-BUX87 stack is an architecture to test, not a proven circuit.
- No SOA, thermal, startup, connected-load or AC matching gate has passed for the cascode.
- No new BOM selection is authorized by this screening note.


## 7. Priority update — DN2540 THT linear device screen (2026-12-03)

The initial R0.1 screen prioritized 2SC4304 because it had an 800 V rating and a THT TO-220F package. A subsequent manufacturer-datasheet review identified Microchip DN2540N5-G (THT TO-220, 400 V depletion-mode vertical DMOS) as a better-matched **research candidate for linear operation**:

- Microchip explicitly lists linear amplifiers and constant-current sources as applications and describes the vertical DMOS as free from thermally induced secondary breakdown.
- Its published DC SOA plot covers the low-milliamp region relevant to the 1.3–1.4 mA load current, unlike the 2SC4304 graph whose lowest displayed current is 5 mA.
- A single DN2540 cannot span the 409 V factory rail; investigate two DN2540 devices in series per load cell, with local source-referenced gate bias and verified voltage sharing.
- The SOA and transfer plots are typical/statistical and not guaranteed. The 400 V rating is an absolute breakdown rating, not a design target. The TO-220 tab is electrically connected to drain.
- No production selection is authorized. See docs/AB763_DN2540_THT_LINEAR_HV_CASCODE_CANDIDATE_R0.1.md.

Accordingly, DN2540 is now the preferred **research path** for the linear-HV THT cascode. 2SC4304 remains an alternate only; its earlier priority is superseded. Both candidates remain unvalidated and outside the production BOM.
