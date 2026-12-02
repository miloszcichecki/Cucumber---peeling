# AB763 heater/bias terminal audit and PI/NFB evidence update — R1.24

**Date:** 2026-12-02  
**Branch:** `main`  
**Factory sources:** C-FD AB763 schematic and matching C-FD chassis layout  
- Schematic: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
- Layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
**Independent cross-check:** Circuit Codex AB763 Twin, revision `8b3d43e73560aedcdfb3f46e6bb84c4e42d71741`, `amps/ab763-twin/layout.yaml`.

## 1. PI and NFB: detailed topology retained, with evidence grading

The factory C-FD schematic image visibly contains the PI long-tail pair, unequal 82 kΩ / 100 kΩ plate loads, two 0.1 µF PI output couplers, 0.001 µF channel-mixer input coupling, and the global feedback network associated with the speaker output. The independent layout reconstruction supplies explicit terminal endpoints:

- V6 pin 6: 82 kΩ hot plate branch and hot 0.1 µF output coupler to V7/V8 phase-grid bus.
- V6 pin 1: 100 kΩ cold plate branch and cold 0.1 µF output coupler to V9/V10 phase-grid bus.
- V6 pin 7: main 0.001 µF mixer coupling and 1 MΩ grid-return branch.
- V6 pin 2: 1 MΩ grid-return branch and additional 0.1 µF feedback-coupling branch.
- V6 pins 3 and 8: joined cathodes; 470 Ω between joined cathodes and tail junction.
- Both 1 MΩ grid-return branches terminate at the tail junction.
- 22 kΩ connects the tail junction to the feedback node.
- 820 Ω connects the speaker-output hot node to the feedback node.
- 100 Ω connects the feedback node to ground.
- An additional 0.1 µF capacitor couples the feedback node to V6 pin 2.

This is now the working terminal candidate for the factory trace. The component/function topology is strongly cross-source corroborated, but absolute NFB phase still depends on the output-transformer secondary/primary polarity. The 820 Ω source is assigned to the speaker-output hot node as the source-derived candidate; do not claim stability or negative-feedback polarity until transformer polarity and the loop sign are checked.

## 2. Output-transformer secondary interface

The independent reconstruction maps the TR3 secondary hot lead to the speaker jack tip and the speaker jack sleeve to chassis/common. It also takes the 820 Ω NFB feed from the same hot speaker-output node.

Record as:
- TR3 secondary hot → speaker output jack tip / nominal 4 Ω speaker interface;
- TR3 secondary common → speaker return/chassis reference;
- NFB 820 Ω source candidate → secondary hot / speaker tip.

The C-FD schematic identifies the factory output transformer TR3 as 125A29A in the export-model parts box and shows the speaker output interface. The matching layout supplies the physical lead-routing context. The exact transformer secondary winding construction, winding resistance, polarity dot and parasitic parameters remain OPEN. The nominal speaker load must ultimately be a frequency-dependent two-speaker cabinet model, not a fixed 4 Ω resistor.

## 3. Heater chain: independent reconstruction contains an invalid pin map

A significant audit issue was found in the independent Circuit Codex `layout.yaml` heater run. It declares the 6L6GC heater chain on octal pins 2/7, but for noval sockets it chains pin 4 to pin 5 and then continues from pin 5 to the next valve's pin 4. It does not connect pin 9 on the 12AT7/12AX7/7025 sockets.

That cannot be accepted as a complete 6.3 V heater pin map for these noval valves:
- 12AX7/7025 and 12AT7 use pins 4 and 5 as the two ends of the 12.6 V heater, with pin 9 as the centre tap;
- for 6.3 V operation, pins 4 and 5 are strapped together and one heater leg is applied to that joined pair; the other heater leg is applied to pin 9.
- 6L6GC heater pins are 2 and 7.

The independent reconstruction's declared noval chain therefore omits the pin-9 side and must **not** be copied into the canonical netlist. Its own pin-validation note only validates the pins it declares; it does not prove that the heater circuit is complete.

The factory C-FD layout visibly shows the paired green 6.3 V heater conductors and the annotation “TO ALL 6.3 VOLT HEATERS & PILOT LIGHT”. This confirms the supply distribution and physical heater pair, but the low-resolution image does not yet support a complete terminal-by-terminal transcription of every socket's 4/5 strap and pin-9 connection. Preserve the correct tube-basing requirement above as a hard electrical constraint, and keep each physical factory endpoint OPEN until directly traced.

### Heater closure ledger

| Item | Result | Status |
|---|---|---|
| Heater supply nominal | 6.3 VAC, paired green conductors, pilot lamp included | FACTORY SOURCE-TRACE |
| 6L6GC heater pins | 2 and 7 | TUBE BASING CONFIRMED |
| 12AT7/12AX7/7025 6.3 V configuration | pins 4+5 strapped; pin 9 opposite heater leg | TUBE BASING CONFIRMED |
| Factory winding centre tap/reference | Not conclusively visible/traced | OPEN |
| Per-socket factory pin-4/pin-5 strap and pin-9 endpoints | Not yet individually traced | OPEN |
| Circuit Codex noval 4→5 daisy-chain map | Incomplete; rejected as canonical heater wiring | REJECTED |

No artificial heater centre tap or grounding scheme is inserted into the factory model without source evidence.

## 4. Fixed-bias: current supported topology and unresolved terminals

The factory C-FD layout visibly shows the separate bias subassembly beside the pilot lamp:
- a 470 Ω / 1 W series resistor;
- a rectifier diode;
- a dual-section capacitor marking that appears as “50|50” in the layout reproduction;
- a 10 kΩ-L bias balance control;
- a white raw-bias lead and a conductor labelled approximately −52 V;
- two 220 kΩ phase-group grid-return branches in the output-stage circuit.

The independent layout reconstruction places the raw negative-bias lead at the balance control's upper lug, the two phase-group 220 kΩ grid-return branches at the wiper, and a 27 kΩ leg at the pot assembly. This is a useful candidate terminal map, but the factory drawing's exact lug orientation and the low-resolution capacitor marking must be rechecked before freezing the netlist.

**Important source discrepancy:** R1.17 recorded 25 µF / 50 V based on the independent schematic reconstruction; the physical layout reproduction appears to mark a dual 50|50 capacitor can. These may describe different sections/representations or a revision difference. Do not silently choose one. Record the bias filter as **factory value/rating unresolved** until the exact C-FD source and production revision are reconciled.

### Bias closure ledger

| Item | Result | Status |
|---|---|---|
| Separate negative-bias subsystem | Factory layout visible | SOURCE-TRACE |
| 470 Ω / 1 W series resistor | Factory layout visible | SOURCE-TRACE |
| Rectifier diode | Factory layout visible; type/polarity unresolved | PARTIAL |
| Filter capacitor | Layout marking “50|50”; schematic/secondary reconstruction differs | CONFLICT / OPEN |
| 10 kΩ-L balance control | Factory layout visible | SOURCE-TRACE |
| 27 kΩ pot-associated leg | Secondary reconstruction candidate | CROSS-SOURCE; factory lug trace pending |
| Raw bias / wiper / two 220 kΩ branches | Candidate terminal relationship from independent map | CROSS-SOURCE; factory endpoint trace pending |
| −52 V operating annotation | Factory drawing annotation, not an ideal source | SOURCE-TRACE |
| Exact diode polarity, capacitor polarity, pot lugs and loaded bias range | Not closed | OPEN |

The canonical bias supply remains a rectified, filtered and adjustable network. An ideal −52 V source is not accepted as the factory circuit.

## 5. Corrected source-quality conclusions

1. Do not use the independent Circuit Codex heater-chain endpoint list as a valid complete heater net.
2. Keep the 6.3 V noval heater configuration electrically valid: 4+5 strapped, pin 9 opposite leg.
3. Do not freeze the bias capacitor as 25 µF or 50+50 µF until the factory source discrepancy is resolved.
4. Keep NFB polarity OPEN until the OT winding polarity is known and the loop sign is verified.
5. Keep all complete-reference requirements from `docs/VALIDATION_PROTOCOL.md`: no reduced reference, no dummy block, no SPICE PASS before an actual complete connected run.

## 6. Current acceptance state

- PI terminal candidate (V6 pins 1/2/3/6/7/8): **CROSS-SOURCE CORROBORATED; FACTORY PIN TRACE PENDING**.
- PI/NFB network candidate including third 0.1 µF coupling capacitor: **CROSS-SOURCE CORROBORATED; FACTORY PIN TRACE PENDING**.
- TR3 secondary hot-to-speaker-tip and NFB 820 Ω feed: **CROSS-SOURCE CORROBORATED; winding polarity OPEN**.
- Output primary absolute phase / NFB loop sign: **OPEN**.
- Heater supply 6.3 VAC and pilot-light distribution: **FACTORY SOURCE-TRACE**.
- Correct noval heater configuration: **TUBE BASING CONFIRMED**.
- Factory per-socket heater terminal map: **OPEN**.
- Fixed-bias block topology: **PARTIAL SOURCE-TRACE**.
- Bias capacitor value/rating: **CONFLICT / OPEN**.
- Complete connected factory netlist: **NOT ASSEMBLED**.
- Full-reference SPICE validation: **NOT RUN**.
