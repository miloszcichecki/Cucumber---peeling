# AB763 Normal V1A/V1B high-voltage cascode design gate — R0.1

> **Architecture supersession (2026-12-03):** The high-voltage cascode path described in this historical checkpoint/gate is no longer the semiconductor product direction. The final product is tube-free and uses one common symmetric low-voltage supply pair, with nominal voltage selected by full-connected comparison. Do not continue HV-cascode work to connect 2N5088 cells to factory PN1/PN2. Preserve the isolated ±15 V load-cell measurements as local port-characterization evidence only. See [common power architecture decision](AB763_SEMICONDUCTOR_POWER_ARCHITECTURE_DECISION_R0.1.md) and [V2B cascade brief](AB763_V2B_CASCADE_DESIGN_BRIEF_R0.1.md). The factory tube-reference model remains unchanged.

**Date:** 2026-12-03  
**Branch:** `main`  
**Status:** architecture candidate defined; no device selection or circuit PASS yet. THT serviceability requirement and candidate screen are documented in `docs/AB763_HV_CASCODE_THT_COMPONENT_POLICY_AND_CANDIDATE_SCREEN_R0.1.md`.

## 1. Design objective

Retain the already characterized low-voltage 2N5088 current-setting cell while preventing its collector from seeing the original 270–277 V plate nodes. A high-voltage NPN device is placed above the 2N5088 in a common-base/cascode arrangement.

This is a hybrid-reference load fixture for matching the original tube-stage loading. It is not a claim that the final low-voltage all-discrete product contains a 409 V supply.

## 2. Reference operating points to reproduce

Accepted M-034 baseline run 47122762275:
- V(D) = 409.013943 V.
- V(PN1) = 270.549640 V; V(KN1) = 2.076965 V; target current = 1.384643 mA.
- V(PN2) = 276.549742 V; V(KA) = 2.172413 V; target current = 1.324642 mA.
- Original plate feed resistors are 100 kΩ from D to PN1 and D to PN2.

## 3. Candidate cascode topology

For each load cell:
- Q_HV collector connects to the actual high-voltage plate node PN1 or PN2.
- Q_HV emitter connects to Q_MID.
- Q_HV base is held at a low-voltage, AC-bypassed reference (initial study range 13–15 V, not yet selected).
- Existing Q_LOAD = Central 2N5088 collector connects to Q_MID; its base-bias and emitter-resistor network remains the characterized low-voltage current-setting cell.
- Existing Q_LOAD emitter connects through the original 1 kΩ emitter resistor to KN1 or KA.
- The original KN1 1.5 kΩ / 25 µF and shared KA 820 Ω / 25 µF networks remain unchanged.
- The original 100 kΩ plate resistor from D to PN1/PN2 remains present. The 100 kH / 15 V fixture feed is removed from the connected high-voltage test.

Q_HV must operate common-base so its emitter/Q_MID voltage remains approximately fixed while the plate node swings. Its base bias must have sufficient DC stiffness and AC bypassing. Add explicit base-emitter discharge/bias paths and startup analysis; do not rely on a floating base.

## 4. First-order stress estimate (not a device approval)

If Q_MID is approximately 14 V:
- VCE_HV at V1A nominal ≈ 270.55 − 14 = 256.55 V.
- VCE_HV at V1B nominal ≈ 276.55 − 14 = 262.55 V.
- Q_HV nominal dissipation ≈ 256.55 V × 1.384643 mA = 0.355 W (V1A).
- Q_HV nominal dissipation ≈ 262.55 V × 1.324642 mA = 0.348 W (V1B).

At rail D = 409.01 V, startup and transient excursions can increase the device stress substantially. The first-order values are only a nominal operating estimate. The final design must calculate worst-case VCE, IC, PD and junction temperature from the full connected DC/transient simulation and use the datasheet SOA, not just headline voltage and power ratings.

## 5. High-voltage device research candidates — none selected

### Leading THT candidate: Sanken 2SC4304 (TO-220F)

- Sanken lists 2SC4304 as ACTIVE. Official datasheet: VCEO=800 V, VCBO=900 V, TO-220F-3L fully insulated THT package, IC=3 A, PC=35 W at Tc=25°C.
- Datasheet includes forward DC SOA and natural-cooling derating curves. However, the SOA graph bottoms at 5 mA, above the 1.3–1.4 mA target current; it does not directly certify this operating point. hFE is specified at 0.7 A and typical hFE graph starts around 10 mA, so low-current model uncertainty is significant.
- First-order nominal dissipation is about 0.35 W per cell; the 409 V rail product at target current is about 0.57 W. These are arithmetic bounds, not startup simulation.
- Next test: evaluate one 2SC4304 common-base device above the existing 2N5088, using the original 13–15 V base-reference concept. No part or circuit is selected yet.
- No manufacturer SPICE model has been confirmed. See `docs/AB763_HV_CASCODE_THT_COMPONENT_POLICY_AND_CANDIDATE_SCREEN_R0.1.md`.

### THT fallback: ST BUX87 (TO-126 / SOT-32)

- Through-hole package; official ST datasheet gives VCEO=450 V, VCES=1000 V only at VBE=0, IC=0.5 A and a forward-bias SOA graph with a DC-operation boundary.
- A single BUX87 directly across the 409 V factory rail is rejected for insufficient VCEO margin (about 41 V nominal before startup/transient allowance).
- Next topology to investigate: two BUX87 devices in series/common-base cascode per load cell, with first-order intermediate bias targets around 15 V and 140 V. These are starting values only; no circuit or SOA pass is implied.
- Low-current model quality is unresolved: published hFE test points are well above the ~1.3–1.4 mA operating current. Build a datasheet-bounded model and keep SOA as a separate datasheet/thermal gate.
- See `docs/AB763_HV_CASCODE_THT_COMPONENT_POLICY_AND_CANDIDATE_SCREEN_R0.1.md`.

### SMD comparison candidate: DSSHV8560E — not a primary implementation choice



Diodes Incorporated DSSHV8560E:
- Official datasheet states 600 V VCEO/V CES, 0.5 A continuous IC, SOT223.
- Thermal ratings depend on PCB copper: 2 W at 25 mm × 25 mm 2 oz copper; 0.88 W on the minimum recommended pad layout.
- Datasheet gives Cobo about 6.5 pF and Cibo about 420 pF under its stated test conditions.
- A targeted search has not yet located a public DSSHV8560E SPICE model; the manufacturer page says additional technical documents are available by request. Confirm model availability with the vendor before relying on a device-specific simulation.
- The official datasheet includes a DC SOA graph. First visual inspection suggests the nominal 1.32–1.38 mA at approximately 257–263 V may lie inside the DC curve, but exact curve read-off, worst-case transient voltage/current and temperature derating still require quantitative verification. Do not infer safety from the headline VCEO alone.

Therefore DSSHV8560E is an **SMD comparison candidate only** under the user's THT-first serviceability requirement. Do not put it in the production BOM or label the cascode safe based only on 600 V VCEO and nominal dissipation.

## 6. Mandatory validation gates

A. Model gate
- Obtain a manufacturer model, or create a transparent datasheet-bounded model with clearly documented limitations.
- Match the datasheet's available DC gain, leakage, capacitance and temperature characteristics at the relevant low current.
- Do not claim SOA from a generic Gummel-Poon model.

B. DC and startup gate
- Run both V1A and V1B at nominal and supply/corner conditions.
- Verify Q_LOAD VCE stays below a conservative limit (initial design target <=15 V at all corners; absolute limit remains 30 V).
- Verify Q_HV VCE peak has generous margin below 600 V.
- Verify Q_HV base current and base-bias reference stiffness; check startup, power-down and rail sequencing.

C. Thermal and SOA gate
- Calculate Q_HV dissipation at worst-case rail/current.
- Use the actual PCB copper geometry and ambient-temperature derating.
- Check manufacturer DC SOA/thermal limits at the actual VCE/IC operating point. If no suitable SOA evidence exists, reject the device or redesign to a topology with documented linear operation.

D. AC/load-matching gate
- Preserve the original 100 kΩ plate feed, V1A/V1B physical current-setting network, original cathode networks, tone stack/pots and 47 nF / 220 kΩ MIX branch.
- Compare connected MIX magnitude/phase and relevant node voltages against M-030/M-034 across 20 Hz–20 kHz.
- Include Q_HV capacitances and bias bypass network; do not idealize them away.
- Only a successful connected test can close the Normal load integration gate.

## 7. Explicit non-claims

- The isolated 15 V C1 tests remain valid characterization data, not a production-ready high-voltage load.
- DSSHV8560E is not approved or selected.
- No connected V1A/V1B physical load integration has passed yet.
- Do not repeat M-030/M-034 original tube-reference campaigns.
