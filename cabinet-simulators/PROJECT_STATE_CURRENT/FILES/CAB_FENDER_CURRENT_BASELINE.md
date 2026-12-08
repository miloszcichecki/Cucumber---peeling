# CAB-FENDER — CURRENT AUTHORITATIVE BASELINE

**Canonical project state:** R0.7  
**Branch:** cab-fender-twin-bassman  
**Last validated design:** 2026-12-07  
**Scope:** Fender Twin 2×12 (Jensen C12N reference) and Fender Tweed Bassman 5F6-A 4×10 (Jensen P10R reference).  
**Do not mix with:** the separate Fender Twin AB763 amplifier reconstruction.

This file is the only current design index. Older R0.5/R0.6 netlists and experimental E96 candidate files are historical evidence, not the active circuit.

## 0. Latest interface correction — R0.1 (2026-12-07)

The physical cabinet-card interface is **2×8**, with one 8-contact row used and the other row entirely NC. The active row has +12 V, −12 V, PWR_0V, Twin IN/OUT, Bassman IN/OUT and a separate AGND conductor. This supersedes all earlier 12-contact/duplicated-rail pin-budget statements in the pre-PCB documents. AGND↔PWR_0V single-point bonding is still an engineering gate; do not short them by default. See [CAB_FENDER_2X8_INTERFACE_AND_GROUNDING_R0.1.md](CAB_FENDER_2X8_INTERFACE_AND_GROUNDING_R0.1.md). No connector, pin numbering or PCB is fabrication-frozen.

## 1. Active implementation

Use only these files for the current R0.7 design:

- cabinet-simulators/device-validation/CAB_FENDER_FULL_CASCADE_AC_R0.7.cir — complete ideal-op-amp reference cascade.
- cabinet-simulators/device-validation/CAB_FENDER_FULL_CASCADE_TLE2074_TI_R0.4.cir — complete TI TLE2074 Level-2 device cascade at ±12 V.
- cabinet-simulators/TLE2074_TI_SLOJ114_LEVEL2_R0.1.lib — TI model used for device validation.
- cabinet-simulators/device-validation/validate_full_cascade_r07.py — independent 2,001-point equation reference.
- cabinet-simulators/device-validation/validate_full_cascade_ngspice_r07.py — ideal ngspice comparison.
- cabinet-simulators/device-validation/validate_tle2074_full_cascade_r04.py — finite-device AC comparison.
- cabinet-simulators/device-validation/validate_tle2074_transient_r03.py — transient swing and amplitude-linearity validator.
- cabinet-simulators/device-validation/validate_practical_tolerance_r07.py — practical 1% resistor / 5% film-capacitor Monte Carlo.

The cap-load and loop-gain generators in device-validation use the R0.4 TI deck. The active workflow is .github/workflows/cab-fender-device-validation.yml.

## 2. Current R0.7 design decisions

- Twin LF: the Twin HP2 pair is now 63.4 kΩ / 63.4 kΩ; feedback-ground resistor 97.6 kΩ. Twin T4 feedback resistor is 16.9 kΩ. These are standard E96 1% values and replace the earlier non-series nominal values.
- Bassman: retain the previously validated nominal LF and upper-band values. In particular, keep the 13.8 kΩ HP2 gain resistor, B2 10.9 kΩ / 19.8 kΩ, B3 feedback 20.9 kΩ, summer feedback 5.56 kΩ and LP1 2.64 kΩ. Do not copy the rejected nearest-E96 Bassman substitutions.
- Output interface: 680 Ω THT series isolator after each final feedback node. The 100 kΩ jack load in the SPICE deck represents the external receiving input and is not a mandatory onboard shunt resistor.
- Supply: shared +12 V / 0 V / −12 V bus with local filtering on each simulator card.
- Mechanical interface: cabinet cards use one four-slot cabinet backplane and a 12-contact-per-card interface; microphone and OUTPUT/utility modules use separate backplane sections with independently sized connectors and pinouts. Cross-family electrical interchangeability is not required. A shared top-retention datum may be reused where practical. The cabinet-card envelope is 120 mm depth × 58 mm height as a provisional placement target only; the final height must be recalculated from the selected vertical edge-socket geometry. Final component placement, socket selection, edge finish and DRC remain open.
- Bassman geometry: TAD K-CBM reproduction, using L_eff = 0.5334 m as a documented partial-open dipole modelling convention. It is not a measured rear-opening path. Do not restore the withdrawn 75.4 L vented-box alignment.

## 3. R0.7 nominal response and SPICE validation

GitHub Actions run 47751003144 completed successfully:
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47751003144

| Metric | Twin 2×12 | Bassman 4×10 |
|---|---:|---:|
| 1 kHz gain | 1.002174 V/V | 0.989408 V/V |
| Full-band RMS error | 0.08772 dB | 0.05798 dB |
| Maximum absolute error | 0.17109 dB | 0.12587 dB |
| Frequency of maximum error | 41.6 Hz | 126.5 Hz |

Ideal ngspice versus independent equations:
- Twin maximum deviation: 0.1920% at 3 kHz.
- Bassman maximum deviation: 0.0831% at 4 kHz.
- All 18 comparison frequencies passed.

TI finite-device AC cascade:
- 20 TI Level-2 TLE2074 channels at ±12 V. The selector input buffer is a separate TLE2071AIP single-op-amp device and requires its own system-level simulation.
- Maximum deviation from ideal reference: Twin 0.0182 dB; Bassman 0.0077 dB.
- Device AC gate PASS.

## 4. Practical component tolerance gate

The active procurement gate is ordinary THT 1% resistors and 5% film capacitors. No hand selection or mandatory 0.1% / 0.25% resistor grades.

Run 47751003144 executed 512 deterministic independent samples, seed 20261207, across 2,001 points from 20 Hz to 20 kHz. It varied 67 fitted resistors by ±1% and 26 capacitors by ±5%; the two 100 kΩ external jack loads were held fixed.

| Metric | Twin | Bassman |
|---|---:|---:|
| RMS error p50 | 0.280 dB | 0.306 dB |
| RMS error p95 | 0.503 dB | 0.510 dB |
| RMS error p99 | 0.624 dB | 0.611 dB |
| Worst RMS in 512 samples | 0.790 dB | 0.739 dB |
| Maximum absolute error p50 | 0.633 dB | 0.737 dB |
| Maximum absolute error p95 | 0.994 dB | 1.184 dB |
| Maximum absolute error p99 | 1.257 dB | 1.394 dB |
| Worst absolute error in 512 samples | 1.605 dB | 1.529 dB |

- All 512/512 Twin samples passed: RMS ≤ 0.80 dB and max absolute error ≤ 1.70 dB.
- All 512/512 Bassman samples passed: RMS ≤ 0.75 dB and max absolute error ≤ 1.55 dB.
- Maximum sampled 1 kHz inter-channel mismatch: 0.544 dB (gate ≤ 0.75 dB).
- 95th-percentile worst-point error is approximately 1 dB for Twin and 1.18 dB for Bassman.

This is an independent-uniform tolerance screen, not an exhaustive simultaneous-corner, correlated-lot, temperature, aging or hardware-yield guarantee. The precision-grade Monte Carlo is optional diagnostic evidence and is not a procurement requirement.

## 5. Stability, loading and transient evidence

### Full 20-channel loop-gain screen

Run 47751003156 passed all 20 TI op-amp feedback loops. Minimum phase margin was 66.40° (Bassman LF buffer); maximum was 82.47° (Twin summer). No −180° crossing occurred in the 1 Hz–100 MHz sweep, so a finite gain-margin number was not available in that sweep.

### Loaded final-stage loop gain

Run 47751003170 passed all six cases:
- Twin and Bassman final LP stages with 100 pF, 470 pF and 1 nF loads.
- Minimum phase margin: 82.92°.
- Maximum phase margin: 84.21°.
- No −180° crossing in the sweep.

### Capacitive output-load screen

Run 47751003155 passed both outputs with 680 Ω series isolation and 100 pF, 470 pF, 1 nF, 2.2 nF and 4.7 nF external capacitive loads. No case showed more than 1 dB high-frequency output peaking. This is a full-cascade output-response screen; it complements but does not replace the direct loop-gain tests.

### Transient/headroom

Run 47751003144 passed:
- 2 Vpk at 1 kHz: maximum internal/output peak 4.8261 V; limit 8.0 V.
- 2 Vpk at 4 kHz: maximum peak 4.7755 V; limit 8.0 V.
- 4 Vpk at 4 kHz: maximum peak 9.5489 V; limit 10.5 V.
- Worst-case remaining swing margin in these tests: 0.9511 V.
- Output amplitude deviation from linear AC prediction stayed below 0.64%.

## 6. Pre-PCB schematic and BOM

- Electrical schematic definition: [CAB_FENDER_PRE_PCB_SCHEMATIC_DEFINITION_R0.1.md](CAB_FENDER_PRE_PCB_SCHEMATIC_DEFINITION_R0.1.md). This defines the dual-simulation card, exact R0.7 block order, 20-channel cabinet-card IC allocation plus single-op-amp selector buffer, TI TLE2074AIN DIP14 pin mapping, ±12 V decoupling, common input buffer, 2P8T selector truth table and logical backplane signals.
- Electrical BOM: [CAB_FENDER_BOM_PRE_PCB_R0.8.md](CAB_FENDER_BOM_PRE_PCB_R0.8.md). It closes the first-release value/quantity list: 67 filter-card resistors + 1 MΩ input-impedance resistor (68 total), 26 signal capacitors, five TLE2074AIN quad packages on the cabinet card plus one TLE2071AIP single op-amp on the selector/interface board, 12 × 100 nF local bypass capacitors, 4 × 10 µF board bulk capacitors, five DIP14 sockets and one DIP8 socket.
- The 2P8T selector is now mapped by logical simulation: positions 1–2 are Twin/Bassman on card 1; positions 3–8 map to future simulations on cards 2–4. Pole 1 routes the buffered input; pole 2 returns the selected per-card output.
- A common output buffer is deliberately omitted from the first release. Each filter already has its own validated final stage and 680 Ω output isolator; adding a shared output buffer after the selector would change the validated output loading. Any later addition requires a fresh system-level validation.
- Selector buffer is one TI TLE2071AIP single-channel DIP-8 device, not a spare channel on another quad package. The TI PSpice macro-model SLOJ112 is available but still needs importing/conversion and ngspice validation.
- Empty selector positions 3–8 are not intended operating positions in the first build. No per-throw bleeder resistors or dummy loads are fitted; if an empty position is selected, the output may be silent or pick up hum/switching noise, without creating an expected component-damage condition.
- The backplane is divided by module family: one manageable home-etched cabinet backplane PCB carries all four cabinet-card sockets; a separate microphone backplane and separate OUTPUT/utility section(s) are sized independently. These families do not need identical edge connectors or contact counts. Join sections with keyed, rated interconnects; retain shared mechanical mounting/retention datums only where useful.
- Dimensioned pre-PCB mechanical proposal: [CAB_FENDER_PRE_PCB_MECHANICAL_ENVELOPE_R0.1.md](CAB_FENDER_PRE_PCB_MECHANICAL_ENVELOPE_R0.1.md). It uses a 79.7 mm internal 2U reference envelope, a provisional 58 mm cabinet-card height placeholder (not fabrication-frozen), 120 mm card depth target, 25 mm slot pitch and one four-slot cabinet backplane PCB (100 × 140 mm target). The former 28-contact connector is withdrawn; cabinet cards require 12 contacts. Microphone and OUTPUT/utility backplanes will have independently sized interfaces. Exact socket/finish and final chassis confirmation remain acceptance checks.
- BOM value/quantity closure is not the same as a fully priced purchasing basket. Exact Polish stock for all resistor values, connector/selector/socket part numbers, PSU parts and chassis hardware remain open.

Confirmed candidate examples:
- TI TLE2074AIN, 14-PDIP, through-hole, active part: DigiKey Poland listing showed 334 in stock on 2026-12-07; 17.57 PLN net / 21.61 PLN gross each at qty 1. This is a Polish-localized listing, not TME; refresh before purchase. https://www.digikey.pl/en/products/detail/texas-instruments/TLE2074AIN/1676874
- TME alternative TL074ACN, 14-DIP THT, appeared in stock (snapshot approx. 965 pcs) at about 5.33 PLN gross each. It is not approved as a drop-in replacement: lower GBW/slew rate and higher offset/current require a separate full device-level validation before adoption.
- KEMET R82EC2100AA50J, 10 nF / 100 V / ±5% / THT: TME listed 12,676 in stock.
- TDK B32529C0223J000, 22 nF / 63 V / ±5% / THT: TME listed 7,130 in stock.
- TDK B32529C0473J000, 47 nF / 63 V / ±5% / THT: TME listed 2,238 in stock.
- Resistors: use 1% / 0.25 W axial metal-film THT family such as Yageo MFR-25 or equivalent. Individual stock confirmation for every nominal value remains a BOM task.

The two 100 kΩ external output loads are test assumptions, not fitted board components. No per-throw output bleeders are fitted: the initial operating procedure uses only populated selector positions 1 and 2. Selecting an empty position may result in silence or an undefined/noisy output, but is not expected to damage the circuit. Supply decoupling, five DIP14 sockets and one DIP8 socket are included in the pre-PCB BOM; connectors, PSU, local mechanical hardware and the final chassis parts remain open.

## 7. Superseded material — do not use as active design

- R0.6 complete cascade is historical; R0.7 is the current design.
- R0.5 and earlier PEQ candidates are historical.
- Nearest-E96 Bassman substitution attempts in validate_e96_nominal_practical_r06.py and validate_optimized_e96_practical_r06.py are rejected candidates. They are not the current Bassman values.
- The E96 optimization script is exploratory; only the Twin E96 substitutions explicitly listed in Section 2 are adopted.
- The old precision-grade Monte Carlo map is not the procurement specification. Use the R0.7 practical 1% / 5% gate.
- Do not use any older candidate deck or report unless a later checkpoint explicitly restores it.

## 8. Remaining release gates

The R0.7 cabinet circuits have passed nominal analytical, ideal ngspice, TI finite-device AC, practical passive-tolerance, transient/headroom, loop-gain and capacitive-load simulation gates. The first-release electrical value/quantity BOM and pre-PCB schematic definition are now documented. The design is **not yet fabrication-released**.

Still open:
1. Complete exact priced Polish procurement basket; verify all resistor values, DIP14/DIP8 sockets, capacitors and mechanical/electromechanical parts in stock.
2. Select the exact 2P8T break-before-make switch and the card-edge socket. Connector choice must precede edge-finger/pin geometry.
3. Dimension the 2U top-loading chassis stack-up, including bottom sheet/reinforcement, backplane standoffs, backplane PCB, edge-socket body/mating depth, top retention strip, cover clearance and vertical card extraction. The former 60 mm card height remains provisional; no tall vertical guide rails are planned.
4. Capture the schematic in the chosen CAD tool, verify symbol/footprint/pin mapping and run ERC. The current Markdown schematic definition is a circuit-level design specification, not yet a native CAD schematic file.
5. Validate the new central input buffer, realistic input impedance/source, selector contact/harness effects, crosstalk, switching transients and complete output load/cable response.
6. Verify maximum supply current, return-current paths and thermal rise for five TLE2074AIN quad packages plus one TLE2071AIP single op-amp and future populated modules. At the ±15 V datasheet conditions, the five TLE2074 packages budget 48.0 mA typical / 56.0 mA maximum per rail; the TLE2071 single buffer adds 2.48 / 2.92 mA. Combined: 50.48 / 58.92 mA per rail before signal load. Confirm the ±12 V operating point and margin. Final PSU design still requires output-load, transient, temperature and measurement margin.
7. Route the PCB(s), complete ERC/DRC and verify the actual single-sided THT fabrication process, edge-contact finish and test access.
8. Physical acoustic validation against the actual Twin and Bassman cabinets/drivers; Bassman rear-opening geometry remains a modelling convention.
9. Hardware prototype measurements including noise and distortion.

Do not reopen passed R0.7 AC, transient, loop-gain or load tests unless a circuit or component change invalidates them.


## 9. User clarification — family-specific backplanes and 12-contact cabinet cards (2026-12-07)

- The four cabinet-card slots share one manageable cabinet backplane PCB; do not build four separate single-slot backplane strips.
- The cabinet backplane carries four card-edge sockets at the current 25 mm slot pitch. Preliminary PCB envelope is 100 × 140 mm on the 110 × 145 mm metal base plate; verify footprints and mounting before freeze.
- Each dual-simulation cabinet card uses 12 required electrical contacts. The earlier 28-contact Yamaichi PS44 proposal and its 16-contact reserve are withdrawn.
- Microphone cards use a separate microphone backplane; OUTPUT/utility modules use a separate section/backplane. Their connector families and contact counts are selected independently from their own pin budgets. Cross-family card interchangeability is not a requirement.
- Shared 2U mounting/retention geometry may be reused where practical, but do not force identical connector types or electrical pinouts across module families.
- Tin-finished DIY edge pads are allowed as a candidate. The selected socket must be demonstrably compatible; gold-contact socket + tin-finished card pads is not assumed acceptable. Test an actual coupon before final card-edge artwork.


### Connector research update — tin/tin 12-contact candidate

KYOCERA AVX 9159-7X0 is a promising finish/contact-count candidate: the datasheet offers a 12-contact open-side variant, tin-plated spring contacts over nickel, compatibility with tin-plated mating pads, 1.5 ± 0.15 mm card thickness and 1.5 A/contact for 10–12 positions. Tin-plating durability is specified at 20 mating cycles. This is closer to the desired DIY finish than the former gold-contact PS44 proposal. However, the product family is a linear/coplanar PCB-mating connector; its suitability for the required vertical daughtercard into horizontal backplane arrangement, its mounting footprint and mechanical retention are not yet established. It is not selected/frozen. Source: KYOCERA AVX 9159-7X0 datasheet https://datasheets.kyocera-avx.com/9159-7X0.pdf and product page https://www.kyocera-avx.com/product/9159-7x0-series/.


The 58 mm card-height figure is not a frozen maximum: it was derived using the now-withdrawn Yamaichi PS44 socket dimensions. Recalculate the complete 2U stack-up after selecting a connector that actually supports the vertical daughtercard-to-horizontal-backplane orientation.

### Mechanical update — top retention (2026-12-07)

- Minimum clearance above the installed retention bar and fasteners to the inside of the top cover is 5.0 mm; the earlier 2.0 mm allowance is rejected.
- Preferred first implementation: a single slotted/notched aluminium flat bar, simple to fabricate at home. It may later be split into three or four sections without changing the card retention datum.
- Each card must have a dedicated bare-FR4 retention land with a copper-free keepout on both faces, including no tracks, pours, pads, vias, components, test points or solder joints. Prefer no soldermask in the contact patch.
- Bar geometry and land dimensions are not frozen until connector geometry and final card spacing are known.

## 10. PCB execution baseline — temporary geometry accepted (2026-12-07)

The exact mating socket is no longer a blocker to the card electrical layout. Use a temporary 2×8 CAD contact block at 2.54 mm pitch and 2.54 mm row spacing, one active row plus one all-NC row. Keep the contact block replaceable; later socket selection may change pad width, finger length, plating, chamfer and local footprint only. Preserve the R0.7 circuit and provisional 120 × 58 mm card envelope and 5 mm top retention keepout.

The first machine-readable card netlist is in CAB_FENDER_CARD_R07_COMPONENT_NETLIST_R0.1.csv (67 fitted filter resistors, 26 signal capacitors, five TLE2074AIN packages, 10 local 100 nF bypass capacitors, two local 10 µF bulk capacitors, R68 0 Ω ground-star link and temporary 2×8 interface). The placement/ground constraints are in CAB_FENDER_CARD_PCB_PLACEMENT_AND_GROUND_PLAN_R0.1.md. All SPICE node-0 signal returns map to AGND; PWR_0V remains separate at the connector and is bonded to AGND only through R68 at the card power-entry star. The full system must be checked for duplicate bonds before final wiring.

This authorizes placement and routing work to proceed; it does not mark the native schematic, routed copper, ERC, DRC or manufacturing artwork complete.
