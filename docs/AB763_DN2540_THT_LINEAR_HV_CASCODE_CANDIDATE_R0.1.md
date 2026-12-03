# THT linear-HV alternative screen — Microchip DN2540 R0.1

**Date:** 2026-12-03  
**Status:** newly identified candidate for a separate cascode study; no circuit or component selected.

## Why this candidate matters

The Microchip DN2540 is a normally-on N-channel depletion-mode vertical DMOS device available in a THT TO-220 package. Unlike the 2SC4304, the manufacturer explicitly lists linear amplifiers and constant-current sources as applications and publishes a DC SOA plot. The DC SOA graph includes the milliamp region, making it more relevant to the 1.3–1.4 mA load current.

Official source: https://www.microchip.com/en-us/product/DN2540  
Official datasheet: https://www.microchip.com/content/dam/mchp/documents/APID/ProductDocuments/DataSheets/DN2540-Vertical-DMOS-FET-Data-Sheet-DS20006717.pdf

## Key manufacturer data

- THT TO-220 ordering code: DN2540N5-G.
- Drain-source breakdown: 400 V minimum under the specified VGS = −5 V, ID = 100 µA test.
- Gate-source rating: ±20 V.
- Gate off voltage: −1.5 V to −3.5 V under the specified VDS=25 V, ID=10 µA test.
- IDSS minimum 150 mA at VGS=0 V, VDS=25 V.
- Gate leakage maximum 100 nA at VGS=±20 V, VDS=0 V.
- Drain leakage maximum 10 µA at VDS=max rating, VGS=−10 V; at 125°C and 0.8× max VDS the stated maximum is 1 mA.
- TO-220 DC SOA curve is published and extends into the low-milliamp region; the plotted voltage range is bounded by the 400 V rating.
- Manufacturer describes the device as suitable for linear amplifiers and constant-current sources and notes the vertical DMOS structure avoids thermally induced secondary breakdown.

## Proposed architecture to investigate (not validated)

Study two DN2540 TO-220 devices in series above the existing Central 2N5088 per load cell. Each DN2540 would carry the same approximately 1.3–1.4 mA series current while sharing the original plate-node voltage. Target a conservative voltage split around 200 V per device at the nominal plate nodes and retain headroom for the 409 V factory rail and startup excursions.

Each depletion MOSFET requires a defined local gate-to-source bias; do not connect gates to a guessed fixed ground potential. Verify:
- correct device orientation and gate/source polarity;
- VGS in the intended negative-bias region and always within ±20 V;
- VDS below 400 V at every startup, shutdown and fault condition;
- static and dynamic voltage sharing, including gate leakage and device spread;
- DC SOA and thermal margins at the actual current/voltage point;
- gate capacitance and high-voltage drain capacitance impact on 20 Hz–20 kHz plate loading;
- startup sequencing and discharge paths.

A pair of 400 V devices does not automatically share 400–409 V safely. Equalization components and local bias networks must be designed and tested. If voltage sharing cannot be guaranteed with margin, add a third device or reject this architecture.

## Comparison with 2SC4304

- 2SC4304: one-device common-base candidate, THT TO-220F, 800 V rating, but its DC SOA graph bottoms at 5 mA and hFE is specified at 0.7 A; low-current linear operation is poorly characterized.
- DN2540: two-device THT stack candidate, each 400 V, explicitly intended for linear/current-source applications, with a DC SOA graph covering low-milliamp currents. This is a stronger match to the intended linear duty, but the gate-bias and voltage-sharing design is more complex.

## Status and next gate

DN2540 is promoted to the **preferred research path** over 2SC4304 for linear-HV cascode evaluation, not yet to an approved BOM part. The next work is to inspect/digitize the manufacturer's DN2540 transfer and DC-SOA curves, design a two-device local gate-bias/equalization network, and build a bounded SPICE model. Keep 2SC4304 as an alternate until the DN2540 test gate passes.

No simulation, SOA, thermal, startup, AC, or physical validation has passed. Do not integrate into the connected Normal/Vibrato circuit yet.


## 1.1 Additional datasheet caveats

- The datasheet explicitly warns that its typical performance curves are a statistical summary of a limited sample and are not tested or guaranteed. The DC SOA graph is strong screening evidence, not a guaranteed production limit. Retain margin and seek manufacturer clarification if the final design approaches its boundary.
- The TO-220 metal tab is the drain connection, so it will be at a high potential. Do not mount it to an exposed grounded chassis/heatsink. If a heatsink is needed, use a rated insulating kit and preserve creepage/clearance. The main PCB must provide suitable high-voltage spacing.
- Transfer curves are typical, not guaranteed. The published VGS(OFF) range is tested at 10 µA, not at the required 1.3–1.4 mA. The actual gate voltage and its temperature/device spread must be swept and then trimmed or otherwise controlled.
- The 125°C off-state leakage specification is 1 mA at 0.8× maximum VDS with VGS = −10 V. This is an off-state test, not the expected on-state leakage at the intended gate bias, but it means startup/fault behavior and hot leakage must be explicitly tested.
- No part-specific DN2540 SPICE model was identified on the public product page in this screen. Microchip's support guidance says models are generally listed on the product page and recommends a support case if the required model is not listed. Treat any generic MOSFET model as provisional until matched to the published curves and physical data.
- The product's 400 V breakdown test is specified at VGS = −5 V and ID = 100 µA. A two-device stack must keep each device below a conservative fraction of 400 V under every rail, startup and fault condition; 400 V is not a target operating point.

## 1.2 THT mechanical and bias implications

The TO-220 package is THT but not an insulated-tab TO-220F. The drain tab is electrically live. Plan for insulated mounting hardware if a heatsink is used.

The depletion-mode gate bias must be local to each device. A fixed ground-referenced gate voltage is invalid for the upper device because its source floats hundreds of volts above ground. A possible study direction is a local diode/reference string and THT trim element referenced to each MOSFET source, with a defined current path; this is only a concept, not a circuit recommendation. Verify both gate-source voltages and their transient limits directly.
