# MAINBOARD 1 — DUAL INPUT FRONT-END ARCHITECTURE R0.3
Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Status: approved dual-input front-end architecture; selector/inter-board boundary subsequently corrected by architecture R0.5. Electrical implementation specification, not fabrication release.
Supersedes conflicting input-path portions of `MAINBOARD_SIGNAL_CHAIN_AND_CONNECTOR_DECISION_R0.2_2026-12-08.md`. R0.2 remains historical for CAB fanout, 1P8T selector, MIC interface and power distribution where not contradicted below.

## 1. User-confirmed system architecture

MAINBOARD 1 receives TWO independent signal classes simultaneously:
- INSTRUMENT input (high-impedance, unbalanced guitar/instrument signal).
- LINE input (balanced or unbalanced line-level signal; XLR/TRS source wiring supported).

Both front ends remain powered and process their respective signals at all times. A mechanical INSTRUMENT/LINE selector chooses between the already-conditioned outputs. Its common output is the single CAB_INPUT bus feeding all eight speaker-simulation inputs in parallel.

Front/rear input selection is external and mechanical, before the MAINBOARD input connectors. The MAINBOARD therefore receives one already-selected instrument signal and one already-selected line signal. Do not add front/rear electronic switching to MAINBOARD 1.

The INSTRUMENT/LINE selector is distinct from the existing 1P8T CAB selector:
- INSTRUMENT/LINE: one mechanical SPDT selector, after both input front ends and before CAB fanout.
- CAB selector: existing mechanical 1P8T selector, after the eight CAB outputs, before the MIC card.

Signal path:
1. Front/rear instrument jack selection (mechanical, external) -> J_INST_IN.
2. Front/rear line connector selection (mechanical, external; HOT and COLD switched together) -> J_LINE_IN.
3. Instrument path: high-Z bias/load -> TLE2071AIP unity buffer -> INST_OUT.
4. Line path: balanced/unbalanced input -> phantom/DC blocking -> balanced symmetrical pad -> INA2134PA channel A differential receiver/desymmetrizer -> LINE_OUT.
5. External mechanical SPDT INSTRUMENT/LINE selector chooses INST_OUT or LINE_OUT; common returns to J_MODE as MODE_SELECTED; INA2134 channel B buffers it to form CAB_INPUT.
6. CAB_INPUT fans out to all eight Twin/Bassman module inputs.
7. Eight CAB outputs -> 1P8T selector -> CAB_SELECTED -> J_MIC_IN -> separate MIC card.
8. MIC card output -> J_MIC_OUT -> same OUTPUT net -> J_OUTPUT panel output harness.

No MIC return is routed back into the CAB input or CAB selector.

## 2. Instrument input front end

- Connector J_INST_IN: 2-pin THT harness; pin 1 INST_IN, pin 2 AGND.
- The front/rear jack selector is upstream of J_INST_IN and is mechanical.
- U6 remains TLE2071AIP in DIP-8 socket, configured as a unity-gain voltage follower.
  - U6 pin 3 = INST_IN.
  - U6 pin 2 tied to U6 pin 6 (feedback).
  - U6 pin 6 = INST_OUT.
  - U6 pin 7 = +12V; pin 4 = -12V.
  - U6 pins 1, 5 and 8 NC per the current single-op-amp pinout.
- R1 remains 1.0 MOhm from INST_IN to AGND. This establishes the instrument input load/reference.
- Keep high-impedance input trace short and away from CAB_OUT, switch clocks and power distribution.
- U6 output goes to the INSTRUMENT throw of the external SPDT selector; it no longer directly drives all eight CAB inputs.

## 3. Line input front end — balanced and unbalanced

### 3.1 Connector and cable convention
J_LINE_IN is a 2-pin THT differential signal harness:
- pin 1 LINE_HOT
- pin 2 LINE_COLD

Cable shield/chassis is terminated directly to the metal chassis at the XLR/TRS connector, not carried as an AGND conductor through the PCB. The front/rear line input selector must switch HOT and COLD together (DPDT); do not switch only one balanced leg.

External connector wiring:
- XLR: pin 2 HOT, pin 3 COLD, pin 1 shield/chassis.
- Balanced TRS: tip HOT, ring COLD, sleeve shield/chassis.
- Unbalanced TS: tip HOT; TS jack mechanically connects the COLD/ring return to sleeve at the jack. Sleeve/shield bonds to chassis at the connector; signal reference reaches AGND through the designed input/bias network. Do not connect XLR pin 1 directly to INA2134 REF.

The board is intended for LINE-level signals, not microphone-level inputs. It does not provide microphone gain or phantom-power delivery.

### 3.2 Phantom/DC protection and bias
Because XLR can carry 48 V phantom from unsuitable upstream equipment, include one series AC-coupling capacitor in each line leg:
- C5, C6: SR PASSIVES MPEM-4U7R20/100, 4.7 uF, 100 VDC MKT film, THT, 20 mm lead pitch, one per leg. TME lists stock; select a pair with measured capacitance as close as practical.
- Place matched parts in symmetrical positions. These capacitors block DC/phantom voltage before the INA2134 input network.
- R2, R3: 1.0 MOhm, 1% minimum, preferably matched pair; from the post-capacitor HOT/COLD nodes to AGND to establish common-mode bias.
- Differential high-pass corner is approximately 0.8 Hz in +4 dBu mode and 3.3 Hz in -10 dBV mode, using the specified 4.7 uF capacitors and pad values. This is comfortably below the audio band; verify with selected capacitor tolerance/ESR during simulation.
- The input is not to be represented as phantom-power tolerant until the complete capacitor voltage rating, connector pin-1/chassis arrangement, surge protection and fault test are validated. Never apply phantom intentionally.

### 3.3 Balanced pad and nominal level calibration
Use an external matched, symmetrical resistor pad before the INA2134. The fixed 10 kOhm shunt is across the differential input after the two selected series resistors. INA2134 differential input impedance is approximately 50 kOhm; therefore the effective shunt load is:
`RLOAD = 10k || 50k = 8.333kOhm`.

Provide one internal THT 2x3 pin header (JP_PAD) with two removable shunts. Each row selects one matched series-resistor pair, one row per balanced leg:
- +4 dBu professional line mode: 37.4 kOhm per leg, 0.1% metal-film; select/match the pair to <=10 Ohm difference where practical.
- -10 dBV consumer line mode: 6.19 kOhm per leg, 0.1% metal-film; select/match the pair to <=10 Ohm difference where practical.
- R_SHUNT: 10.0 kOhm, 0.1% metal-film, across LINE_HOT_PAD and LINE_COLD_PAD.
- JP_PAD pin map: 1=HOT_PRO, 3=HOT_PAD, 5=HOT_CONS on one row; 2=COLD_PRO, 4=COLD_PAD, 6=COLD_CONS on the other row. Fit both shunts in the same position: pins 1-3 and 2-4 for +4 dBu, or pins 3-5 and 4-6 for -10 dBV. It is an internal calibration/configuration jumper, not the front/rear source selector and not the INSTRUMENT/LINE operating selector. A mixed setting is invalid because it unbalances the pad.
- Label positions clearly: +4 dBu and -10 dBV. Both positions are line-level modes; they do not change balanced/unbalanced wiring.

Calculated using the INA2134's nominal 50 kOhm differential input:
- +4 dBu mode: attenuation 0.10024 = -19.98 dB; source differential input impedance approx. 83.13 kOhm; +4 dBu (1.228 Vrms) becomes -15.98 dBu (0.123 Vrms).
- -10 dBV mode: attenuation 0.40232 = -7.91 dB; source differential input impedance approx. 20.71 kOhm; -10 dBV (0.316 Vrms) becomes -15.69 dBu (0.127 Vrms).
Thus both standard nominal line levels are brought to approximately -16 dBu, a useful nominal match to the instrument path reference. Actual guitar pickup output varies substantially; this is nominal standard matching, not a promise that every pickup and every line source has identical peak level.
- At +24 dBu balanced input in +4 mode, predicted INA2134 output is approximately +4 dBu, well below its output clipping limit on ±12 V rails. Check common-mode and transient conditions with the complete coupling/pad circuit before release.
- The 10 kOhm differential shunt ensures line input loading remains practical. The pad is symmetrical; use matched series pairs. The INA2134's internal laser-trimmed resistor ratios provide the active difference stage's CMRR.

The exact resistor pair values and attenuation must be confirmed by SPICE/hand calculation with actual resistor tolerances, INA2134 input impedance range and source impedance. The figures above are nominal calculations, not production tolerance guarantees.

### 3.4 Differential receiver
Use INA2134PA, THT DIP-14 in a socket. TI lists the PDIP-14 version as active; Mouser Poland listed 177 pcs at the time of research. The single-channel INA134PA PDIP-8 is obsolete and TME lists it as discontinued, so do not specify INA134PA for purchasing:
- Channel A: pin 14 REF A -> AGND.
- Channel A: pin 2 -IN A -> LINE_COLD_PAD.
- Channel A: pin 3 +IN A -> LINE_HOT_PAD.
- Shared supply: pin 4 V- -> -12V.
- Channel B is reused as the post-selector CAB distribution buffer: pin 5 +IN B <- MODE_SELECTED; pin 6 -IN B -> AGND; pin 8 REF B -> AGND; pin 10 SENSE B tied to pin 9 OUT B.
- Channel A: pin 12 SENSE A tied to pin 13 OUT A; pin 13 OUT A -> LINE_OUT.
- Shared supply: pin 11 V+ -> +12V.
- Pins 1 and 7 NC.
- Local 100 nF THT bypass from +12V to PWR_0V and -12V to PWR_0V close to U7. Keep analog reference AGND distinct from PWR_0V except at the established single star-link arrangement.
- INA2134 channel A is a unity-gain differential line receiver/desymmetrizer. Its output is single-ended relative to AGND and feeds the INSTRUMENT/LINE selector. Channel B is configured as a unity-gain buffer after that selector and drives the eight CAB inputs. This uses both channels of the DIP-14 device and isolates the mechanical selector from the parallel CAB load.
- Keep both input legs symmetric in copper geometry and component placement. Do not route one input near a power rail while the other takes a long detour.
- Datasheet: INA134/INA2134, TI/Burr-Brown, 14-pin DIP INA2134PA; ±4 V to ±18 V supply, fixed gain 1, typical CMRR 90 dB, nominal differential input impedance 50 kOhm, 7 uVrms output noise over 20 Hz–20 kHz. TME's local catalogue currently shows only the SO14 INA2134UA; the PDIP INA2134PA was found at Mouser Poland, so the exact sourcing route is Mouser unless a lower-cost authorized THT source is confirmed. Actual system CMRR is limited by external source/pad impedance mismatch; do not claim 90 dB for the complete board.

## 4. INSTRUMENT/LINE selector and CAB fanout

J_MODE: 3-pin harness for external mechanical SPDT ON-ON switch:
- pin 1 INST_OUT (instrument throw)
- pin 2 MODE_SELECTED (switch common, return from panel switch)
- pin 3 LINE_OUT (line throw)

The mechanical switch selects already-conditioned outputs. Both front ends remain powered and active. Switch must be break-before-make if available; avoid shorting the two active outputs together. Use a 1P2T switch rated for low-level audio; signal wiring is shielded/twisted as appropriate.

MODE_SELECTED feeds INA2134 channel B as a unity buffer: pin 5 +IN B = MODE_SELECTED; pin 6 -IN B = AGND; pin 8 REF B = AGND; pin 10 SENSE B tied to pin 9 OUT B. Channel B output pin 9 is CAB_INPUT. CAB_INPUT then fans out to both module input pads on each of four 805 slots (eight total). Rename former BUFFER_OUT net to CAB_INPUT. The 1P8T output selector and all eight distinct output nets remain unchanged.

## 5. Selector, inter-board power and MAINBOARD 2 boundary — corrected by R0.5

This section supersedes the older R0.3 selector/MIC connector wording. The current binding architecture is documented in `MAINBOARD_SELECTOR_AND_INTERBOARD_ARCHITECTURE_R0.4_2026-12-08.md` (current contents: R0.5) and `MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md`.

- J_SEL is one 8-contact 2×4 IDC connector. Pins 1,3,5,7 (physical row A) carry SIM_A outputs from Slots 1,2,3,4. Pins 2,4,6,8 (physical row B) carry SIM_B outputs from Slots 1,2,3,4.
- The eight J_SEL contacts are eight independent outputs to the external mechanical 1P8T selector. There is no ninth contact.
- The external selector common CAB_SELECTED goes directly to MAINBOARD 2; it does not enter MAINBOARD 1.
- MAINBOARD 1 does not contain J_MIC_IN, J_MIC_OUT or J_OUTPUT. Microphone selection/position/axis processing and the final system output belong to MAINBOARD 2.
- MAINBOARD 1 → MAINBOARD 2 carries exactly four conductors on J_PWR_OUT: pin 1 +12V, pin 2 PWR_0V, pin 3 -12V, pin 4 AGND. AGND is a separate audio reference conductor and must not be joined to PWR_0V on this harness.
- J_PWR remains the local three-contact power input: +12V, PWR_0V, -12V.
- No audio return, MIC_OUT or system OUTPUT is routed from MAINBOARD 2 back to MAINBOARD 1.

## 6. PCB area assessment

Current MAINBOARD candidate remains 140 x 170 mm with four 805 sockets on a common line at y=137 mm. Current placement has only 21 component references; the existing input/buffer components occupy a small area around x=12–27 mm, y=32–91 mm, and the 1P8T selector is around x=88 mm, y=70 mm. The board therefore has a plausible open region for a dedicated line receiver and post-selector buffer block. The two 4.7 uF film capacitors are the largest added parts, but their 20 mm pitch and approximately 22 mm body length can be accommodated in the reserved strip; this is a geometric estimate pending placement.

Preliminary space reservation (not yet a verified KiCad placement):
- Reserve approximately 55 x 40 mm for U7 INA2134PA DIP-14, two MPEM-4U7R20/100 film coupling capacitors (22 x 11.5 x 19.6 mm bodies), symmetrical pad resistors, JP_PAD, bias resistors and local bypass capacitors.
- Place the line connector and input filter near one board edge; keep the two line legs side-by-side and symmetric.
- Keep U6 instrument buffer close to J_INST_IN and R1.
- Place J_MODE near the existing selector/panel harness area; route only the selected CAB_INPUT onward to the eight slots.
- The board outline need not grow on present evidence. However, the available copper-routing corridors and clearances are not yet proven. The next KiCad placement/DRC/routing pass must demonstrate fit; if routing is congested, move components and re-route before considering a larger board.
- Do not claim the additional input block fits fabrication-ready until all THT bodies, lead spacing, keepouts, board-edge/chassis clearance and single-sided copper routing are checked.

## 7. Implementation work still required

1. Create a new complete MAINBOARD pad-level manifest; preserve the old R0.1 netlist as historical.
2. Update the KiCad generator for J_INST_IN, J_LINE_IN, J_MODE, U7 INA2134PA, pad network, JP_PAD, J_MIC_IN, J_MIC_OUT and J_PWR_OUT.
3. Rename U6 input/output nets to INST_IN/INST_OUT and BUFFER_OUT to CAB_INPUT. Keep U6 TLE2071AIP for instrument input.
4. Add phantom-blocking capacitors and symmetrical line pad. Confirm exact THT footprints for 4.7 uF/100 V film capacitors and DPDT pad switch before placement freeze.
5. Update independent manifest validator to check both front ends, symmetrical resistor values, INA2134 pin mapping, mode-switch pin mapping, INA2134 channel-B CAB_INPUT buffer and all eight CAB_INPUT fanouts, 1P8T mapping, MIC connectors and power pass-through.
6. Run KiCad ERC/DRC and route all copper F.Cu only, no vias, no B.Cu tracks/zones. Generate same-run jumper schedule for any unavoidable insulated THT wire links.
7. Simulate both line-standard modes and instrument buffer with actual downstream CAB input loads; verify clipping, noise, CMRR, low-frequency response, source impedance and power-off behavior.
8. Verify mechanical front/rear selectors and all harness pinouts; verify XLR pin-1/chassis handling.
9. Only then approve the MAINBOARD fabrication package.

## 8. Non-claims
- This is an architectural/electrical design specification, not a routed PCB revision.
- Existing MAINBOARD R0.1 manifest and run #325 board still implement the old single INPUT -> U6 buffer -> BUFFER_OUT architecture. They are not updated by this document alone.
- No final resistor BOM, connector order code, mechanical fit, DRC pass or fabrication release is claimed.
- The separate CAB-FENDER completion work remains active and must continue independently.
