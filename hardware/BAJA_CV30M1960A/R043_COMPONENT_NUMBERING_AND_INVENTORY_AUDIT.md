# BAJA R0.4.3 — numbered component inventory closure pass

Checkpoint: `restore/baja-master-20261209-1805`

## Current numbered inventory from the unified register

| Family | Numbering | Count | Status |
|---|---|---:|---|
| Resistors | R01–R30 | 30 | Provisional numbering; values/placement need source audit |
| Capacitors | C01–C24 | 24 | Provisional numbering; C23/C24 polarity held |
| Dual op-amps | IC1–IC4 | 4 | TL072 DIP8; use sockets |
| JFET | Q1 | 1 | 2SK117; package-specific pinout |
| Switches | S1–S2 | 2 | S1 exact Taiway series; S2 physical model open |
| Potentiometer | P1 | 1 | 100kB LEVEL; physical terminal orientation open |
| LED | LED1 | 1 | Orange per original Rev.1 |
| Connectors | J1–J3 | 3 | Input jack, output jack, XLR-M3 |

The current register therefore contains 65 unique numbered component references: 30 R, 24 C, 4 IC, 1 Q, 2 S, 1 P, 1 LED and 3 J.

## Stable reference assignment policy

- Keep R01–R30 and C01–C24 as the current provisional reference sequence; do not renumber mid-audit.
- IC1–IC4 are four TL072 packages, each DIP8 socketed.
- Q1 is the 2SK117 JFET.
- S1 is the Taiway FS 3P-1 footswitch. S2 is the PRE/TUBE SPDT ON-ON selector.
- P1 is the LEVEL 100kB potentiometer.
- LED1 is the orange status LED.
- J1 input jack, J2 output jack, J3 balanced XLR-M3.
- Do not silently add phantom power, a second LED, or other unshown parts.

## Items that prevent calling the inventory fully closed

This is a numbered inventory closure pass for the *currently reconstructed draft*, not yet proof that every physical part on the complete Bajaman Rev.1 and correction graphic has been captured. Outstanding:
1. Reconcile all 30 resistor and 24 capacitor entries against the full-size source drawing, including any parts omitted from the earlier partial trace.
2. Check the user/Bajaman correction graphic for the mid-peaking network/pot variant; do not mix the fixed Rev.1 33n–5k6–33n version with a later adjustable network.
3. Reconcile the Vero lead map and every cut to the final component list; the R03 file is only a copper strip transfer.
4. Resolve S2 exact part, P1 lug orientation, Q1 package, and C23/C24 electrolytic polarity before footprints are frozen.
5. The current R/C pin-node assignments are not all independently verified. In particular, keep the known source ambiguities visible rather than treating draft assignments as netlist truth.

## Reference audit results

- No duplicate reference designators in the generated inventory.
- Sequences are contiguous: R01–R30 and C01–C24.
- No reference renumbering performed.
- Inventory file: `R043_MASTER_COMPONENT_INVENTORY_DRAFT.csv`.


## Revision update — B25k correction graphic integrated

The author/user correction graphic was recovered and inspected. It adds P2=25kB rheostat to the mid-peaking network, with the wiper strapped to the MID_IN end. It also confirms R12=12k, superseding the earlier draft's 15k. C12/C13 remain 33n each; R13 remains 5k6 to VBIAS. See `R043_MID_NETWORK_CORRECTION_B25K.md`.

Updated draft inventory: 67 references; Q=1, IC=4, S=2, R=30, C=24, P=2, LED=1, J=3. Duplicate refs: none. Physical P2 terminal numbering is deliberately not frozen until exact potentiometer part is selected.
