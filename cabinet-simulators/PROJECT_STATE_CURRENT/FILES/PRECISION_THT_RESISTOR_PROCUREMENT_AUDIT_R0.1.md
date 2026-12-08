# PRECISION THT RESISTOR PROCUREMENT AUDIT R0.1

Date: 2026-12-07
Starting restore point: R3.26 (commit f1216437962a789049533b5aba356961584e180b)

## Scope
Procurement screen for the existing precision feedback/summing resistor group in the Twin Reverb and Bassman cabinet-simulator networks. No circuit value is changed by this audit. Prices and stock are snapshots from indexed distributor pages and must be reconfirmed at checkout.

## Manufacturer series evidence
Yageo MFP is a through-hole axial metal-film family. The manufacturer specification defines:
- ±0.1% tolerance code B.
- 0.25 W options including MFP-25 / 25S family variants.
- ±25 ppm/°C option code D.
- E192 resistance-value series.
This establishes the family capability, but does not establish that every value is stocked in cut tape or low quantities.

## Exact-value procurement findings

| Required design value | Candidate / status | Procurement result | Decision |
|---|---|---|---|
| Bassman 5.62 kΩ | Yageo MFP-25BRD52-5K62 | Exact value, 0.1%, 0.25 W, axial THT. Mouser listing shows factory special order, non-stocked, 12-week factory lead time, 5,000-piece minimum/multiple, $0.175 each at full reel. | Electrically plausible candidate; not practical for a one-off or small build. Do not silently substitute 5.6 kΩ. |
| Twin 5.982 kΩ | Existing design target | 5.982 kΩ is not an E192 nominal value. The nearest standard E192 value is 5.98 kΩ, but no verified low-quantity THT 0.1% exact-value distributor listing was found in this screen. | Keep 5.982 kΩ as the design target pending a controlled 5.98 kΩ substitution simulation and sourcing confirmation. |
| Twin 102 kΩ | TE Connectivity YR1B102KCC | Exact value, 0.1%, 0.25 W, axial THT, ±15 ppm/°C. DigiKey marks active / available to order, not stocked; 24-week lead time and 2,000-piece minimum. Price snapshot $0.30345 each at MOQ. | Technically suitable candidate, procurement not viable for prototype quantity. |
| Twin/Bassman 10 kΩ | Yageo MFP-25BRD52-10K | Manufacturer product page confirms 10 kΩ, 0.1%, 0.25 W, axial MFP family. Previously identified distributor stock/pricing exists in the procurement notes. | Retain as preferred precision THT candidate, subject to final cart verification. |

## Important non-substitution rule
A stocked 5.6 kΩ Yageo MFP-25BRD52-5K6 is available at DigiKey in 0.1%, 0.25 W axial THT. It is not the 5.62 kΩ design value. The 0.36% nominal difference is outside a ±0.1% component tolerance and it must not be used as a drop-in replacement. Any deliberate value change requires rerunning both cabinet response and tolerance tests.

## Procurement conclusion
The precision resistor design values are not yet fully sourceable at prototype quantities from the audited distributor evidence. The 5.62 kΩ and 102 kΩ exact candidates are industrial reel / long-lead purchases. The 5.982 kΩ value remains an open sourcing item. Do not freeze the BOM around an unverified suffix, an inferred order code, or a 5.6 kΩ substitution.

## Next engineering gate
1. Retrieve the exact current resistor reference designators, values and counts from both netlists/BOM source.
2. Run a paired response comparison for 5.982 kΩ versus standard 5.98 kΩ, then a corner/Monte Carlo check using the actual ±0.1% part tolerance.
3. Search for a low-quantity axial 0.1% source for 5.62 kΩ and 5.98 kΩ, including alternate active manufacturers, but preserve THT preference.
4. Only then lock the BOM line items and total landed cost.

## Sources
- Yageo MFP manufacturer specification: https://www.yageogroup.com/component-documentation/download/specsheet/MFP-25BRD52-100K
  Defines the ordering code, E192 values, 0.25 W variants, ±0.1% and ±25 ppm/°C options.
- Mouser Yageo MFP-25BRD52-5K62: https://br.mouser.com/en/ProductDetail/YAGEO/MFP-25BRD52-5K62
  Exact 5.62 kΩ / 0.1% / 0.25 W part; factory special order, 5,000 minimum/multiple and 12-week factory lead time.
- DigiKey TE Connectivity YR1B102KCC: https://www.digikey.com/en/products/detail/te-connectivity-passive-product/YR1B102KCC/2389746
  Exact 102 kΩ / 0.1% / 0.25 W axial THT part; available to order, 2,000-piece MOQ and 24-week lead time.
- DigiKey Yageo MFP-25BRD52-5K6: https://www.digikey.at/en/products/detail/yageo/MFP-25BRD52-5K6/2058827
  5.6 kΩ stocked candidate; included only to document why it is not an exact-value replacement for 5.62 kΩ.

## Status
Procurement audit R0.1 only. No resistor substitution accepted; no simulation baseline changed. Full BOM remains OPEN.
