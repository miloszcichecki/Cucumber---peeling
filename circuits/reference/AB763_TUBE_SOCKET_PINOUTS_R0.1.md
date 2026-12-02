# AB763 tube socket pinout and stage assignment R0.2

**Purpose:** distinguish generic device basing from the physical socket/stage assignment in the Twin Reverb AB763 C-FD drawing. The pin numbers below are viewed from the wiring side / underside of the chassis.

## 1. Generic basing — 7025 / 12AX7 and 12AT7

Both types use the same B9A/9A pin arrangement.

| Pin | Electrode |
|---:|---|
| 1 | Plate, triode section A |
| 2 | Grid, triode section A |
| 3 | Cathode, triode section A |
| 4 | Heater |
| 5 | Heater |
| 6 | Plate, triode section B |
| 7 | Grid, triode section B |
| 8 | Cathode, triode section B |
| 9 | Heater centre tap |

For 6.3 V operation, pins 4 and 5 are tied together and the supply is applied between that pair and pin 9. For 12.6 V operation, supply is applied between pins 4 and 5, with pin 9 unused. The factory Twin uses the 6.3 V heater winding.

**Naming rule:** this document defines section A as pins 1–2–3 and section B as pins 6–7–8. Some tube symbols or source drawings may use A/B labels differently; the netlist must use physical pin numbers and must not infer pin numbers from a section letter alone.

## 2. Generic basing — 6L6GC

| Pin | Electrode / function |
|---:|---|
| 1 | No connection on many 6L6GC versions; metal-shell connection on some earlier metal 6L6 types |
| 2 | Heater |
| 3 | Plate / anode |
| 4 | Screen grid G2 |
| 5 | Control grid G1 |
| 6 | No connection |
| 7 | Heater |
| 8 | Cathode and beam-forming / suppressor structure |

The 6L6GC heater is 6.3 V between pins 2 and 7.

## 3. Twin socket/stage cross-reference — provisional transcription

The factory C-FD layout identifies the physical tube complement and shows four 6L6GC sockets, a 12AT7 phase-inverter position, a 12AX7 tremolo position, a 7025 reverb-recovery/mix position, a 12AT7 reverb-driver position, and two 7025 channel positions. Independent AB763 Twin transcriptions identify the corresponding conventional stage labels as follows:

| Conventional stage | Tube / section | Physical pins | Project treatment | Confidence |
|---|---|---|---|---|
| V1 Normal preamp | 7025, section A/B | 1–2–3 / 6–7–8 | Excluded audio path; V1B cathode remains relevant to shared node [A] | Cross-checked |
| V2 Vibrato preamp | 7025, section A | 1 plate, 2 grid, 3 cathode | Retained first gain stage | Cross-checked |
| V2 Vibrato preamp | 7025, section B | 6 plate, 7 grid, 8 cathode | Retained second gain stage; shares cathode node [A] with V1B | Cross-checked |
| V3 Reverb driver | 12AT7 | 1–2–3 / 6–7–8 | Excluded reverb module | Cross-checked |
| V4 Reverb recovery | 7025, section A | 1–2–3 | Excluded signal stage; its cathode shares node [E] | Cross-checked |
| V4 Dry mix driver | 7025, section B | 6–7–8 | Retained dry-signal gain stage; cathode shares node [E] with V4A | Cross-checked |
| V5 Optical tremolo | 12AX7 | 1–2–3 / 6–7–8 | Excluded modulation system | Cross-checked |
| V6 Phase inverter | 12AT7 | 1–2–3 / 6–7–8 | Retained LTP; exact grid/plate side-to-net assignment remains OPEN | Cross-checked |
| V7–V10 output stage | 4 × 6L6GC | 3 plate, 4 screen, 5 control grid, 8 cathode | Retained; exact socket-to-primary-side pairing remains OPEN | Cross-checked |

**Important limitation:** the tube complement and stage labels are cross-checked against the matching C-FD layout and an independent AB763 Twin transcription. The per-electrode electrical net endpoints still require direct tracing of the factory schematic. In particular, this table does not assign the 82 kΩ versus 100 kΩ PI plate load, transformer primary polarity, or which pair of 6L6GC sockets belongs to each OT-primary end.

## 4. What remains open

- Trace V2A/V2B plate, grid and cathode nets directly from the factory schematic.
- Trace the complete V2B → V4B dry route, including the 500 pF reverb-send branch and the 3.3 MΩ / 10 pF feed.
- Establish the actual [A] shared cathode network and quantify the omitted V1B triode's DC and AC contribution.
- Establish the actual [E] shared cathode network and quantify the omitted V4A triode's DC and AC contribution.
- Trace V6 PI grid/plate side assignments and both coupling capacitors to the four 6L6GC control-grid buses. A new worksheet records the cross-checked functional topology while keeping physical V6 pin assignment OPEN.
- Trace V7–V10 socket identity, screen/plate connections and output-transformer primary pairing. Keep two phase buses distinct; each has one 220 kΩ grid return, with four individual 1.5 kΩ grid stoppers and four individual 470 Ω screen resistors.
- Trace heater winding routing, centre reference and polarity/phase convention.

## 5. Sources

- Fender factory Twin Reverb AB763 C-FD schematic and matching layout: https://img1.wsimg.com/blobby/go/1ea1afec-65fc-4884-8a57-feba2037cbeb/downloads/Fender-Twin-Reverb-AB763-Schematic.pdf
- Matching layout copy: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
- Independent AB763 Twin transcription used only as a cross-check: https://circuitcodex.com/amps/ab763-twin/
- RCA 12AT7 data sheet (1954): https://www.drtube.com/datasheets/12at7-rca1954.pdf
- RCA 12AX7/7025 basing cross-check: https://www.r-type.org/exhib/aaq0672.htm
- RCA 6L6-GC data sheet (1960): https://www.robkalmeijer.nl/techniek/electronica/datasheets/6/6l6gc.pdf

**Authority rule:** factory C-FD schematic governs electrical connections; matching layout governs physical socket/control context; independent transcriptions are error-detection aids only. Do not freeze any circuit endpoint based solely on a secondary source.
