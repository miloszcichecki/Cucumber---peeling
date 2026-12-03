# DN2540 two-device cascode — local-bias and voltage-sharing study R0.1

**Date:** 2026-12-03  
**Branch:** main  
**Status:** engineering study only; not a validated circuit, not a safety approval, and not a production BOM selection.

## 1. Purpose and preserved baseline

Continue from the DN2540 candidate checkpoint without repeating accepted reference work.

Preserve:
- Original tube reference M-030/M-034 as accepted.
- Isolated physical 2N5088 V1A/V1B 15 V characterization as PASS only in their isolated fixtures.
- Factory operating points: D = 409.013943 V; PN1 = 270.549640 V / 1.384643 mA; PN2 = 276.549742 V / 1.324642 mA; factory plate feed = 100 kΩ.
- Direct connection of a 30 V VCEO 2N5088 to the factory plate nodes remains BLOCKED.
- All discrete components remain THT by default. No direct SMD soldering.

## 2. Candidate and evidence

Preferred research candidate: Microchip DN2540N5-G, TO-220 THT, depletion-mode N-channel vertical DMOS, 400 V minimum BVDSX under the datasheet test condition.

The manufacturer lists linear amplifiers and constant-current sources as applications. The datasheet publishes a DC maximum-rated SOA graph, but explicitly warns that typical performance curves are statistical summaries from limited samples and are not tested or guaranteed.

Official sources:
- Product page: https://www.microchip.com/en-us/product/DN2540
- Datasheet DS20006717A: https://www.microchip.com/content/dam/mchp/documents/APID/ProductDocuments/DataSheets/DN2540-Vertical-DMOS-FET-Data-Sheet-DS20006717.pdf

Relevant published values:
- BVDSX minimum 400 V, tested at VGS = -5 V and ID = 100 µA.
- VGS(OFF) = -1.5 V to -3.5 V at VDS = 25 V and ID = 10 µA.
- IGSS maximum 100 nA at VGS = ±20 V, VDS = 0 V.
- ID(OFF) maximum 10 µA at maximum VDS and VGS = -10 V; a separate characterized hot condition states 1 mA at 0.8 × maximum VDS, VGS = -10 V, TA = 125°C.
- CISS typ. 200 pF / max. 300 pF; COSS typ. 12 pF / max. 30 pF; CRSS typ. 1 pF / max. 5 pF at the datasheet test conditions.
- TO-220 thermal resistance is listed as 29 °C/W; package power rating is conditional on mounting and case temperature.
- TO-220 tab is electrically connected to DRAIN.
- Pinout (front view, TO-220): pin 1 GATE, pin 2 DRAIN, pin 3 SOURCE; tab is DRAIN.

## 3. First-order operating envelope

Two devices in series are the minimum candidate stack for the 409.014 V factory rail. An ideal equal split is approximately 204.5 V/device. This is only an arithmetic reference; it is not proof of safe voltage sharing.

At the accepted factory currents:
- PN1: 1.384643 mA; ideal per-device dissipation at 204.5 V is approximately 0.283 W.
- PN2: 1.324642 mA; ideal per-device dissipation at 204.5 V is approximately 0.271 W.

These figures exclude switching/startup excursions, unequal voltage division, temperature rise, resistor losses and faults. The 400 V breakdown rating is not an operating target. Define a lower design ceiling per device with engineering margin before any hardware test.

## 4. Local source-referenced gate-bias concept

A possible self-bias topology to investigate is a source-degeneration resistor RS between each DN2540 source and the local lower-potential node, with that device's gate referenced to the lower end of its own RS. Under the intended current direction this creates:

VGS ≈ -ID × RS

This is a topology concept for simulation, not a released schematic. It avoids referencing the upper floating gate to chassis ground. Each device must have its own local network.

At the factory current range, the following are merely sweep starting points:

| RS | Approx. |VGS| at 1.324642 mA | Approx. |VGS| at 1.384643 mA |
|---:|---:|---:|---:|
| 680 Ω | 0.900 V | 0.941 V |
| 1.0 kΩ | 1.325 V | 1.385 V |
| 1.5 kΩ | 1.987 V | 2.077 V |
| 2.2 kΩ | 2.914 V | 3.046 V |
| 3.3 kΩ | 4.371 V | 4.569 V |

Do not infer the required VGS from VGS(OFF): that datasheet parameter is measured at only 10 µA, not at the required 1.3–1.4 mA. The typical transfer curves are not guaranteed and do not establish production corners at this low current. Sweep RS and device-model parameters only after a bounded model has been justified; confirm with physical characterization before selection.

## 5. Static and dynamic voltage sharing

A series pair does not guarantee equal VDS. Investigate separately:

1. Static sharing under device leakage spread, gate-bias spread, temperature and resistor tolerance.
2. Dynamic sharing during rail rise/fall, brownout, interruption of the 15 V bias, and fault conditions.
3. Sharing when one device is hot and the other cold.
4. The effect of gate/source bias components failing open or short.
5. Discharge paths and residual voltage after power-off.

A resistor placed across each D-S path can provide a static balancing path, but its value must be derived from a verified worst-case leakage envelope. Do not select a balancing resistor from the 25°C typical curve alone. The hot leakage line in the datasheet is especially important: its stated 1 mA condition is not the intended on-state operating point, but it prevents casually assuming negligible leakage at high temperature.

Dynamic equalization capacitors may be needed, but their values must be evaluated against the plate-node audio impedance and 20 Hz–20 kHz transfer. Do not add arbitrary capacitors across the devices before the AC impact is quantified.

The TO-220 drain tab is at high voltage. Do not attach it directly to a grounded or exposed chassis/heatsink. If heatsinking is required, use a rated insulating mounting system and verify creepage/clearance.

## 6. Required next validation sequence

A. Datasheet/model work
- Inspect and digitize the DN2540 DC SOA and transfer curves from the official PDF.
- Treat typical curves as statistical, not guaranteed limits.
- Determine whether a manufacturer SPICE model exists; if absent, create a clearly labelled provisional behavioral model fitted to published curves and mark its uncertainty. Do not call it a manufacturer model.
- Bound VGS/current behavior around 1.3–1.4 mA. The 10 µA VGS(OFF) limit alone is insufficient.

B. Separate simulation fixture
- Build a two-DN2540 stack with each local source-referenced self-bias network.
- Sweep RS across the exploratory values above and wider corners if needed.
- Sweep current target, VGS threshold, leakage, temperature, resistor tolerance and device mismatch.
- Add candidate static balancing networks only after leakage bounds are documented.
- Simulate rail ramp, bias-before-HV, HV-before-bias, bias loss, brownout, shutdown and single-component faults.
- Report each device's VDS, VGS, ID, dissipation and junction/case temperature proxy throughout every sequence.

C. AC impact
- Measure differential small-signal impedance and transfer at 20 Hz–20 kHz.
- Compare connected MIX magnitude and phase against M-030/M-034.
- Preserve the original 47 nF / 220 kΩ MIX branch and all cathode networks.

D. Physical gate
- Only after simulation and SOA review, create a current-limited, isolated, interlocked test fixture with suitable high-voltage probes and discharge provisions.
- Measure both VDS values and both VGS values under startup, steady-state, shutdown and thermal soak.
- No connection to the complete amplifier until all gates pass.

## 7. Current gate table

| Gate | State |
|---|---|
| Original tube reference M-030/M-034 | CLOSED / reuse |
| Isolated V1A 2N5088 15 V cell | PASS / isolated only |
| Isolated V1B 2N5088 15 V cell | PASS / isolated only |
| Direct 2N5088 factory-node connection | BLOCKED |
| DN2540 candidate datasheet screen | COMPLETE / screening only |
| DN2540 low-current model/corners | OPEN |
| Local source-referenced gate bias | CONCEPT ONLY |
| Static/dynamic voltage sharing | OPEN |
| Startup/shutdown/fault simulation | OPEN |
| SOA/thermal validation | OPEN |
| Connected 20 Hz–20 kHz validation | OPEN |
| Production BOM / PCB selection | NOT AUTHORIZED |

**Next action:** derive a bounded DN2540 low-current model from the official transfer and SOA plots, then use it in a separate two-device fixture. Do not integrate the pair into the connected Normal/Vibrato circuit yet.


## 8. Critical low-current transfer-curve limitation

Inspection of the official datasheet's Figure 2-8 (page 5) shows the transfer-current axis spanning 0–0.40 A. The plotted typical curves do not provide a useful guaranteed bound at 1.3–1.4 mA. The specified VGS(OFF) range is measured at 10 µA, roughly two orders of magnitude below the required load current, and is not a substitute for an ID-versus-VGS limit at the target current.

Consequences:
- Do not derive a guaranteed RS value from Figure 2-8 or VGS(OFF).
- A provisional SPICE fit at 1.3 mA would be extrapolation and must be labelled as such; it cannot establish production current corners.
- The model should carry a deliberately broad low-current threshold/transconductance uncertainty, but a numerical bound must not be invented from the graph.
- Obtain written manufacturer clarification or characterize multiple physical DN2540N5-G samples at the intended VDS, ID, VGS and temperature range before accepting the part.
- A per-device trim may help set nominal current, but it does not by itself prove temperature drift, startup behavior, aging or production spread.

This is now a blocking evidence gap for any DN2540 production decision. The candidate remains preferred for further research only, not selected.


## 9. SOA interpretation refinement after inspecting the datasheet PDF page image

The official Figure 2-3 is a maximum-rated SOA plot. Its current axis extends to 1 mA, so the 1.3–1.4 mA project current is within the plotted axis range. At the proposed approximately 180–220 V per-device region, the plotted TO-220 DC boundary appears above the target current. This is encouraging screening evidence and is more useful than a graph whose current axis stops at 5 mA.

However, do not claim a precise SOA margin from visual graph reading. The datasheet's own warning directly above the curves says the typical graphs are statistical summaries from limited samples and are not tested or guaranteed. Thus the SOA curve is not a guaranteed production limit. Manufacturer clarification and/or qualified physical characterization remain mandatory.

The transfer-characteristic plot is a different issue: its current scale is 0–0.40 A and does not resolve 1.3–1.4 mA. The 10 µA VGS(OFF) test also cannot be substituted for low-milliamp transfer data.


## 10. Critical topology correction — the cascode does not see the full 409 V rail

**This correction supersedes the two-device minimum-stack assumption in Sections 3, 5, 6, 7 and 9 wherever that assumption is based only on the 409.014 V supply rail.**

The factory 100 kΩ plate-feed resistor remains between D=409.013943 V and PN1/PN2. The high-voltage cascode transistor sits below the factory plate node and above the low-voltage 2N5088 collector. The prior 2SC4304 common-base review estimated a lower node around 14–15 V and a single high-voltage device drop around 256–262 V.

Using 14.3 V as a provisional lower-node value:
- PN1: VDS ≈ 256.25 V at 1.384643 mA.
- PN2: VDS ≈ 262.25 V at 1.324642 mA.

Consequences:
- One DN2540N5-G per cell is not ruled out by the nominal 409 V rail; its 400 V minimum rating exceeds the estimated 256–262 V cascode drop. Transient margin, SOA and startup conditions remain OPEN.
- The previous two-DN2540 stack is no longer the default architecture. Retain it only if measured/simulated transients or a revised operating point require a series stack.
- The original DN2540 low-current transfer gap remains: Figure 2-8 does not resolve 1.3–1.4 mA. The 10 µA VGS(OFF) test is still not a substitute.
- Preserve the original 100 kΩ resistor and its plate-node function. Do not treat the cascode device as a replacement current source without checking the complete incremental impedance and AC transfer.

The immediate DN2540 comparison should therefore be a **single-device common-gate/cascode cell**, not a two-device stack. The competing LND150 single-device candidate has better low-current typical curve visibility at high VDS and a manufacturer 1 mA current-source application note, but its guaranteed low-current behavior at the actual 256–262 V operating point still needs a qualified bound or physical characterization.
