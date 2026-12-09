# BAJA R0.4.3 — full Rev.1 source inventory reconciliation

Source: full-size Bajaman Rev.1 schematic (3934 × 1076 px) plus the separate B25k correction graphic.

## Reference numbering and fit status

### Resistors
- R01 1M — Q1 gate bias to VBIAS.
- R02 100k — Q1 source to GND.
- R03 1M — IC1a non-inverting input bias to VBIAS.
- R04 10k — IC1a feedback.
- R05 3k3 — IC1a feedback/reference branch.
- R06 3k3 — IC2a input branch.
- R07 1M — IC2a non-inverting input bias to VBIAS.
- R08 4k7 — tube attenuator shunt to VBIAS.
- R09 15k — FILTER_IN bias to VBIAS.
- R10 12k — first filter ladder.
- R11 12k — first filter ladder to IC3a.
- R12 12k — corrected mid-network series resistor (original schematic drawing shows 15k; B25k correction graphic shows 12k).
- R13 5k6 — mid network to VBIAS.
- R14 12k — second filter ladder.
- R15 12k — second filter ladder to IC4a.
- R16 15k — IC4a feedback resistor.
- R17 6k8 — IC4a lower feedback branch to VBIAS.
- R18 1k — IC4b RC/buffer network.
- R19 27k — IC4b input bias to VBIAS.
- R20 100k — IC3b input bias to VBIAS.
- R21 10k — IC3b output to IC2b inverting input.
- R22 10k — IC2b feedback.
- R23 1k — XLR pin 2 series resistor.
- R24 1k — XLR pin 3 series resistor.
- R25 1k — LEVEL wiper to S1b effect throw.
- R26 10k — +9V to VBIAS_RAW divider.
- R27 10k — VBIAS_RAW to GND divider.
- R28 1k5 — orange LED series resistor.
- R29 10k — IC2a feedback resistor.
- R30 4k7 — tube attenuator series resistor.
- R31 1M5 — original input shunt shown on Rev.1 drawing, **DNP / OMIT from final circuit** per the author-confirmed correction recorded in the project. It is assigned a traceability reference so the source component is not silently lost; do not fit or include it in the final electrical netlist.

### Capacitors
C01 1u; C02 1u; C03 330p; C04 27n; C05 270n; C06 2n2; C07 330p; C08 1u; C09 100n; C10 6n8; C11 820p; C12 33n; C13 33n; C14 6n8; C15 820p; C16 22n; C17 22n; C18 220n; C19 330n; C20 1u; C21 1u; C22 1u; C23 220u; C24 220u.

### Active, switching, controls and connectors
- Q1: 2SK117 JFET, single.
- IC1–IC4: four TL072 DIP8 packages; socket all four.
- S1: Taiway FS 3P-1 3PDT true-bypass footswitch.
- S2: SPDT ON-ON mini toggle, PRE/TUBE selection.
- P1: 100kB LEVEL pot.
- P2: 25kB mid-peaking rheostat; wiper strapped to MID_IN.
- LED1: orange status LED.
- J1 input jack, J2 output jack, J3 XLR-M3 balanced output.

## Counts after correction
- 31 resistor references, of which 30 fitted and R31 is DNP.
- 24 capacitor references.
- 4 TL072 packages.
- 1 JFET.
- 2 switches.
- 2 potentiometers.
- 1 LED.
- 3 connectors.

## Reconciliation notes
The current numbered list now accounts for the complete visible component set on the Rev.1 schematic while separately recording the intentionally omitted input 1M5 shunt. The later B25k correction supersedes the original mid-network 15k value with 12k and adds P2. This is the component-inventory closure against the two source graphics; electrical pin-to-node and Vero strip continuity checks are still separate release gates.
