# BAJA R0.4.3 — electrical pin audit, stage 1: schematic topology and active endpoint register

Checkpoint branch: `restore/baja-master-20261209-1830`

## Scope

Compared the normalized terminal table with the full Rev.1 schematic trace notes and the B25k correction note. This stage audits schematic topology and table structure. It is not yet a Vero physical-pad continuity audit.

## Closed at this stage

- Active fitted reference set: 67 references, exactly matching R01–R30, C01–C24, IC1–IC4, Q1, S1–S2, P1–P2, LED1, J1–J3.
- Active pin/terminal rows: 170.
- Distinct named electrical nets: 48.
- Duplicate (reference, terminal) keys: 0.
- Blank node assignments: 0.
- Singleton electrical nets: NC (S1.pin9/lug9).
- DNP R31 has been removed from the active electrical pin register. It remains only in the component inventory as a traceability-only, not-fitted source part. It must not connect IN_SW to GND in the actual netlist.

## Topology cross-checks

1. **JFET input:** Q1 is treated as source follower with drain on +9V, gate on Q1_GATE, source on Q1_SOURCE; R01=1M biases gate to VBIAS, C01 couples IN_SW to gate, R02=100k returns source to GND, C02 couples source to IC1A_PLUS.
2. **IC1a / PRE:** IC1 pin 3 is IC1A_PLUS after C02; IC1 pin 1 output feeds 10k || 330p feedback to pin 2; 3k3 + 27n branch from IC1A_FB to VBIAS.
3. **IC2a shaping:** pins 1/2/3 are distinct active-stage nodes; R29=10k || C07=330p feedback from pin 1 to pin 2; R06=3k3 from SHAPE_N1 to pin 2; C06=2n2 from SHAPE_N1 to pin 3; R07=1M from pin 3 to VBIAS. No follower short is allowed.
4. **PRE/TUBE selector:** S2 logical PRE throw = IC1A_PLUS; TUBE throw = TUBE_ATTEN; common = FILTER_SW. S2 physical lug-to-footprint map is not yet frozen.
5. **Filter chain:** S2 common through C09 to FILTER_IN; R09=15k to VBIAS; R10/R11 and C10 form first ladder into IC3a unity buffer; mid-peaking network includes C12/C13=33n, R13=5k6 to VBIAS, R12=12k series and P2=25kB rheostat across IC3A_OUT/MID_IN with wiper strapped to MID_IN.
6. **IC4a/IC4b:** IC4a feedback is R16=15k in parallel with the 22n–6k8–22n branch; IC4b is unity buffer after C18=220n, R18=1k, C19=330n, R19=27k to VBIAS.
7. **Balanced output:** IC3b is a follower; its output feeds IC2b inverting stage through equal 10k input/feedback resistors; two 1k/220uF output legs feed XLR pins 2 and 3. XLR pin 1 is GND. No phantom power.
8. **Bias and LED:** IC1b buffers VBIAS_RAW; all TL072 packages pin 8=+9V and pin 4=GND; orange LED plus 1k5 series resistor and S1c switching are retained.

## Holds / not yet closed

- R12/P2 electrical interpretation is captured from the separate correction graphic, but physical P2 pin numbering awaits the exact potentiometer part and body orientation.
- S2 is logical SPDT only; exact selected switch footprint and pad map are not approved.
- C23/C24 are 220uF output coupling capacitors; polarity remains on hold pending DC bias analysis/measurement. Do not select polarized footprints or publish assembly polarity yet.
- S1 physical footprint orientation must be cross-checked against the selected Taiway drawing and the Vero pad geometry.
- Vero crosswalk still open: every active terminal must be assigned a physical strip row/hole and checked against the complete 31-cut map. The R03 transfer file is not that crosswalk.
- No ERC/DRC or fabricated PCB release claim is made.

## Generated active register

`R043_ACTIVE_PIN_NODE_REGISTER_DRAFT.csv` excludes DNP R31 and is the appropriate input to the next physical Vero audit. The original normalized draft is retained unchanged for traceability.
