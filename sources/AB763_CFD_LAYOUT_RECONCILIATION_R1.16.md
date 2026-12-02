# AB763 C-FD layout reconciliation and source corrections — R1.16

**Date:** 2026-12-02  
**Repository:** `miloszcichecki/Cucumber---peeling`, branch `main`  
**Factory schematic:** https://schematicheaven.net/fenderamps/twin_reverb_ab763_schem.pdf  
**Factory layout:** https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

This revision is a corrective source reconciliation based on direct inspection of the full-page C-FD schematic and chassis-layout images. It supersedes any earlier interpretation that is contradicted below. It remains a source-trace document, not a frozen netlist or simulation.

## 1. Critical corrections to R1.15 and earlier notes

### 1.1 Transformer identification box

The C-FD schematic's transformer box reads:

- **ON EXPORT MODEL — TR1 125P34AX**
- **TR1 — 125P34A**
- **TR2 — 125C1A**
- **TR3 — 125A29A**
- **TR4 — 125A20B**

Therefore the correct reading is:
- domestic/reference drawing TR1: **125P34A**;
- export-model TR1: **125P34AX**;
- TR2 choke: **125C1A**;
- TR3 output transformer: **125A29A**;
- TR4 reverb transformer: **125A20B**.

R1.15's wording “TR1 125P34X/125P34A” was imprecise: the export suffix shown is **125P34AX**, not 125P34X. This correction is authoritative for the C-FD sheet.

### 1.2 Main HT rectifier diode type

The factory C-FD schematic and layout images show **six rectifier diode symbols** arranged as two strings of three. The C-FD layout image does **not** legibly print a diode part number next to those symbols. Therefore:
- topology/count: six silicon rectifier positions, two three-device strings — source-visible;
- exact factory diode type: **NOT SPECIFIED / NOT CONFIRMED** by these two C-FD drawings;
- do not claim “1N4007” as a factory C-FD layout annotation;
- 1N4007 may be retained only as a separately sourced modelling/prototype candidate, not as a confirmed factory fitted part.

This corrects the overly strong wording in R1.15.

### 1.3 Factory node letters are not the later DIY board's B+ rail names

On the factory C-FD electrical schematic:
- boxed **A** marks the shared cathode network joining the Normal and Vibrato second-stage cathodes;
- boxed **E** marks the shared reverb-recovery / dry-mix-driver cathode network;
- boxed **B**, **C** and **D** mark the downstream power-supply filter nodes.

Do not import the later DIY layout convention in which A/B/C/D are relabelled B+1/B+2/B+3/B+4. In this project, retain the literal factory C-FD boxed labels and create separate unambiguous SPICE net names (e.g. `FACTORY_NODE_A_SHARED_CATHODE`, `BPLUS_NODE_B`, `BPLUS_NODE_C`, `BPLUS_NODE_D`).

### 1.4 Socket sequence and stage mapping

The C-FD chassis layout's lower socket row, read from left to right, is:

1. 6L6GC
2. 6L6GC
3. 6L6GC
4. 6L6GC
5. 12AT7
6. 12AX7
7. 7025
8. 12AT7
9. 7025
10. 7025

Cross-referencing the complete electrical schematic's functional tube labels gives the working stage map:

| Project designator | Tube | Function | Physical order from output-tube end |
|---|---|---|---:|
| V7–V10 | 6L6GC ×4 | Push-pull output quartet | 1–4 (individual identity to be assigned by tracing) |
| V6 | 12AT7 | Long-tail-pair phase inverter | 5 |
| V5 | 12AX7 | Tremolo oscillator / modulation | 6 |
| V4 | 7025 | Reverb recovery and dry mix-driver sections | 7 |
| V3 | 12AT7 | Reverb driver | 8 |
| V2 | 7025 | Vibrato-channel preamp | 9 |
| V1 | 7025 | Normal-channel preamp | 10 |

This confirms the project convention V1 Normal, V2 Vibrato, V3 reverb driver, V4 recovery/mix, V5 oscillator, V6 PI. It does not determine the exact physical left-to-right V7/V8/V9/V10 assignment to PI phase or OT primary half; that still requires individual plate-wire tracing.

## 2. Source-visible power supply wiring from the layout

The factory layout image clearly shows:
- two parallel horizontal HT rectifier strings, three diode symbols per string;
- two 340 VAC secondary leads routed to the rectifier strings;
- the rectified HT feed routed to the main circuit and reservoir network;
- the bias adjustment control marked **10K-L**;
- a negative bias output conductor marked **−52 V**;
- a bias supply area with a **470 Ω / 1 W** resistor and a filter capacitor marking that is not sufficiently sharp in this reproduction to freeze its full value/rating;
- the pilot light and a paired green heater feed marked **TO ALL 6.3 VOLT HEATERS**;
- the standby switch as a separate chassis control.

The electrical schematic shows the bias output/return topology and the two 220 kΩ output-grid return branches. The 10K-L is the bias adjustment control on the layout; do not silently replace it with a fixed source.

Still open:
- exact bias rectifier diode type/polarity and its winding source terminal;
- exact bias filter capacitor value/rating and polarity;
- 10K-L lug/wiper connection and range;
- exact −52 V bus split to the two 220 kΩ grid-return branches;
- exact heater winding centre/reference and individual socket pin connections.

## 3. Output-stage physical order and pin-trace procedure

The four 6L6GC sockets are the first four sockets in the layout row. The next socket is V6 PI. The layout confirms location, not the output phase pairing.

For each of the four physical 6L6GC sockets, record individually:
- pin 3 plate lead and its endpoint at one TR3 primary end;
- pin 4 screen feed and its individual 470 Ω resistor endpoint;
- pin 5 control-grid feed and its individual 1.5 kΩ stopper endpoint;
- associated coupling-capacitor phase branch and 220 kΩ bias-return group;
- pin 8 cathode/chassis connection;
- pins 2 and 7 heater connections;
- unused pins/lugs 1 and 6, including any external tie or unused state.

Do not assign V7–V10 phase groups from physical order alone.

## 4. Corrected source interpretation of power-supply nodes

The C-FD drawing's power-supply filter nodes B, C and D must be transcribed literally from their boxed labels. The shared cathode node A is a different circuit function. The HT reservoir and the downstream B/C/D filter capacitors remain distinct:
- two 70 µF / 350 V reservoir sections in series, each with a 220 kΩ / 1 W equalising resistor;
- three downstream 20 µF / 525 V filter sections at B, C and D;
- visible series supply resistors 4.7 kΩ and 1 kΩ in the downstream distribution;
- TR2 choke in the main supply path.

Exact node-to-resistor/capacitor and choke-terminal connectivity still requires terminal-level tracing. Do not assign each B/C/D node to a tube plate/screen solely from proximity or voltage annotations.

## 5. Status

- Domestic/export TR1 identity correction: **SOURCE-TRACE PASS**.
- Six-diode HT topology: **SOURCE-TRACE PASS**; exact diode part type **NOT CONFIRMED**.
- Factory A/E shared cathode nodes versus B/C/D supply filter nodes: **SOURCE-TRACE PASS**.
- Physical tube order and V1–V6 stage mapping: **SOURCE-TRACE PASS** at socket/function level.
- V7–V10 individual physical identity and push-pull grouping: **OPEN**.
- Bias winding/rectifier/filter terminal map: **OPEN**.
- Heater pin/reference map: **OPEN**.
- B/C/D filter and TR2 terminal-level map: **OPEN**.
- Complete connected netlist and SPICE validation: **NOT RUN**.
