# MAINBOARD input signal-chain decision R0.2 — historical reference, selector boundary superseded by R0.5

Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Status: dual-input front-end reference only. The selector connector, MAINBOARD 1/2 boundary, power harness and single-sided manufacturing rules are superseded by the binding R0.5 architecture. Not a fabrication release.

> Correction: the earlier text in this file describing one shared input jack and a passive GUITAR/LINE switch before a common input buffer was stale and did not describe the implemented R0.2 netlist. The dual-input front-end concept remains: two separate physical input connectors and two independently conditioned signal paths. For current selector and inter-board wiring, use MAINBOARD_SELECTOR_AND_INTERBOARD_ARCHITECTURE_R0.4_2026-12-08.md (current contents R0.5), MAINBOARD_1_TO_MAINBOARD_2_INTERFACE_R0.2.md and MAINBOARD_SELECTOR_CONNECTOR_2X4_R0.5.md.

## 1. Signal-chain decision

The system is a serial signal chain:

1. Separate GUITAR/INSTRUMENT and LINE input connectors enter independent conditioning paths.
2. The instrument path is high-impedance buffered; the line path is differentially received/desymmetrized and attenuated to the intended instrument-level operating range.
3. A mechanical SPDT GUITAR/LINE selector chooses between the two already-conditioned outputs.
4. The selected signal is buffered by channel B of U7 and distributed in parallel to all eight cabinet-simulation inputs (four physical slots, two independent simulations per card).
5. The 1P8T break-before-make selector selects exactly one of the eight independent simulation outputs.
6. The selected CAB output leaves MAINBOARD 1 through J_MIC_IN and goes directly to MAINBOARD 2, which contains the microphone modules, microphone selection/manipulation and final output driver.
7. The microphone/output signal remains on MAINBOARD 2 and goes to the system OUTPUT jack there. It does not return to MAINBOARD 1.

The selected CAB signal does not return to a speaker-simulation module. CAB processing is complete before the MIC stage. The MIC card is independent of which cabinet card produced the selected CAB output.

## 2. Separate input connectors and conditioning paths

### 2.1 GUITAR / INSTRUMENT input

Dedicated THT harness connector J_INST_IN:
- pin 1: INST_IN
- pin 2: AGND

Signal path:
- R1 = 1 MOhm input bias/reference from INST_IN to AGND.
- U6 = TLE2071AIP, DIP-8 socket, configured as a unity-gain high-impedance buffer.
- U6 output net: INST_OUT.

This is an independent instrument path. It does not share its input jack or input conditioning components with the line input.

### 2.2 LINE input — balanced or unbalanced

Dedicated THT harness connector J_LINE_IN:
- pin 1: LINE_HOT
- pin 2: LINE_COLD

Signal path:
- C5 and C6: separate 4.7 uF / 100 V film DC-blocking capacitors on HOT and COLD.
- R2 and R3: matched 1 MOhm common-mode bias resistors to AGND.
- Matched HOT/COLD resistor branches select the required line standard:
  - +4 dBu branch: R4/R6, nominal 37.4 kOhm, 0.1%.
  - -10 dBV branch: R5/R7, nominal 6.19 kOhm, 0.1%.
- JP_PAD is a 2x3 THT selection header. Both HOT and COLD rows must select the same line standard; mixed settings are prohibited.
- R8 is the 10 kOhm differential shunt.
- U7 = INA2134PA, DIP-14 socket. Channel A receives the differential line signal, performs balanced reception/desymmetrization and provides the single-ended LINE_OUT signal.

Balanced connection: source HOT to J_LINE_IN.1 and source COLD to J_LINE_IN.2.
Unbalanced connection: source signal to J_LINE_IN.1 and source ground/shield to J_LINE_IN.2. The source-side wiring must not connect PWR_0V in place of AGND.

The two line-level pad settings are intended to bring nominal +4 dBu and -10 dBV sources to a similar downstream operating level. Their final headroom, noise, common-mode rejection and real-world level matching must still be verified before fabrication release. Do not change the stated component values or footprints silently.

### 2.3 Source selection and common CAB input

Dedicated THT harness connector J_MODE:
- pin 1: INST_OUT (instrument selector throw)
- pin 2: MODE_SELECTED (selector common)
- pin 3: LINE_OUT (line selector throw)

Use an external mechanical SPDT ON-ON selector. It selects one of the two conditioned outputs; it does not switch raw input signals and does not sum them.

U7 channel B receives MODE_SELECTED, with its negative input and reference tied to AGND, and buffers the selected source to CAB_INPUT. CAB_INPUT fans out in parallel to both inputs of each of the four physical 805 slots (eight CAB inputs total).

## 3. CAB output selection and MAINBOARD 2 interface — corrected by R0.5

- Four physical CAB cards each provide two independent simulations, SIM_A and SIM_B: eight distinct outputs total.
- MAINBOARD 1 has one 2×4 IDC connector J_SEL. Pins 1,3,5,7 carry SIM_A from Slots 1,2,3,4; pins 2,4,6,8 carry SIM_B from Slots 1,2,3,4.
- Those eight lines go to throws 1–8 of the external mechanical 1P8T break-before-make selector.
- The selector common CAB_SELECTED runs directly from the external selector to MAINBOARD 2. It does not enter MAINBOARD 1 and there is no ninth selector contact.
- MAINBOARD 1 does not contain J_MIC_IN, J_MIC_OUT or J_OUTPUT. MAINBOARD 2 owns the microphone modules, microphone selection/manipulation, final output driver and system OUTPUT.
- No audio signal returns from MAINBOARD 2 to MAINBOARD 1. Do not feed any microphone/output signal back into CAB selection or any CAB input.

## 4. Power entry and onward distribution — corrected by R0.5

Retain the 3-position THT power input J_PWR:
1. +12V
2. PWR_0V
3. -12V

J_PWR_OUT is a 4-position THT connector carrying the MAINBOARD 1 → MAINBOARD 2 harness:
1. +12V
2. PWR_0V
3. -12V
4. AGND

This is a parallel distribution point, not a switched or regulated output. AGND is a separate audio-reference conductor and must not be joined to PWR_0V in the harness.

## 5. Backplane and manufacturing constraints

- Four HONGQIWEI 805 16P socket positions, one per dual-simulation card; each card carries two independent simulations, for eight total.
- Active contact row carries +12V, -12V, PWR_0V, CAB_INPUT for TWIN, TWIN_OUT, CAB_INPUT for BASSMAN, BASSMAN_OUT, AGND.
- Opposing spring row remains NC.
- Eight independent simulation outputs remain separate through the 1P8T selector.
- THT parts and socketed DIP ICs only; no bare SMD.
- Copper routing must remain single-sided F.Cu, with no vias and no B.Cu tracks/zones. No loose-wire jumper is accepted as a substitute for complete PCB routing.
- F.SilkS is deliberately blank; assembly identifiers are on F.Fab.

## 6. Current implementation and release gate

The dual-input front-end concept is retained in the current R0.3 source files. The R0.2 netlist/generator and R0.2 generated report are historical artifacts only; they must not be used as current selector or inter-board pinout authority.

The generator places J_INST_IN, J_LINE_IN and J_MODE separately, U6 TLE2071AIP and U7 INA2134PA. The earlier R0.2 pad-netlist validator was intended to check:
- independent high-impedance instrument input and buffer;
- separate HOT/COLD line input, paired DC blocks, bias and symmetrical pad;
- INA2134 channel A line reception and channel B selected-path buffer;
- two conditioned selector throws and eight parallel CAB inputs;
- output-only 1P8T selection, one-way MAINBOARD 2 input and parallel power distribution.

The first MAINBOARD R0.2 routing run (#13) failed KiCad DRC and is retained only as historical diagnostic evidence. The current R0.3 workflow is a separate source generation/routing pass; use its own DRC report and artifacts for any current validation claim.

Remaining release gates:
1. Obtain a clean KiCad DRC or an explicitly reviewed, electrically valid wire-link schedule with no copper shorts/crossings.
2. Verify line-input headroom/noise and level matching for both +4 dBu and -10 dBV settings.
3. Verify physical front/rear panel jack and selector wiring, including balanced/unbalanced line wiring.
4. Confirm 805 mating footprint/contact numbering, board thickness, insertion depth, retainer clearance and chassis mounting geometry against the actual purchased parts.
5. Confirm all connector ratings, wire gauges, THT footprints and assembly clearances.
6. Only then create fabrication plots/drills and the thermotransfer package.

No CAB filter topology, Twin/Bassman isolation or 805 pin function order is changed by the R0.5 selector correction.
