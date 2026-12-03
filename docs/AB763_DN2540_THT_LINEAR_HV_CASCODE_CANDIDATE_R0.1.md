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
