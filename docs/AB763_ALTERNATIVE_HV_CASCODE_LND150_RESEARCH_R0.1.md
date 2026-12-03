# Alternative high-voltage cascode paths — LND150 and architecture cross-check R0.1

**Date:** 2026-12-03  
**Branch:** main  
**Status:** comparative engineering screen only; no topology, SPICE model, safety gate or production part selected.

## 1. Scope and preserved constraints

Continue from the DN2540 two-device local-bias study. Do not repeat accepted M-030/M-034 reference work or isolated 2N5088 characterization.

Preserve:
- Factory plate node D = 409.013943 V.
- PN1 = 270.549640 V / 1.384643 mA.
- PN2 = 276.549742 V / 1.324642 mA.
- Factory plate feed = 100 kΩ.
- Direct connection of the 30 V VCEO 2N5088 to the factory plate nodes remains BLOCKED.
- Discrete parts default to THT; no direct SMD soldering.
- The upper protection device must preserve the small-signal load behavior of the original 100 kΩ plate feed. A constant-current-source application note is evidence of device capability, not proof that a constant-current source is an acceptable replacement for the factory load.

## 2. New strongest alternative: Microchip LND150N3-G

The LND150 is a 500 V N-channel depletion-mode lateral DMOS, normally on, available in TO-92 (THT). Microchip currently lists the LND150 as In Production. The manufacturer explicitly lists constant-current sources, high-voltage amplification and input protection among intended applications.

Official sources:
- Product page: https://www.microchip.com/en-us/product/lnd150
- Datasheet DS20005454A: https://www.microchip.com/content/dam/mchp/documents/OTH/ProductDocuments/DataSheets/LND150-LND250-N-Channel-Depletion-Mode-DMOS-FETs-Data-Sheet-20005454A.pdf
- Manufacturer application note AN-D10: https://www.microchip.com/content/dam/mchp/documents/OTH/ApplicationNotes/ApplicationNotes/AN-D10.pdf

### Published evidence

- BV_DSS minimum 500 V at VGS = -10 V, ID = 1 mA.
- IDSS = 1–3 mA at VGS = 0 V, VDS = 25 V.
- VGS(OFF) = -1 to -3 V at ID = 100 nA; do not use this as a 1.3 mA transfer specification.
- TO-92: PD = 0.74 W at TA = 25°C; theta_JA = 132°C/W.
- Figure 2-1 output curves extend to VDS = 500 V and ID = 0–6 mA.
- Figure 2-8 transfer curves are explicitly taken at VDS = 400 V and cover the low-milliamp region relevant to the project.
- Figure 2-3 is labelled Maximum Rated Safe Operating Area and includes a TO-92 DC curve.
- The datasheet warns that typical performance curves are statistical summaries from limited samples and are not tested or guaranteed. Treat the transfer curves as typical screening evidence, not guaranteed production limits.
- Manufacturer AN-D10 demonstrates an LND150 constant-current source from a 170 V rectified rail and says the LND1 can be used for linear regulation up to 450 V, with transient protection up to 500 V. It recommends not exceeding 600 mW dissipation in the TO-92 package. The note uses a 10 kΩ trim to set 1.0 mA and explicitly discusses lot spread in IDSS and VGS(OFF).

### First-order thermal check

If one LND150 had to dissipate the entire high-side drop at the target current, an approximate 399 V × 1.384643 mA is 0.553 W. This is below the 0.74 W absolute package figure at 25°C and below the AN-D10 600 mW recommendation, but with little margin. Using the datasheet linear power-derating line, available package power is about 0.592 W at 50°C ambient; 0.553 W leaves only about 39 mW. At 60°C ambient, the derated limit is about 0.533 W, below the estimated dissipation. This single-device arrangement is therefore not a robust default for a warm enclosed rack.

A two-LND150 series stack with a nominal equal split would dissipate approximately 0.276 W/device at 1.384643 mA and 199.5 V/device. This is a more attractive thermal screening point, but equal static/dynamic voltage sharing is not automatic and must be designed and verified. Do not select balancing resistor/capacitor values from typical curves alone.

### Why LND150 is materially better evidence than DN2540 for the next screen

DN2540 is rated 400 V minimum, below the 409.014 V factory plate rail, so a series pair is required even before considering transients. Its transfer plot does not resolve 1.3–1.4 mA.

LND150 has a 500 V minimum breakdown rating and, importantly, manufacturer typical output/transfer plots at VDS=400 V in the low-milliamp range. AN-D10 also provides an actual manufacturer reference design for a trim-adjusted 1 mA depletion-MOSFET current source and states its lot-spread considerations. This makes LND150 the next device to model and characterize, not an automatic production selection.

## 3. Other device/topology options

| Candidate | Relevant evidence | Disposition |
|---|---|---|
| 2 × DN2540N5-G, TO-220 | 400 V minimum per device; manufacturer lists linear amplifier/current-source use; DC SOA plot covers low-mA range but transfer curve is too coarse at 1.3–1.4 mA | Keep as parallel research candidate. Needs low-current characterization and stack sharing. |
| 1 × LND150N3-G, TO-92 | 500 V minimum; low-mA transfer curves at 400 V; manufacturer AN-D10 high-voltage current-source example; single-device dissipation near 0.55 W is thermally tight | Keep only as a benchmark/control case, not preferred for production thermal margin. |
| 2 × LND150N3-G, TO-92 | Same 500 V devices; nominal 200 V/device reduces per-device dissipation to ~0.28 W | **Preferred next simulation/characterization candidate**, conditional on voltage-sharing and low-current transfer proof. |
| 2 × onsemi MPSA42, TO-92 | 300 V VCEO each; active THT part; published SOA graph's lowest displayed current is 10 mA, far above 1.3–1.4 mA | Do not advance as linear production candidate without manufacturer SOA evidence or qualified physical characterization. |
| 2SC4304 | Earlier review found hFE specified at 0.7 A, SOA plot starts at 5 mA and no manufacturer SPICE model in Sanken's public model list | Retain only as rejected/low-priority alternate unless new manufacturer evidence appears. |
| Single high-voltage enhancement MOSFET (600–650 V class) | Could avoid series sharing, but gate drive/reference and linear SOA at ~1.3 mA must be proven; switching MOSFET headline voltage rating is insufficient | Architecture-level alternative only; do not select by voltage rating alone. |
| HV integrated/opto-isolated active controller | Could decouple gate bias from the high-side node, but adds isolation, startup, common-mode, compensation and failure-mode complexity | Defer unless passive local bias stacks fail. |

MPSA42 manufacturer source: https://www.onsemi.com/pdf/datasheet/mpsa42-d.pdf

## 4. Private Fender repository cross-check and reusable methods

Inspected the user's private repository:
- Repository: https://github.com/miloszcichecki/Fender-Twin-Reverb-simulator-
- Branch inspected: tube-head/ab763-reference-r0.6
- README points to the current master archive and the R45 restore point.
- Relevant records inspected: RACK15 A2 DC transfer audit and Fender RACK15 T1 candidate review.

Reusable ideas:
1. **A2 grid clamp architecture:** official TI OPA1656 plus a BC550C proxy, 1:10 sensing divider, explicit base/emitter/compensation current accounting and transient settling analysis. This is a useful low-voltage control/measurement pattern, but it is not directly reusable at the ~409 V plate node.
2. **T1 candidate comparison gate:** compare devices at the same source, load, supply, temperature and overload boundary; distinguish manufacturer-guaranteed values from typical curves and third-party model proxies.
3. **Release discipline:** a proxy-model DC transfer PASS is not a transient, physical-device, or production PASS. Preserve exact decks, model hashes, raw outputs and numeric acceptance limits.

No directly reusable high-voltage cascode/plate-load circuit was found in the private repository material inspected. The private repo's active rack design is a ±15 V semiconductor signal-core architecture; its A2/QMD1 blocks are low-voltage circuits. They provide useful validation methods, not a ready-made 400 V protection stage.

## 5. Next controlled engineering work

Priority order:

1. Build a separate **two-LND150N3-G** cascode/load-cell fixture using the accepted factory current points and original 100 kΩ feed function. Preserve the existing 2N5088 device and limit its VCE to a separately declared safe range.
2. Do not model the LND150 as an ideal constant-current source. Measure the incremental output resistance and audio-band transfer of the actual proposed cascode so the 100 kΩ factory plate-load behavior is not accidentally destroyed.
3. Create a provisional LND150 behavioral model fitted to the manufacturer curves at VDS≈400 V and low-mA current. Label it curve-fitted/typical, not manufacturer SPICE. Use broad sensitivity corners and explicitly state which corners are unsupported by guaranteed datasheet limits.
4. Evaluate two-device static and dynamic voltage sharing, including startup, shutdown, rail brownout, gate-bias loss, one device open/short, temperature mismatch, and resistor/capacitor failure.
5. Check each device's DC SOA, power, junction temperature and voltage margin. The datasheet SOA plot is screening evidence; confirm the target point with Microchip and/or qualified multi-sample lab characterization.
6. Compare the same fixture against two DN2540 devices. Do not assume the LND150 wins until the model and thermal/sharing checks are complete.
7. Only after isolated DC/transient/SOA/thermal gates pass, compare differential impedance and gain/phase over 20 Hz–20 kHz against M-030/M-034.
8. No connected amplifier integration, production BOM, PCB release or physical exposed-HV probing is authorized by this study.

## 6. Gate status after this review

| Gate | State |
|---|---|
| M-030/M-034 original tube reference | CLOSED / reuse |
| Isolated 2N5088 V1A/V1B characterization | PASS / isolated fixtures only |
| Direct 2N5088 connection to factory plate nodes | BLOCKED |
| DN2540 two-device stack | OPEN / research candidate |
| LND150 datasheet and application-note screen | COMPLETE / screening only |
| Two-LND150 local-bias stack | PREFERRED NEXT TEST, NOT VALIDATED |
| Single-LND150 thermal suitability in warm rack | MARGINAL / not preferred |
| LND150 low-current model/corners | OPEN |
| Static/dynamic sharing | OPEN |
| Startup/shutdown/fault behavior | OPEN |
| SOA/thermal validation | OPEN |
| Connected 20 Hz–20 kHz load matching | OPEN |
| Production BOM / PCB selection | NOT AUTHORIZED |


## 7. Critical topology correction — cascode device voltage is not the full 409 V rail

**This section supersedes the earlier first-order thermal calculation and candidate disposition in Sections 2, 3, 5 and 6 wherever they assume that one cascode device sees approximately 399–409 V or that a two-device LND150 stack is preferred.**

The original 100 kΩ factory plate-feed resistor remains between D=409.013943 V and the factory plate node:
- PN1 = 270.549640 V at 1.384643 mA.
- PN2 = 276.549742 V at 1.324642 mA.

The cascode transistor is placed below the factory plate node and above the low-voltage 2N5088 collector. The previous 2SC4304 review in the continuation checkpoint already used a single common-base high-voltage transistor, with its emitter/lower-device node around 14–15 V and estimated VCE around 256–262 V. Therefore the high-voltage cascode device is not connected directly across the 409 V rail.

Using a provisional 14.3 V lower cascode node:
- PN1 cascode VDS/VCE ≈ 270.549640 − 14.3 = 256.25 V; P ≈ 0.355 W.
- PN2 cascode VDS/VCE ≈ 276.549742 − 14.3 = 262.25 V; P ≈ 0.347 W.

This changes the candidate screen materially:
- A **single LND150N3-G per cell** is now the preferred next test, not a two-LND150 stack.
- At about 0.35 W, one TO-92 device has substantially better thermal margin than the erroneous ~0.55 W estimate. The two-device stack adds voltage-sharing and bias complexity without being required by the nominal static voltage.
- A single DN2540 may also be within its 400 V rating at ~256–262 V; the prior assumption that two DN2540 devices were the minimum stack because the supply is 409 V is superseded. The low-current transfer evidence gap remains.
- MPSA42 at ~256–262 V is below its 300 V VCEO rating, but its SOA evidence still does not cover the 1.3–1.4 mA operating point; it remains low priority.

The LND150 TO-92 dissipation estimate of ~0.35 W is below the manufacturer's 600 mW AN-D10 recommendation. Using the datasheet power-derating line, approximate package capability is 0.592 W at 50°C ambient and 0.533 W at 60°C. These are first-order thermal screens only; board layout, enclosure ambient, device spread and junction temperature still require validation.

**Updated next action:** build a single-LND150N3-G common-gate/cascode cell above the existing 2N5088, retain the factory 100 kΩ feed, and evaluate the actual lower-node bias, current setpoint, DC SOA, thermal corners and audio-band incremental impedance. Keep a single-DN2540 cell as the competing comparison. Do not build series stacks unless startup/transient voltage excursions or a future rail change demonstrate that they are needed.


## 8. MOSFET bias distinction — do not copy the BJT's 14.3 V emitter assumption

The 14.3 V lower-node value above comes from the earlier **BJT** common-base candidate with a nominal 15 V base reference and an assumed 0.7 V VBE. It is not a predicted LND150 source voltage.

For the LND150 common-gate candidate, the source node is determined by the selected gate reference and the actual VGS needed to obtain 1.32–1.38 mA. The typical LND150 curve suggests that the target current lies near VGS≈0 V (the graph is too coarse to freeze an exact setting); with a gate reference near +15 V, the source node may therefore sit close to, or slightly above, +15 V. The exact operating point must be solved from a bounded model and the complete 2N5088 cell.

Unlike the BJT candidate, the MOSFET does not require base current equal to IC/β. The datasheet gives IGSS ≤100 nA at VGS=±20 V and VDS=0 V; this is a useful low-gate-current indication, but it is not a guaranteed leakage specification at the actual high VDS. Measure/model gate leakage separately and verify that the reference remains stiff.

Use the 14.3 V case only as a conservative first-order comparison anchor. For the LND150, sweep the lower node around the 2N5088's demonstrated safe collector-voltage region and solve gate bias, ID and VDS together. Do not copy the BJT bias network unchanged.
