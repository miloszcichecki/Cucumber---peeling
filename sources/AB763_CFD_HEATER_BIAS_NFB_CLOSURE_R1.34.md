# AB763 C-FD heater, bias and NFB terminal closure — R1.34

**Date:** 2026-12-02  
**Authority:** Fender Twin Reverb AB763 C-FD schematic + matching C-FD chassis layout  
**Supplementary:** RCA 12AT7 and 6L6GC data sheets; 12AX7/7025 basing data  
**Rule:** the factory drawings establish circuit wiring. Tube data sheets only identify the heater electrodes and electrical ratings.

## 1. Heater system — complete socket map

The factory layout shows the green heater pair leaving the power-transformer area, passing the pilot lamp and continuing as the twisted 6.3 V heater run marked **TO ALL 6.3 VOLT HEATERS**. The C-FD amplifier has four 6L6GC output bottles and six noval bottles (V1–V6). All heater elements are connected in parallel across the same two 6.3 VAC conductors; the wire run passes each socket and branches to the heater terminals. It is not a series chain through the heater elements.

Define the two green winding conductors as `H1` and `H2`. Because the factory drawing identifies both conductors as GREEN and does not distinguish them by colour, H1/H2 are neutral net names; swapping both labels changes no electrical function.

### 6L6GC sockets

| Socket | Tube | H1 | H2 | Manufacturer basing |
|---|---|---|---|---|
| V7 | 6L6GC | pin 2 | pin 7 | RCA 6L6GC |
| V8 | 6L6GC | pin 2 | pin 7 | RCA 6L6GC |
| V9 | 6L6GC | pin 2 | pin 7 | RCA 6L6GC |
| V10 | 6L6GC | pin 2 | pin 7 | RCA 6L6GC |

The 6L6GC heater is one 6.3 V element between pins 2 and 7. The four output sockets are parallel branches across H1/H2.

### Noval sockets

For every 12AT7, 12AX7 or 7025 B9A socket, the 6.3 V heater connection is:
- `H1` → pins 4 and 5 strapped together;
- `H2` → pin 9.

| Socket | Factory tube / stage | H1 | H2 |
|---|---|---|---|
| V6 | 12AT7 phase inverter | pins 4+5 | pin 9 |
| V5 | 12AX7 tremolo | pins 4+5 | pin 9 |
| V4 | 7025 reverb recovery / mix | pins 4+5 | pin 9 |
| V3 | 12AT7 reverb driver | pins 4+5 | pin 9 |
| V2 | 7025 Vibrato channel | pins 4+5 | pin 9 |
| V1 | 7025 Normal channel | pins 4+5 | pin 9 |

The noval pin assignments are confirmed by RCA 12AT7 basing and the 12AX7/7025 manufacturer basing diagram. The heater elements are therefore parallel branches; pins 4 and 5 are not successive tube-to-tube series links. The common H1 bus includes the local 4–5 strap at each noval socket.

### Pilot lamp and heater reference

- Pilot lamp is connected across H1 and H2, in parallel with the tube heaters, as drawn in the factory layout.
- The factory power-transformer drawing/layout provides the heater reference connection to INTERNAL GROUND; this is the transformer heater reference/centre connection, not two invented 100 Ω artificial-centre-tap resistors.
- Do not add a pair of 100 Ω artificial centre-tap resistors to the factory reference netlist unless modelling a separately documented replacement transformer with no usable heater centre tap.
- H1/H2 absolute AC phase is not functionally significant to the heater loads; preserve the grounded reference/centre connection shown by the factory transformer drawing.

### Heater current check

Using manufacturer nominal heater currents:
- 4 × 6L6GC × 0.90 A = 3.60 A;
- 6 × noval 12AT7/12AX7/7025 × 0.30 A = 1.80 A;
- tube-heater subtotal = **5.40 A at 6.3 V**;
- add the pilot-lamp current according to the actual lamp fitted.

This is the minimum nominal winding-load check; the pilot lamp is additional. The factory transformer winding's exact continuous-current rating is not printed on the C-FD sheet and must not be invented.

## 2. Fixed-bias supply — factory topology

The factory C-FD layout shows the bias subassembly beside the power transformer and pilot lamp:
1. separate bias tap lead from TR1;
2. series resistor marked `470-1W`;
3. single rectifier diode;
4. electrolytic filter marked `50` in the bias section;
5. 10 kΩ-L bias control;
6. 27 kΩ return leg;
7. negative bias output marked approximately `−52 V`;
8. two 220 kΩ output-grid return branches, one per push-pull phase pair.

The C-FD electrical schematic copy specifies **50 µF / 75 V**; the matching factory-layout reproduction labels the bias filter **50 µF / 50 V**. The capacitance value is therefore closed at 50 µF, while the printed voltage rating differs by drawing/revision. The earlier 25 µF / 50 V and 80 µF interpretations are withdrawn. R0.1 uses 50 µF nominal. For a modern replacement use at least 75 V (preferably 100 V) until the exact production revision is identified.

### Electrical node map

| Node / element | Connection |
|---|---|
| `BIAS_AC` | TR1 bias secondary/tap, one side referenced to the factory internal ground return |
| `R_BIAS_470` | 470 Ω / 1 W in series from the bias AC lead to the rectifier input |
| `D_BIAS` | single half-wave rectifier oriented to generate a negative DC rail |
| `BIAS_RAW` | diode/filter junction; negative reservoir node |
| `C_BIAS` | 50 µF nominal (50–80 µF layout/revision range) from BIAS_RAW to ground, **positive terminal to ground, negative terminal to BIAS_RAW** |
| `R_BIAS_TOP` | upper end of 10 kΩ-L bias pot connected to BIAS_RAW |
| `R_BIAS_WIPER` | 10 kΩ-L wiper; feeds both 220 kΩ phase grid-return branches |
| `R_27K` | 27 kΩ leg from the low end of the bias pot to ground |
| `R_GL_PHASE_1` | 220 kΩ from bias wiper to first phase grid bus |
| `R_GL_PHASE_2` | 220 kΩ from bias wiper to second phase grid bus |

The factory C-FD layout shows the 27 kΩ resistor associated with the 10 kΩ-L bias control, not as a third 220 kΩ grid-leak branch. The bias-pot wiper is the common adjustable negative-bias feed for both phase buses. The four 1.5 kΩ grid stoppers remain individual, one at each 6L6GC control grid.

The diode polarity is defined by the required negative output: the filter-capacitor negative terminal is the negative rail and its positive terminal is grounded. In a SPICE half-wave model with the transformer bias lead as the AC node, the diode anode is at BIAS_RAW and its cathode is toward the AC lead through the 470 Ω series resistor, so the negative half-cycle charges the capacitor negative. A generic silicon rectifier model is used unless a factory diode part number is found; C-FD does not specify a manufacturer/type.

The factory chart's approximately −52 V is the operating bias at the output-grid return system. It is not a substitute for the complete bias supply: simulate the TR1 bias tap, 470 Ω resistor, negative half-wave rectifier, 50 µF filter, 10 kΩ-L/27 kΩ divider and actual loaded grid branches. A 48 VAC tap is used as the initial engineering source candidate because it is consistent with the AB763 Twin cross-check and allows the divider to set the factory −52 V grid line; the C-FD layout does not print an unambiguous RMS value for this tap. The 2.2 MΩ tremolo jump-start path takes its reference from the raw negative-bias supply node shown in the factory tremolo circuit; do not connect it to an unrelated ground node.

## 3. NFB and phase-inverter return topology

The factory schematic and layout establish the following electrical nodes:

| Element | Endpoint 1 | Endpoint 2 |
|---|---|---|
| `R_NFB_820` | OT secondary hot / speaker output node | NFB summing node |
| `R_NFB_100` | NFB summing node | ground |
| `R_TAIL_22K` | NFB summing node | PI tail junction |
| `R_PI_CATH_470` | joined V6 cathodes, pins 3+8 | PI tail junction |
| `R_PI_GRID_1M_HOT` | V6 pin 7 grid | PI tail junction |
| `R_PI_GRID_1M_COLD` | V6 pin 2 grid | PI tail junction |
| `C_NFB_0.1U` | NFB summing node | V6 pin 2 grid |

The channel mixer is coupled through 0.001 µF to V6 pin 7. V6 pin 7 belongs to the triode whose plate is pin 6 with the 82 kΩ load. V6 pin 2 is the other PI grid; its plate is pin 1 with the 100 kΩ load. Each plate has its own 0.1 µF coupling capacitor to one of the two output-grid phase buses. The two PI cathodes (pins 3 and 8) are joined and connect through 470 Ω to the tail junction.

### Signed loop convention

Define the transformer dots so that a positive increase in the V9/V10-side primary current produces a positive voltage at the speaker-hot node. With the mixer signal positive at V6 pin 7:
1. V6 pin 7 positive increases its triode current and pulls pin 6 plate voltage down.
2. The other PI triode current decreases and pin 1 plate voltage rises.
3. The output stage and OT polarity are assigned consistently with the factory speaker-hot feedback connection; a positive speaker-hot change is returned through 820 Ω to the NFB node.
4. The 0.1 µF path drives V6 pin 2 positive. A positive change at pin 2 increases the pin-1 triode current and pulls its plate down, opposing the original pin-1 rise.

TR3's factory schematic symbol includes polarity dots: the speaker-hot secondary terminal is dotted with the corresponding outer primary end; the opposite half of the centre-tapped primary has the opposite effective polarity when referenced plate-to-centre-tap. The C-FD PI wiring and the pin-6/82 kΩ versus pin-1/100 kΩ phase assignment place the hot branch on the dotted half. The R0.1 ngspice polarity comparison has been run: this factory-dot convention produces lower closed-loop gain than the reversed-secondary case at the midband test point, confirming negative feedback. The series-injection return-ratio deck has now run from 1 Hz to 10 MHz. With the factory-dot convention, the minimum phase margin across the measured unity-gain crossings is approximately **46.9°** (first crossing near 28.0 Hz); the minimum gain margin is approximately **26.2 dB** (phase-180° crossing near 8.3 Hz). Additional unity crossings occur near 110 Hz, 98 kHz and 453 kHz, with larger calculated phase margins. The reversed-secondary injection deck changes the low-frequency return sign and raises midband gain, as expected for positive feedback. These are provisional model results because TR3 leakage/capacitance and the exact speaker impedance curve remain surrogates; this is not a hardware stability guarantee.

## 4. Corrected pinout naming convention

RCA manufacturer basing uses:
- pins 1/2/3 = triode unit 2 (plate/grid/cathode);
- pins 6/7/8 = triode unit 1 (plate/grid/cathode);
- pins 4/5/9 = heater electrodes.

This distinction is important: circuit-stage labels A/B in secondary drawings are not necessarily the manufacturer's Unit 1/Unit 2 names. The netlist uses socket pin numbers only.

## 5. Factory-source evidence and supplementary data

Primary drawings:
- Fender AB763 C-FD schematic: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763.pdf
- Matching Fender AB763 C-FD layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf

Manufacturer/device basing:
- RCA 12AT7 data sheet (1954): https://w140.com/tekwiki/images/2/24/RCA_12AT7_datasheet.pdf
- RCA 6L6GC data sheet: https://frank.pocnet.net/sheets/049/6/6L6GC.pdf
- 12AX7WA/7025 manufacturer pin diagram: https://shop.ehx.com/catalog/tubes-specs/12AX7WA.pdf

Secondary cross-checks, not authority over the factory drawing:
- Independent C-FD transcription and layout: https://circuitcodex.com/amps/ab763-twin/
- Independent Twin bias/heater explanation: https://bench.swellamps.com/preamp-reverb-twin-1963/

## 6. Closure state

- Heater electrical topology and per-socket electrode map: **CLOSED** (parallel 6.3 V bus; 6L6 pins 2/7; noval pins 4+5 / 9; pilot lamp parallel).
- Heater current arithmetic: **CLOSED** for the six tubes; pilot-lamp current remains dependent on the fitted lamp.
- Heater-transformer continuous-current rating: **NOT PRINTED** on C-FD; require transformer data or measurement.
- Bias topology: **CLOSED** at factory drawing level (470 Ω/1 W, rectifier, 10 kΩ-L, 27 kΩ, two 220 kΩ grid-return branches).
- Bias filter capacitance: **50 µF**; voltage marking discrepancy **50 V layout vs 75 V schematic**.
- Bias diode manufacturer/type and exact bias-tap RMS voltage: **NOT PRINTED** unambiguously on C-FD; use a generic silicon diode and 48 VAC as a provisional, cross-checked source value until the exact TR1 tap is confirmed.
- NFB topology and signed loop convention: **CLOSED** as negative feedback under the stated dot convention.
- TR3 factory polarity dots and pin-6/82 kΩ / pin-1/100 kΩ phase assignment: **TRACED**.
- NFB polarity comparison in ngspice: **RUN; factory-dot convention gives the negative-feedback return sign; reversed secondary gives the opposite sign**.
- Correct series-injection return ratio R0.3 (rough 90 Ω / 126 mH / 15.7 µF speaker motional branch): **RUN**, 1 Hz–10 MHz. It showed four unity crossings, including bass-region peaks; these results are retained only as a historical R0.3 baseline.
- R0.4 supersedes the rough load with two Jensen C12N 8 Ω datasheet-derived proxies in parallel and repeats the return-ratio test. The test uses `T = -V(OUT_HOT)/V_TEST`, with `V_TEST = V(OUT_HOT)-V(NFB_SRC)` measured across the injected series source.
- Factory-dot R0.4 unity-gain crossings: **98.322 kHz (PM −7.95°), 453.041 kHz (PM −90.78°)**.
- Factory-dot R0.4 −180° crossings: **129.57 Hz (GM 2.024 dB), 199.81 Hz (GM 5.190 dB), 26.397 kHz (GM 0.241 dB)**.
- The C12N candidate removes the R0.3 low-frequency unity crossings, but the minimum model margins are still **not a stability PASS**: two high-frequency unity crossings have negative phase margin and the minimum gain margin is only 0.24 dB. Factory polarity remains the correct sign; quantitative stability is **FAIL / OPEN FOR OT PARASITIC REFINEMENT**.
- R0.4 still uses an ideal-coupled-inductor TR3 surrogate (k=0.999), with no measured winding leakage/capacitance. These are model diagnostics, not a claim that the physical Fender chassis is unstable. Sweep OT coupling/leakage and parasitic capacitance before final judgement.
- Complete connected amplifier netlist: **NOT CLAIMED** by this document.
