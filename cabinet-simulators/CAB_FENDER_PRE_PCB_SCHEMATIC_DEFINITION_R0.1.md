# CAB-FENDER — pre-PCB electrical schematic definition R0.1

Date: 2026-12-07  
Branch: `cab-fender-twin-bassman`  
Status: electrical architecture and component values defined for the first two cabinet simulations; PCB geometry and connector part numbers intentionally remain open.  
Authority: R0.7 validated cascade netlists and `CAB_FENDER_CURRENT_BASELINE.md`.

## 1. Scope and release boundary

This document defines the electrical schematic to be drawn before PCB layout:
- one dual-simulation cabinet card containing Fender Twin 2×12 C12N and Fender Tweed Bassman 5F6-A 4×10 P10R;
- one central selector/interface board;
- the inter-board electrical interface and power distribution assumptions.

The Twin and Bassman filter networks remain exactly at the validated R0.7 values. The R0.7 simulation evidence is not reopened by documentation work. Any change to a filter value, filter topology, amplifier device, output isolator or load condition requires the relevant validation to be rerun.

This is not yet a fabrication release. The exact edge socket, edge-finger geometry, switch manufacturer/part number, board outlines, mains/PSU implementation, PCB routing and DRC remain open.

## 2. System signal architecture

### 2.1 Cabinet selector

Use one mechanically ganged **2-pole, 8-throw, break-before-make (non-shorting)** rotary selector for the eight logical cabinet simulations. The eight positions map to four dual-simulation cards:

| Selector position | Physical card | Logical circuit |
|---:|---|---|
| 1 | CAB-CARD-1 | Twin 2×12 |
| 2 | CAB-CARD-1 | Bassman 4×10 |
| 3 | CAB-CARD-2 | Future cabinet simulation 3 |
| 4 | CAB-CARD-2 | Future cabinet simulation 4 |
| 5 | CAB-CARD-3 | Future cabinet simulation 5 |
| 6 | CAB-CARD-3 | Future cabinet simulation 6 |
| 7 | CAB-CARD-4 | Future cabinet simulation 7 |
| 8 | CAB-CARD-4 | Future cabinet simulation 8 |

Only the first two positions are populated in the initial cabinet release. Unpopulated throws remain electrically open; do not install dummy loads or short unused inputs/outputs.

**Pole 1 — selected input**
- Pole-1 common receives the output of the central high-impedance input buffer.
- Throw 1 connects to Twin input.
- Throw 2 connects to Bassman input.
- Throws 3–8 connect to the inputs of future cabinet simulations.
- Exactly one module input is connected at a time.

**Pole 2 — selected output**
- Each module output, after its own validated 680 Ω series output isolator, connects to the corresponding pole-2 throw.
- Pole-2 common connects directly to the system OUTPUT jack.
- Do not fit per-throw bleeder resistors. In the initial build, only positions 1 (Twin) and 2 (Bassman) are populated and are the intended operating positions. Positions 3–8 are intentionally unused; selecting one may leave the output open/floating and can produce silence, hum or switching noise, but this is not an electrical-damage condition. No dummy circuits or shorting links are required.
- Exactly one module output is connected at a time.
- The switch must be break-before-make so two filter outputs are never momentarily paralleled.

This mapping means a single 2P8T switch really does select all eight logical simulations; it is not one switch per card. The eight throws are assigned to logical circuits, not to the four physical card slots.

### 2.2 Do not add a shared output buffer in this release

The R0.7 cabinet circuits already contain their final active stage and a 680 Ω output isolator per simulation. The validated capacitive-load screen is based on that arrangement. A common output buffer placed after the selector would change the validated output-stage loading and move the 680 Ω isolator to a different electrical location.

Therefore:
- retain the 680 Ω isolator on each cabinet circuit exactly where it is in R0.7;
- route the selected isolated output through pole 2 directly to OUTPUT;
- do not populate a shared output buffer in the first release.

If later measurements show that the selector/contact/cable load needs buffering, treat that as a circuit revision and revalidate it before adoption. This avoids adding an unnecessary active stage and preserves the existing R0.7 output evidence.

### 2.3 Central input buffer

The selector/interface board contains one unity-gain non-inverting input buffer:
- input connector -> high-impedance input node;
- 1.00 MΩ input resistor from input node to 0 V;
- TLE2071AIP single op-amp wired as a voltage follower;
- follower output -> pole-1 common;
- input and output grounds return to the analogue 0 V reference.

Use a 1 MΩ input impedance as the nominal guitar-input load. The input buffer is a new system-level stage not included in the cabinet-only R0.7 transfer-function deck; verify its real-device stability, input headroom, noise and loading in the interface-board validation before final hardware release. Do not change the R0.7 cabinet networks to compensate for it.

A dedicated input coupling capacitor is not included in the baseline because the design uses ±12 V rails and a 0 V signal reference. Add protection or RF filtering only if a documented input-transient/RF test justifies it.

## 3. Dual-simulation cabinet card — channel allocation

The first card carries both complete cabinet circuits. Each circuit has ten active amplifier sections; total: 20 sections, five TLE2074AIN quad packages. The separate selector/interface board uses one TLE2071AIP single amplifier in DIP-8.

Use five socketed 14-pin DIP packages. The following channel allocation is a proposed schematic reference designator map; it does not alter any electrical stage connections:

| IC/channel | TLE2074AIN DIP14 pins (OUT, IN−, IN+) | Function |
|---|---|---|
| U1A | 1, 2, 3 | Twin LF buffer |
| U1B | 7, 6, 5 | Twin LF HP2 active stage |
| U1C | 8, 9, 10 | Twin splitter buffer |
| U1D | 14, 13, 12 | Twin input inverter |
| U2A | 1, 2, 3 | Twin T1 MFB section |
| U2B | 7, 6, 5 | Twin T2 MFB section |
| U2C | 8, 9, 10 | Twin T3 MFB section |
| U2D | 14, 13, 12 | Twin T4 MFB section |
| U3A | 1, 2, 3 | Twin signed summer |
| U3B | 7, 6, 5 | Twin final LP2 stage |
| U3C | 8, 9, 10 | Bassman LF buffer |
| U3D | 14, 13, 12 | Bassman LF HP2 active stage |
| U4A | 1, 2, 3 | Bassman LF output buffer |
| U4B | 7, 6, 5 | Bassman input inverter |
| U4C | 8, 9, 10 | Bassman B1 MFB section |
| U4D | 14, 13, 12 | Bassman B2 MFB section |
| U5A | 1, 2, 3 | Bassman B3 MFB section |
| U5B | 7, 6, 5 | Bassman B4 MFB section |
| U5C | 8, 9, 10 | Bassman signed summer |
| U5D | 14, 13, 12 | Bassman final LP2 stage |

For U1–U5 TLE2074AIN packages:
- pin 4 = +12 V;
- pin 11 = −12 V;
- each package gets a 100 nF bypass from pin 4 to analogue 0 V and a separate 100 nF bypass from analogue 0 V to pin 11.
- the DIP14 package pinout is the TI TLE2074/TLE2074A J/N/W pinout (top view): A = pins 1/2/3, B = 7/6/5, C = 8/9/10, D = 14/13/12.

For U6 TLE2071AIP (DIP-8, plastic package P): pin 2 = IN−, pin 3 = IN+, pin 4 = VCC− (−12 V), pin 6 = OUT, pin 7 = VCC+ (+12 V); pins 1, 5 and 8 are NC and must remain unconnected. Wire as a voltage follower by connecting pin 6 directly to pin 2; feed the buffered input to pin 3. Add one 100 nF capacitor from pin 7 to analogue 0 V and one from analogue 0 V to pin 4 close to U6. This is the TI Figure 5-1 D/P-package pinout, not the ceramic JG pinout.

Unused quad sections are not expected on the cabinet card: all 20 amplifier sections are allocated. Keep the actual TLE2074AIN pinout from the TI datasheet when drawing the symbol/footprint; do not infer package pin numbers from the abstract channel names.

### 3.1 Twin R0.7 network

Use the exact R0.7 component values and topology in:
`device-validation/CAB_FENDER_FULL_CASCADE_AC_R0.7.cir`

Block order:
1. 31.0 kΩ / 47 nF dipole LF section and U1A buffer.
2. Two 22 nF capacitors, 63.4 kΩ / 63.4 kΩ, 100 kΩ / 97.6 kΩ active HP2 and U1B.
3. 9.09 kΩ series / 10.0 kΩ shunt attenuation.
4. U1C unity splitter.
5. U1D unity inverter for dry/reference and negative T2 branch.
6. T1–T4 parallel MFB sections U2A–U2D, all using 10 nF capacitors.
7. Signed summing stage U3A.
8. Final two-pole Sallen-Key low-pass U3B, using 2.21 kΩ / 2.21 kΩ, 10 nF / 10 nF and 10.5 kΩ / 5.11 kΩ gain network.
9. 680 Ω series output isolator to the Twin output pin.

### 3.2 Bassman R0.7 network

Use the exact R0.7 component values and topology in the same R0.7 AC deck:
1. 33.2 kΩ / 47 nF dipole LF section and U3C buffer.
2. Two 22 nF capacitors, 75.0 kΩ / 75.0 kΩ, 13.8 kΩ / 10.0 kΩ active HP2 and U3D.
3. 12.4 kΩ series / 10.0 kΩ shunt attenuation and U4A output buffer.
4. U4B unity inverter for dry/reference and negative B3 branch.
5. B1–B4 parallel MFB sections U4C, U4D, U5A, U5B, all using 10 nF capacitors.
6. Signed summing stage U5C.
7. Final two-pole Sallen-Key low-pass U5D, using 2.64 kΩ / 2.61 kΩ, 10 nF / 10 nF and 10.0 kΩ / 5.11 kΩ gain network.
8. 680 Ω series output isolator to the Bassman output pin.

**Important:** use the component values in the active R0.7 deck and BOM, not rounded values in prose or historical R0.5/R0.6 documents.

## 4. Supply and decoupling

- Cabinet card supply: +12 V, analogue 0 V, −12 V.
- Selector/interface board supply: same rails.
- All five cabinet-card TLE2074AIN packages receive local decoupling: one 100 nF ceramic/film capacitor from +12 V to 0 V and one 100 nF from −12 V to 0 V, placed close to each IC supply pins.
- Selector-board U6 receives the same two 100 nF local bypass capacitors.
- Provide local bulk filtering on each PCB: one 10 µF capacitor from +12 V to 0 V and one 10 µF from 0 V to −12 V. Use a voltage rating with suitable margin for a 12 V rail (25 V minimum for the proposed electrolytics).
- Observe electrolytic polarity: positive terminal to +12 V for the positive-rail capacitor; positive terminal to 0 V for the negative-rail capacitor.
- Power-return and audio-reference routing must be designed as a deliberate star/plane/trace topology; do not assume the connector's single 0 V contact can carry all return currents without a voltage-drop check.
- For the five TLE2074AIN packages, use the ±15 V datasheet supply-current values of 2.4 mA typical / 2.8 mA maximum per channel; 20 channels therefore budget 48.0 mA typical / 56.0 mA maximum per rail. The TLE2071AIP single buffer uses 2.48 mA typical / 2.92 mA maximum at ±15 V. Combined first-release planning total: 50.48 mA typical / 58.92 mA maximum per rail, no load. These are datasheet figures at ±15 V; confirm the actual ±12 V operating point/model and include output load, temperature, startup and future-module margin before PSU freeze. Datasheet: https://www.ti.com/lit/ds/symlink/tle2072a.pdf (TLE2074AI package/pinout and electrical-characteristics tables).

## 5. Selector/interface board — preliminary schematic

Reference designators:
- J1: INPUT jack/connector.
- R1: 1.00 MΩ input impedance resistor from J1 signal to analogue 0 V.
- U6: TLE2071AIP single op-amp, DIP-8, unity-gain input buffer.
- J2: keyed harness to the front-panel 2P8T switch (pole commons and eight throws per pole; reserve keyed/polarized mating).
- J3: cabinet-card/backplane interface for the selected input and eight returned outputs, as appropriate to the final backplane topology.
- J4: OUTPUT jack/connector.
- No spare amplifier channels are present on the selector/interface board.
- C_U6P and C_U6N: 100 nF local rail bypass at U6 supply pins.
- C_BULK_P and C_BULK_N: 10 µF local rail bulk capacitors.

The rotary switch is front-panel mounted and remains mechanically independent of the PCB. The switch-to-interface harness is keyed and strain-relieved. The PCB must not hang from the switch terminals or solder joints; use a chassis standoff/bracket if the board mass or harness load requires it.

## 6. Logical backplane interface

The exact physical pin numbers are deliberately not assigned until an edge socket is selected from its datasheet. The backplane is not one full-rack PCB: use multiple manageable PCB sections with a common external mechanical envelope, mounting-hole pattern and edge-socket/card datum. The first section serves the four cabinet-card slots; a separate section can serve microphone/output/utility functions. Interconnect sections using short, keyed harnesses or board-to-board connectors with an explicit pinout. Keep high-current supply returns away from low-level microphone signal returns; do not assume copper continuity between separate sections unless deliberately connected. The electrical functions to be carried are:

**Cabinet dual-simulation card**
- +12 V
- 0 V power return
- −12 V
- Twin input
- Twin output (after its 680 Ω isolator)
- Bassman input
- Bassman output (after its 680 Ω isolator)
- analogue signal reference/return as required by the final grounding scheme
- spare contacts for future revision and diagnostic/control needs

**Central selector/interface**
- buffered input to the selected circuit input path;
- eight individually returned module outputs routed to the selector's eight position inputs;
- selector common output to OUTPUT;
- +12 V / 0 V / −12 V;
- switch harness contacts and chassis connector/jack wiring.

Keep power contacts and low-level audio contacts grouped with appropriate return/guard contacts. Calculate contact current, voltage drop, creepage/clearance and simultaneous return currents before pinout freeze. Add spare contacts rather than sizing the edge connector to the absolute minimum.

## 7. Future microphone and cabinet expansion compatibility

- Cabinet platform capacity: eight logical speaker simulations on four dual-simulation cards. The first card initially contains Twin and Bassman; six future simulations are not part of this release.
- The microphone family has eight selectable microphone models/positions and two independent signal paths. Each path must be able to select any of the eight models independently, including selecting the same model on both paths at once. This is a separate selector domain; it must not be forced into the cabinet 2P8T switch.
- Each microphone path requires its own selection poles and level/control path. Exact pole count depends on whether each microphone module is mono or has additional position/control signals; define that from the microphone circuit before choosing its switch.
- Keep a common power/signal/backplane convention where practical, but do not assume microphone cards need the same active height or circuit area as cabinet cards.
- Reserve a dedicated OUTPUT module, PSU module and at least one utility/expansion position in the chassis/backplane capacity plan.

## 8. Open pre-PCB items

These items are intentionally deferred because they depend on mechanical or procurement choices, not because the Twin/Bassman filter schematic is incomplete:
1. Select exact 2P8T break-before-make switch and document terminal numbering/datasheet.
2. Select exact card-edge socket and mating PCB thickness/finish; then freeze contact count, pitch, finger dimensions, chamfer, keying and pin numbering.
3. Dimension the 2U chassis stack-up, including bottom metal, standoffs, backplane PCB thickness, edge-socket body, fully mated card insertion height, top retention strip, cover clearance and removal path.
4. Confirm TLE2074AIN input-buffer operation at ±12 V, input headroom/noise, and stability with the actual switch/backplane/cable capacitance.
5. Confirm PSU current, decoupling, return-current paths and thermal rise with all populated modules.
6. Complete exact Polish-stock and priced procurement basket for every resistor value and every mechanical/electromechanical part.
7. Complete schematic ERC, PCB routing, DRC and fabrication-process checks after dimensions/connectors are frozen.

## 9. Validation rule

The cabinet-only R0.7 simulation evidence remains valid for the unchanged Twin/Bassman circuits. The following are new system-level checks and must be run before hardware sign-off:
- central input buffer AC response and noise;
- input impedance and input headroom with realistic guitar-source resistance;
- switch/backplane insertion loss and crosstalk;
- output load and capacitive-cable response through the actual selected output path;
- power-up/pop/transient behaviour during break-before-make switching;
- complete ±12 V current and thermal test.

No fabrication-ready claim is permitted until those checks and the mechanical/PCB DRC gates are complete.

## 10. Superseding physical interface and ground architecture — 2×8 (2026-12-07)

This section supersedes the earlier 12-contact, duplicated-return and spare-contact statements in Sections 4 and 6. The physical card interface is 2×8; one 8-contact row is used and the other row remains NC. The active row carries +12 V, −12 V, PWR_0V, Twin IN, Twin OUT, Bassman IN, Bassman OUT and a separate AGND conductor. The separate AGND conductor preserves the user's inter-board audio-ground wiring requirement. AGND and PWR_0V must remain distinct across the harness; their single-point bond location is not yet assigned. Do not short them by default or route power-decoupling current through AGND. Verify the PSU star, both main-board grounds, jack sleeves, shields, chassis bond, supply return drop and op-amp reference before choosing the bond point. See CAB_FENDER_2X8_INTERFACE_AND_GROUNDING_R0.1.md. This interface correction does not alter the validated R0.7 Twin/Bassman filter networks.

## 11. PCB implementation addendum — temporary interface and ground star (2026-12-07)

The physical cabinet-card connector is 2×8. For PCB work, use a temporary replaceable 2×8 CAD footprint with 2.54 mm pitch and 2.54 mm row spacing; these are not final connector specifications. One row carries +12 V, −12 V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT and AGND. The second row is entirely NC. Do not delay the rest of the electrical layout for connector sourcing; keep the contact pads/footprint as a mechanically isolated replaceable block.

Map all circuit nodes represented by SPICE node 0 to AGND. Keep PWR_0V as a separate connector net. Add a configurable 0 Ω THT link R68 between PWR_0V and AGND immediately at the card power-entry star. All signal-network ground returns use AGND; all local rail bypass and bulk capacitor returns use PWR_0V. R68 is the sole on-card AGND↔PWR_0V bond. The complete system must be checked for any other PSU, chassis or inter-board bond before wiring; if another system star is intentionally used, R68 must be treated as a configurable link and not blindly duplicated.

Use the active machine-readable component/pin manifest CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv and the placement/ground plan CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md. This addendum does not alter any R0.7 filter values or topology.
