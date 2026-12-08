# MAINBOARD signal-chain and connector decision R0.2 — corrected implementation record

Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Status: implemented dual-input architecture; PCB routing/DRC and mechanical verification remain open. Not a fabrication release.

> Correction: the earlier text in this file describing one shared input jack and a passive GUITAR/LINE switch before a common input buffer was stale and did not describe the implemented R0.2 netlist. The actual R0.2 implementation has two separate physical input connectors and two independently conditioned signal paths. The netlist and generated placement report are the implementation reference.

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

## 3. CAB output selection and MAINBOARD 2 interface

- Four physical cards each provide two independent simulations, SIM_A and SIM_B: eight distinct outputs total.
- The eight outputs go separately to throws 1–8 of the external 1P8T break-before-make selector.
- Selector common is CAB_SELECTED; it routes directly to J_MIC_IN, the one-way audio input harness to MAINBOARD 2.
- J_MIC_IN: pin 1 CAB_SELECTED, pin 2 AGND.
- MAINBOARD 2 owns all microphone modules, microphone selection/manipulation, final low-impedance output driver and system OUTPUT jack.
- MAINBOARD 1 has no MIC_OUT return connector and no system OUTPUT jack connector. No audio signal returns from MAINBOARD 2 to MAINBOARD 1.
- Do not feed any microphone/output signal back into CAB selection or any CAB input.

## 4. Power entry and onward distribution

Retain the 3-position THT screw-terminal power input J_PWR:
1. +12V
2. PWR_0V
3. -12V

J_PWR_OUT is a second, mechanically equivalent 3-position THT screw-terminal power output with the same pin order. It is a parallel distribution point, not a switched or regulated output. Keep local bypassing at the MAINBOARD and check connector current rating and wire gauge against the combined maximum load. AGND remains a separate audio-reference conductor and is not substituted for PWR_0V.

## 5. Backplane and manufacturing constraints

- Four HONGQIWEI 805 16P socket positions, one per dual-simulation card; each card carries two independent simulations, for eight total.
- Active contact row carries +12V, -12V, PWR_0V, CAB_INPUT for TWIN, TWIN_OUT, CAB_INPUT for BASSMAN, BASSMAN_OUT, AGND.
- Opposing spring row remains NC.
- Eight independent simulation outputs remain separate through the 1P8T selector.
- THT parts and socketed DIP ICs only; no bare SMD.
- Copper routing must remain single-sided F.Cu, with no vias and no B.Cu tracks/zones. Insulated THT wire links may be proposed only where unavoidable and must be documented and continuity-tested.
- F.SilkS is deliberately blank; assembly identifiers are on F.Fab.

## 6. Current implementation and release gate

The actual dual-input implementation is present in:
- `MAINBOARD_PAD_NETLIST_R0.2.csv`
- `generate_mainboard_placement_r02.py`
- `MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.2.txt` (generated during Actions)

The generator places J_INST_IN, J_LINE_IN and J_MODE separately, U6 TLE2071AIP and U7 INA2134PA. The pad-netlist validator has explicitly passed checks for:
- independent high-impedance instrument input and buffer;
- separate HOT/COLD line input, paired DC blocks, bias and symmetrical pad;
- INA2134 channel A line reception and channel B selected-path buffer;
- two conditioned selector throws and eight parallel CAB inputs;
- output-only 1P8T selection, one-way MAINBOARD 2 input and parallel power distribution.

The first MAINBOARD R0.2 routing run (#13, source commit `d07f1c6070263d683ca3ce1dc435b73b31065b61`) failed KiCad DRC: 20 violations and 16 unconnected items. Its artifact is diagnostic only and is not fabrication-ready. Several hand-drawn long routes crossed unrelated nets. The follow-up routing script has therefore been changed to retain only short local feedback/bypass links and leave long input, selector, AGND and power paths to the F.Cu autorouter. New run #14 is validating that correction.

Remaining release gates:
1. Obtain a clean KiCad DRC or an explicitly reviewed, electrically valid wire-link schedule with no copper shorts/crossings.
2. Verify line-input headroom/noise and level matching for both +4 dBu and -10 dBV settings.
3. Verify physical front/rear panel jack and selector wiring, including balanced/unbalanced line wiring.
4. Confirm 805 mating footprint/contact numbering, board thickness, insertion depth, retainer clearance and chassis mounting geometry against the actual purchased parts.
5. Confirm all connector ratings, wire gauges, THT footprints and assembly clearances.
6. Only then create fabrication plots/drills and the thermotransfer package.

No CAB filter topology, Twin/Bassman isolation, 805 pin function order, or selector throw order is changed by this correction.
