# DN2540 vendor clarification and characterization plan R0.1

**Date:** 2026-12-03  
**Status:** evidence plan; no vendor response received and no physical measurements performed.

## 1. Purpose

Close the evidence gap before creating a DN2540 production model or integrating a two-device high-voltage cascode above the existing 2N5088 load cell.

Target factory conditions retained from the accepted reference:
- Plate nodes: PN1 = 270.549640 V / 1.384643 mA; PN2 = 276.549742 V / 1.324642 mA.
- Factory plate feed: 100 kΩ.
- Upper supply node D = 409.013943 V.
- Two-device stack is a research topology only. Each device is expected to share approximately half the stack voltage in the nominal first-order estimate, but actual sharing must be measured and simulated.
- THT discrete construction is mandatory by default; DN2540N5-G TO-220 is compatible with the user's assembly preference.

## 2. Official evidence and interpretation

Official Microchip datasheet DS20006717A:
https://www.microchip.com/content/dam/mchp/documents/APID/ProductDocuments/DataSheets/DN2540-Vertical-DMOS-FET-Data-Sheet-DS20006717.pdf

The datasheet lists linear amplifiers and constant-current sources as applications. It describes the vertical DMOS structure as free from thermal runaway and thermally induced secondary breakdown. This makes DN2540 a legitimate research candidate, not an automatically approved part.

Important distinction:
- Figure 2-3 is titled Maximum Rated Safe Operating Area and includes a TO-220 DC curve. Its plotted current axis extends down to 1 mA, so the 1.3–1.4 mA target is inside the displayed axis range.
- At the approximate 180–220 V per-device study region, the plotted TO-220 DC SOA boundary appears above the target current. This is encouraging screening evidence; do not infer a precise numerical margin from the raster graph.
- The datasheet explicitly warns that all typical performance graphs are statistical summaries from limited samples, are not tested or guaranteed, and may be outside warranted operating range. Therefore Figure 2-3 is not a guaranteed production SOA limit.
- Figure 2-8 transfer curves use a 0–0.40 A current scale. They do not resolve 1.3–1.4 mA.
- The specified VGS(OFF) range (-1.5 to -3.5 V) is measured at ID=10 µA and VDS=25 V. It does not bound the required operating current.
- The 125°C off-state leakage specification (1 mA at 0.8× maximum VDS, VGS=-10 V) is not an on-state transfer specification. It must nevertheless be included in startup/fault and hot leakage analysis.
- TO-220 pin 1=Gate, pin 2=Drain, pin 3=Source; tab=Drain. The tab is hazardous at the floating high-voltage node and must not be directly bonded to grounded metal.

Microchip product page reports DN2540 as In Production and identifies the datasheet:
https://www.microchip.com/en-us/product/DN2540

Microchip support guidance says SPICE models are generally listed on the product page and recommends a support case if the required model is not listed:
https://www.microchip.com/en-us/support

The product page currently does not expose a DN2540 SPICE model entry in the visible Design Resources listing. Treat model availability as unconfirmed and request clarification from Microchip; do not label a generic fitted model as manufacturer supplied.

## 3. Questions for Microchip technical support

Request a written response for the exact part DN2540N5-G:

1. Is continuous linear operation at ID=1.30–1.40 mA and VDS=180–220 V within the manufacturer's recommended DC operating area at TA=25°C and elevated ambient/case temperatures?
2. Can Microchip provide a guaranteed or characterized DC SOA limit at these operating points, rather than a typical graph only?
3. Can Microchip provide ID-versus-VGS transfer data, min/typ/max or sample distributions, at VDS=10–25 V and ID=0.5–5 mA, over temperature?
4. Is there transfer data at high VDS (approximately 150–250 V) and low current (approximately 1–3 mA), including leakage and thermal behavior?
5. What is the recommended method for biasing a DN2540 as a linear current-setting/cascode element when its source is floating?
6. Is there an official SPICE model, preferably with temperature behavior and high-voltage capacitances? If not, can Microchip supply model parameters or characterize the low-current transfer region?
7. Are there application notes or reliability restrictions for two DN2540 devices in a series stack with static and dynamic voltage sharing?
8. Confirm the TO-220 tab electrical connection and any mounting/insulation guidance for a floating drain at high voltage.

Do not claim that a support case has been submitted. This document is a prepared inquiry only.

## 4. Physical characterization plan — staged, not a DIY mains/high-voltage procedure

A qualified electronics laboratory should perform the characterization. The 409 V amplifier rail is potentially lethal. No user should build or probe an exposed high-voltage fixture based only on this note.

Stage A — sample identity and low-energy screening:
- Obtain multiple traceable DN2540N5-G samples from an authorized channel; record lot/date code.
- Verify pinout and tab continuity before energizing.
- At current-limited, low-energy conditions, record ID versus VGS at VDS=10–25 V over a set of controlled temperature points.
- Capture device-to-device spread and hysteresis/repeatability. Do not extrapolate these data to 200 V without evidence.

Stage B — high-voltage characterization (laboratory only):
- Use a purpose-built enclosed, interlocked, current-limited fixture with rated probes, controlled discharge and remote operation.
- Characterize the intended low-current region around 1.3–1.4 mA at representative VDS points, including the proposed 180–220 V per device, subject to Microchip's advice and lab safety review.
- Record ID, VGS, VDS, case temperature, ambient temperature, dwell time, and sample/lot ID.
- Measure both devices individually before testing the series stack.
- Test temperature dependence and drift after thermal soak.
- Determine whether the device remains stable and monotonic in the proposed region; stop on drift, oscillation, unexpected current rise, or leakage anomalies.

Stage C — two-device stack:
- Verify static voltage sharing over device mismatch and temperature.
- Verify dynamic sharing on controlled ramp-up, ramp-down, brownout, and loss of local bias.
- Test open/short faults in local bias and balancing components using an enclosed, current-limited setup.
- Confirm neither device approaches its breakdown rating under any tested transient; 400 V is an absolute rating, not an operating target.
- Confirm TO-220 drain-tab insulation and board creepage/clearance.

## 5. Model acceptance requirements

A provisional SPICE model may be created only after the available measured/vendor data are collected. It must:
- Be explicitly labelled provisional, not manufacturer supplied.
- Fit the low-current ID-VGS data, not merely the 100 mA transfer point.
- Include sample/temperature corners from actual evidence.
- Include gate leakage and drain leakage where they materially affect startup and voltage sharing.
- Include CISS/COSS/CRSS dependence with VDS as appropriate to the AC analysis.
- Be checked against measured DC operating points and small-signal response.
- Keep uncertainty visible; do not tune a single typical curve and call it a PASS.

## 6. Decision gate

DN2540 remains the preferred THT research candidate, not selected for production. Advance only if:
- Manufacturer clarification or adequate multi-sample data supports the low-current linear region.
- The two-device stack passes DC, thermal, SOA, startup/shutdown, bias-loss and fault analysis.
- Connected 20 Hz–20 kHz differential impedance and MIX magnitude/phase remain within project acceptance limits.
- A qualified physical test validates the model and the complete stack.

Until then:
- No production BOM selection.
- No PCB release.
- No connection to the complete Normal/Vibrato amplifier.
- Preserve the accepted tube reference and isolated 2N5088 results without repeating them.
