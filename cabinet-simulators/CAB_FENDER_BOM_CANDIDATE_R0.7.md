# CAB-FENDER — BOM CANDIDATE R0.7

Status: draft procurement list, not a fabrication release.  
Active branch: cab-fender-twin-bassman.  
Use the R0.7 values in CAB_FENDER_CURRENT_BASELINE.md and the R0.7 SPICE deck only.

## 1. Active ICs

| Refdes | Part | Qty | Package | Procurement candidate |
|---|---|---:|---|---|
| U1–U5 | Texas Instruments TLE2074AIN | 5 | 14-PDIP, THT, quad JFET op-amp | DigiKey Poland: https://www.digikey.pl/en/products/detail/texas-instruments/TLE2074AIN/1676874 |

DigiKey Poland listing checked 2026-12-07: 334 in stock; 17.57 PLN net / 21.61 PLN gross per unit at quantity 1 (five units: approximately 108.06 PLN gross before shipping). TI identifies TLE2074AIN as an active 14-PDIP production part. Stock and pricing can change. The TI Level-2 SPICE model used in simulation is the generic TLE2074 model; final purchasing sign-off should confirm the AIN grade/package and datasheet limits against the exact model assumptions. TME TL074ACN is a cheaper THT quad-op-amp alternative, but is not approved as a drop-in substitution; it requires full revalidation because its bandwidth, slew rate, offset and supply current differ materially.

## 2. Fitted resistors — 67 total

All fitted resistors: axial THT metal-film, 1%, nominal 0.25 W minimum. Use a standard 1% family such as Yageo MFR-25FBF52 or equivalent; no hand selection. Confirm stock for every value before ordering.

| Nominal value | Qty |
|---:|---:|
| 464 Ω | 1 |
| 549 Ω | 1 |
| 680 Ω | 2 |
| 768 Ω | 1 |
| 825 Ω | 1 |
| 909 Ω | 1 |
| 1.74 kΩ | 1 |
| 2.21 kΩ | 2 |
| 2.61 kΩ | 1 |
| 2.64 kΩ | 1 |
| 3.09 kΩ | 1 |
| 4.42 kΩ | 1 |
| 5.11 kΩ | 2 |
| 5.56 kΩ | 1 |
| 6.19 kΩ | 1 |
| 7.87 kΩ | 1 |
| 8.66 kΩ | 1 |
| 9.09 kΩ | 1 |
| 9.53 kΩ | 1 |
| 10.0 kΩ | 10 |
| 10.5 kΩ | 1 |
| 10.9 kΩ | 1 |
| 11.5 kΩ | 1 |
| 11.8 kΩ | 1 |
| 12.4 kΩ | 1 |
| 13.8 kΩ | 1 |
| 14.3 kΩ | 1 |
| 15.0 kΩ | 2 |
| 16.2 kΩ | 1 |
| 16.5 kΩ | 1 |
| 16.9 kΩ | 1 |
| 18.7 kΩ | 1 |
| 19.8 kΩ | 1 |
| 20.5 kΩ | 1 |
| 20.9 kΩ | 1 |
| 24.9 kΩ | 2 |
| 26.7 kΩ | 1 |
| 30.9 kΩ | 1 |
| 31.0 kΩ | 1 |
| 31.6 kΩ | 1 |
| 33.2 kΩ | 1 |
| 34.0 kΩ | 1 |
| 35.7 kΩ | 1 |
| 38.3 kΩ | 1 |
| 63.4 kΩ | 2 |
| 75.0 kΩ | 2 |
| 97.6 kΩ | 1 |
| 100 kΩ | 4 |

The two 680 Ω output isolators are fitted parts, one per output. The 100 kΩ loads at the final jacks are external receiving-input assumptions and are excluded from this fitted-resistor count.

## 3. Signal capacitors — 26 total

All are film THT, ±5%. The listed candidates meet the value, voltage and footprint requirements.

| Value | Qty | Candidate | Listing checked |
|---:|---:|---|---|
| 10 nF | 20 | KEMET R82EC2100AA50J, 100 VDC, 5 mm pitch | https://www.tme.eu/pl/details/r82ec2100aa50j/kondensatory-foliowe-tht/kemet/ |
| 22 nF | 4 | TDK B32529C0223J000, 63 VDC, 5 mm pitch | https://www.tme.eu/en/details/b32529c0223j000/tht-film-capacitors/tdk/ |
| 47 nF | 2 | TDK B32529C0473J000, 63 VDC, 5 mm pitch | https://www.tme.eu/pl/details/b32529c0473j000/kondensatory-foliowe-tht/tdk/ |

Stock when checked:
- KEMET 10 nF: 12,676 in TME; 1.32 PLN gross each at quantity 1, 0.74 PLN gross each from quantity 10.
- TDK 22 nF: 7,130 in TME.
- TDK 47 nF: 2,238 in TME; 1.26 PLN gross each at quantity 1, 0.70 PLN gross each from quantity 10.

## 4. Physical support parts — not yet frozen

Add these during schematic/PCB closure:
- 5 × DIP14 sockets (optional but recommended for serviceability).
- 10 × 100 nF local supply bypass capacitors (one from each rail to 0 V per quad op-amp).
- Local bulk filtering on each simulator card, following the approved shared +12 V / 0 V / −12 V bus architecture.
- Power and audio connectors, test points, mounting hardware and any required board-edge clearances.

These support parts are not part of the 26 signal-capacitor count and are not represented in the audio transfer-function netlist.

## 5. Procurement caveats

- The resistor values are the exact active R0.7 values. Do not substitute nearest-E96 Bassman candidates from the rejected experiments.
- Yageo MFR-25FBF52 (or equivalent) is a 1%, 0.25 W, axial THT metal-film family candidate. Individual value stock and current price must be checked before purchase; do not assume every E192 nominal is in stock at one distributor.
- The active design has passed its 1% resistor / 5% capacitor Monte Carlo gate. Do not upgrade to 0.1% resistors or 1% film capacitors as a purchasing requirement.
- Final BOM cost is not yet closed because resistor stock, sockets, connectors, supply filtering and PCB support parts still need a consolidated distributor basket.
