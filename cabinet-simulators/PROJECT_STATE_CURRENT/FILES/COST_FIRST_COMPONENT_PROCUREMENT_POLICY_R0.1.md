# COST-FIRST COMPONENT PROCUREMENT POLICY R0.1

Date: 2026-12-07
Starting restore point: R3.27 (commit 0e12542a8a817c68ba65a6aec4a9cf6f8d489a1c)

## Purpose
Prevent the two one-off cabinet-simulator modules from being burdened with industrial reel minimums, unnecessary precision, or surplus components the builder is unlikely to reuse.

## New purchasing rules
1. Quote quantities at the actual build requirement, normally design quantity plus 2 spares or approximately 20% (whichever is practical), not 100 pieces by default.
2. Do not accept factory MOQ, reel MOQ, or long-lead special orders when a cut-tape / single-piece alternative exists.
3. Default passive tolerance is 1% for resistors and 5% for capacitors unless sensitivity analysis proves a tighter tolerance is necessary for response, matching, noise, bias, or stability.
4. Use 0.1% / 0.25% parts only on nodes where a paired sensitivity/corner analysis demonstrates a material benefit. Precision is not a goal in itself.
5. Where a design value is uncommon or expensive, compare: (a) nearest standard value in the same tolerance class, (b) a low-cost 1% part at the exact E96/E192 value, and (c) a two-resistor series/parallel implementation only if its added parts, thermal drift and layout cost are justified. Re-run the affected circuit and full response/tolerance tests before adopting any substitution.
6. Compare landed cost, not just unit price: VAT, shipping, handling/cut-tape fees, supplier minimum order and stock/lead time. Prefer consolidating the BOM into one or two EU suppliers where the total basket is lower.
7. Do not buy 100+ pieces of a unique value unless the total design quantity or a documented future use justifies it. Do not buy a full reel for these two modules.
8. Keep THT axial parts as the default. SMD remains acceptable only for ICs on preassembled THT adapters, consistent with the project's assembly constraints.

## Provisional price gates
- Ordinary 1% metal-film axial resistor: target <= €0.10 each at low quantity; accept up to €0.15 if exact value, availability or supplier consolidation justifies it.
- Precision 0.1% axial resistor: target <= €0.30 each at low quantity; anything higher requires a demonstrated circuit-level benefit and explicit BOM cost comparison.
- These are screening targets, not absolute engineering limits. A part above target is not automatically rejected if it uniquely solves a validated requirement.

## Verified low-quantity example: Bassman 5.62 kΩ
The previous audit focused on a Yageo MFP 0.1% exact-value part with an impractical factory minimum. A practical alternative exists:
- Yageo MFR-25FRF52-5K62RES: 5.62 kΩ, 1%, 0.25 W, axial THT, metal film; DigiKey Poland listing showed 578 in stock and €0.09 for one cut-tape part.
- Yageo MFR-25FTE52-5K62RES: same 5.62 kΩ, 1%, 0.25 W, axial THT; DigiKey Poland listing showed 631 in stock and €0.09 for one cut-tape part.
This is the preferred procurement direction, subject to confirming actual power dissipation and re-running the affected Bassman tolerance/response analysis with 1% rather than 0.1%. It is not yet accepted into the electrical baseline.

## Other precision lines
- Twin 5.982 kΩ is not a standard E-series nominal; test standard 5.98 kΩ and a practical 1% 5.98 kΩ part against the existing target before freezing.
- Twin 102 kΩ should be sourced as a normal low-quantity 1% E96 value if the circuit sensitivity permits; do not procure a 0.1% industrial reel part solely to preserve an unnecessarily tight nominal.
- Exact low-quantity MPN and current stock/price for 5.98 kΩ and 102 kΩ remain open. No unverified suffixes are assigned in this policy.

## Procurement evidence
- DigiKey Poland 5.62 kΩ filter: https://www.digikey.pl/en/products/filter/through-hole-resistors/5-62-kohms/53
  Indexed listing shows Yageo MFR-25FRF52-5K62RES and MFR-25FTE52-5K62RES, 1%, 0.25 W, axial, cut tape, single-unit price €0.09, stock 578 / 631 respectively.
- DigiKey EU 0.1% Yageo MFP 5.6 kΩ listing: https://www.digikey.de/en/products/detail/yageo/MFP-25BRD52-5K6/2059144
  Example of a precision 0.1% component with single-piece cut-tape availability but unit cost around €0.55; used as a comparison only, not as the exact 5.62 kΩ part.

## Electrical status
No value substitution is accepted by this report. The existing network baselines remain unchanged until the low-cost candidate values are simulated in paired response and tolerance tests.

## Status
Cost-first procurement policy established. Full priced BOM remains OPEN pending exact designator/value/count extraction, low-cost sourcing for the remaining precision nodes, and electrical revalidation of any value/tolerance changes.
