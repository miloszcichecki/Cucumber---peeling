# MAINBOARD signal-chain and connector decision R0.2

Date: 2026-12-08
Branch: `cab-fender-twin-bassman`
Status: architecture decision for the next MAINBOARD revision; not a fabrication release.

## 1. Signal-chain decision

The system is a serial signal chain:

1. One panel input jack accepts either guitar/instrument or line-level audio.
2. A front-panel GUITAR/LINE switch selects the input path before the shared input buffer.
3. The MAINBOARD input buffer distributes the same buffered signal in parallel to all eight cabinet simulations (four physical slots, two independent simulations per card).
4. The 1P8T break-before-make selector selects exactly one cabinet-simulation output.
5. The selected CAB output leaves MAINBOARD through a dedicated MIC-card input connector.
6. The MIC card performs microphone selection/position/axis processing.
7. MIC-card output returns to MAINBOARD through a separate connector and is routed to the system OUTPUT jack.

The selected CAB signal does not return to a speaker-simulation module. CAB processing is complete before the MIC stage. The MIC card is independent of which cabinet card produced the selected CAB output.

## 2. Input connector and GUITAR/LINE selection

Keep one shared panel input jack, wired to a two-contact MAINBOARD harness connector:
- pin 1: INPUT_JACK
- pin 2: AGND

Add a separate three-contact harness connector for a front-panel SPDT ON-ON GUITAR/LINE switch:
- common: BUFFER_IN
- GUITAR throw: direct jack signal path
- LINE throw: attenuated jack signal path

The jack signal feeds both paths. GUITAR mode routes the signal directly to the high-impedance buffer input. LINE mode routes it through a passive resistive pad before the same buffer input. Preserve the existing 1 MOhm input bias/reference resistor at the buffer input.

The attenuator value must be selected for the intended nominal line standard before the final resistor values and copper routing are frozen. The layout must reserve THT resistor footprints and must not hard-code an unapproved pad value. Initial engineering target for calculation: professional +4 dBu line level; verify headroom and noise against the actual downstream chain before release.

## 3. CAB-to-MIC and MIC-return interfaces

Add two separate 2-contact THT harness connectors:
- J_MIC_IN: pin 1 CAB_SELECTED, pin 2 AGND. This is the 1P8T selector common output.
- J_MIC_OUT: pin 1 MIC_OUT, pin 2 AGND. This is the processed microphone-simulation return.

Route J_MIC_OUT signal directly to the system OUTPUT jack connector. Do not feed MIC_OUT back into the CAB selector or any CAB input. Do not add a redundant MAINBOARD output buffer by default: the MIC card must provide a low-impedance output driver. Revisit only if measured cable/load requirements justify an additional buffer.

The current MAINBOARD J_SEL common net named OUTPUT must be renamed CAB_SELECTED. The system OUTPUT net begins at J_MIC_OUT and ends at the panel OUTPUT jack.

## 4. Power entry and onward distribution

Retain the existing 3-position THT screw-terminal power input:
1. +12V
2. PWR_0V
3. -12V

Add a second, mechanically equivalent 3-position THT screw-terminal power output for the next module/card bank:
1. +12V
2. PWR_0V
3. -12V

The output connector is a parallel distribution point, not a switched or regulated output. Keep local bypassing at the MAINBOARD and ensure the connector's current rating and wire gauge are checked against the combined maximum load of the MIC card and downstream modules. AGND remains a separate audio-reference conductor and is not substituted for PWR_0V.

## 5. Existing cabinet-card backplane and selector decisions retained

- Four HONGQIWEI 805 16P socket positions, one per dual-simulation card.
- Active contact row carries +12V, -12V, PWR_0V, TWIN_IN, TWIN_OUT, BASSMAN_IN, BASSMAN_OUT, AGND.
- Opposing spring row remains NC.
- All eight cabinet module inputs receive BUFFER_OUT in parallel.
- Eight distinct CAB outputs go to throws 1–8 of the 1P8T selector.
- Selector common is CAB_SELECTED and is routed to J_MIC_IN.
- AGND is common and unswitched.
- Preserve single-sided F.Cu routing, no vias, no B.Cu tracks/zones.

## 6. Fabrication gate

Do not label MAINBOARD fabrication-ready merely because the current KiCad DRC is clean. The latest run 324 artifact reports 0 DRC violations and 0 unconnected pads on the *old* MAINBOARD topology, but its source still has generic J_INPUT/J_OUTPUT/J_SEL harness placeholders, no GUITAR/LINE selector or line pad, no CAB-to-MIC/MIC-return connectors, and no onward power-output connector. The four 805 footprints also retain provisional connector-body/contact geometry and require final mechanical confirmation against the purchased parts.

Next implementation sequence:
1. Update MAINBOARD pad netlist and generator for the connectors and signal path above.
2. Add THT footprints for the switch harness, MIC I/O harnesses and power-out terminal; retain the established connector coordinates where they do not conflict.
3. Calculate and select the +4 dBu line pad values; validate input headroom/noise.
4. Regenerate and fully route the board, then run KiCad DRC and independent netlist checks.
5. Confirm the 805 mating footprint/contact numbering and chassis mounting geometry.
6. Only then create fabrication plots/drills and the thermotransfer package.

No CAB filter topology, Twin/Bassman isolation, 805 pin function order, or selector throw order is changed by this decision.
