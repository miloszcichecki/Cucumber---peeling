# Cascode continuation checkpoint — 2026-12-03 R0.1

**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `main`  
**Current task:** protect the accepted physical Normal V1A/V1B 2N5088 load cells from the original Fender high-voltage plate nodes using a THT high-voltage cascode.  
**Status:** architecture under investigation; no cascode simulation or safety gate has passed.

## User assembly constraint

THT is the default for all discrete parts. No direct SMD soldering by the user. ICs may be pre-mounted on adapters with THT pins. Design PCB for repair, probing and replacement.

## Reuse these accepted results

- M-030/M-034 original tube-reference data is accepted. Do not repeat the tube-reference campaign.
- V1A C1 isolated 15 V physical 2N5088 load cell: PASS only at its isolated fixture conditions.
- V1B C1 isolated 15 V physical 2N5088 load cell: PASS only at its isolated fixture conditions.
- Factory reference: D=409.013943 V; PN1=270.549640 V / 1.384643 mA; PN2=276.549742 V / 1.324642 mA; factory plate feed 100 kΩ.
- Direct connection of the 30 V VCEO 2N5088 to PN1/PN2 remains BLOCKED.

## Latest work

Added `docs/AB763_2SC4304_COMMON_BASE_CASCODE_PRELIMINARY_ELECTRICAL_REVIEW_R0.1.md`.

It defines a provisional single 2SC4304 common-base device above each existing 2N5088. First-order 15 V base reference implies Q_HV emitter/Q_MID around 14.3 V, Q_HV VCE around 256–262 V, nominal dissipation around 0.35 W per cell, and approximately 0.57 W if the plate node reaches the 409 V rail while current remains near target. These are arithmetic estimates only.

Critical manufacturer-data limitations:
- 2SC4304 hFE is specified at 0.7 A, not 1.3 mA.
- ICBO max 100 µA is specified at VCB=800 V; actual VCB and hot leakage need investigation.
- The forward SOA plot's lowest displayed current is 5 mA, above the 1.3–1.4 mA target.
- 2SC4304 is a high-voltage switching transistor, not a manufacturer-qualified linear pass device.
- No manufacturer 2SC4304 SPICE model was found in Sanken's public model list.

Therefore 2SC4304 is a THT research candidate, **not selected**. Do not claim SOA, thermal or model PASS from an arbitrary generic SPICE card.

## Next actions (in order)

1. Build a separate provisional cascode SPICE fixture using the official Central 2N5088 model and a clearly labelled, bounded 2SC4304 sensitivity model. Never merge fixture sources into a production netlist.
2. Sweep low-current beta (include deliberately pessimistic cases), VBE, leakage, temperature and high-voltage CCB/CJC. Report base current and bias-reference stiffness, Q_MID, 2N5088 VCE and current error.
3. Run factory 100 kΩ feed DC and startup/power-down sequences for both V1A and V1B. Include reference-before-HV, HV-before-reference, brownout, rail tolerance, and bias component faults.
4. Resolve manufacturer DC SOA at the real operating point. The target current lies below the plotted SOA range; unless this can be justified by authoritative evidence or a suitably qualified physical test, reject 2SC4304 for linear use.
5. Calculate thermal margins using TO-220F mounting, board copper and ambient assumptions.
6. Only after the above gates pass, run 20 Hz–20 kHz differential port impedance and connected MIX magnitude/phase against M-030/M-034. Preserve the physical 47 nF / 220 kΩ MIX branch and all cathode networks.
7. If 2SC4304 fails, evaluate a THT multi-device stack or another THT linear-rated high-voltage solution. Do not substitute an SMD device silently.

## Current gate summary

| Gate | State |
|---|---|
| Original tube reference | CLOSED / reuse |
| Isolated V1A 15 V characterization | PASS / isolated only |
| Isolated V1B 15 V characterization | PASS / isolated only |
| Direct 2N5088 factory-node connection | BLOCKED |
| 2SC4304 preliminary arithmetic/datasheet review | COMPLETE / screening only |
| 2SC4304 low-current SPICE model | OPEN |
| Cascode DC/startup | OPEN |
| DC SOA / thermal | OPEN |
| Connected AC/load matching | OPEN |
| Production BOM / PCB selection | NOT AUTHORIZED |

Do not repeat closed reference tests. Do not start connected Normal/Vibrato integration until the high-voltage cascode passes.


## Priority research-path update — DN2540

A better-matched THT linear candidate was identified after the 2SC4304 review:

- Microchip DN2540N5-G, TO-220 THT, 400 V depletion-mode vertical DMOS.
- Manufacturer explicitly lists linear amplifiers and constant-current sources; vertical DMOS is described as free from thermally induced secondary breakdown.
- Its typical DC SOA plot covers the low-milliamp region relevant to this load; this is more directly relevant than the 2SC4304 SOA plot, which bottoms at 5 mA.
- Because the factory rail is 409 V, do not use one DN2540 across the rail. Study two devices in series per cell, each with a source-referenced local gate bias and controlled voltage sharing.
- The typical SOA/transfer curves are not guaranteed. The TO-220 drain tab is live, and the gate bias must be local to the floating source. No simulation or safety PASS exists.

New design note: docs/AB763_DN2540_THT_LINEAR_HV_CASCODE_CANDIDATE_R0.1.md. The candidate screen was updated to make DN2540 the preferred research path and demote 2SC4304 to alternate status.

Next action: design a two-DN2540 source-referenced gate-bias/equalization fixture and derive bounded gate-bias/current corners from the manufacturer transfer curves before writing a production netlist.


## Follow-on study — two-device DN2540 local bias and sharing

Added `docs/AB763_DN2540_TWO_DEVICE_LOCAL_BIAS_EQUALIZATION_STUDY_R0.1.md`.

The note records a source-referenced self-bias concept (`VGS ≈ -ID × RS`), exploratory RS sweep points, the need to bound DN2540 behavior at 1.3–1.4 mA, and separate static/dynamic voltage-sharing gates. No resistor value, equalization network, SPICE model, safety margin, or production topology is approved.

Next action: derive a bounded low-current DN2540 model from the official transfer and DC-SOA plots, then build a separate two-device fixture. Do not integrate into connected Normal/Vibrato until DC, startup/shutdown/fault, SOA/thermal, and AC gates pass.


## Critical evidence gap — DN2540 low-current transfer

After inspecting the official datasheet Figure 2-8 (page 5), the typical transfer plot is too coarse at 1.3–1.4 mA to establish useful production corners. The specified VGS(OFF) range is measured at 10 µA and cannot be substituted for an ID/VGS limit at the required operating current.

The two-device bias/equalization study now records this as a blocking evidence gap. Do not fit a narrow or falsely precise model from the plot. Next gate is written Microchip clarification and/or multi-sample physical characterization at the intended current, VDS and temperature, followed by a bounded provisional SPICE model and separate fixture.


## DN2540 evidence refinement and next action

Inspected the official Microchip datasheet PDF page image and application note AN-D18. Figure 2-3 maximum-rated SOA has a 1 mA lower current-axis limit; the target 1.3–1.4 mA is therefore within the displayed axis range, and the plotted TO-220 DC boundary appears above the target around the proposed 180–220 V/device region. This is encouraging but not a guaranteed margin: the datasheet explicitly says the typical curves are statistical, not tested or guaranteed. Figure 2-8 transfer curves still do not resolve 1.3–1.4 mA.

Added:
- `docs/AB763_DN2540_VENDOR_CLARIFICATION_AND_CHARACTERIZATION_PLAN_R0.1.md` — prepared Microchip support questions, staged laboratory characterization, and model acceptance requirements.
- Updated `docs/AB763_DN2540_TWO_DEVICE_LOCAL_BIAS_EQUALIZATION_STUDY_R0.1.md` with the SOA interpretation refinement.

No vendor request was submitted and no physical measurement was performed. The next actionable gate is to submit the prepared questions to Microchip or obtain qualified multi-sample characterization. Do not claim DN2540 low-current transfer, SOA, thermal, startup, stack sharing, or safety PASS. Keep production selection and connected Normal/Vibrato integration blocked.
