# Cabinet card — corrected TLE2074AIN physical pin map R0.1

This file corrects the legacy channel-local A/B/C/D notation in the first component manifest. It uses the TI TLE2074AIN DIP-14 physical pinout:

| Section | OUT | IN− | IN+ |
|---|---:|---:|---:|
| A | 1 | 2 | 3 |
| B | 7 | 6 | 5 |
| C | 8 | 9 | 10 |
| D | 14 | 13 | 12 |
| Supply | +V pin 4 | −V pin 11 | |

The corrected manifest `CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv` expands every section-local channel into physical package pad numbers. It retains all R0.7 values and signal topology; it does not alter the filter design.

## Corrected package maps

- U1: 1=TW_BUF;2=TW_BUF;3=TW_HP1;4=+12V;5=TW_N2;6=TW_FB;7=TW_HP2_OUT;8=TW_SPLIT;9=TW_SPLIT;10=TW_OUT;11=-12V;12=AGND;13=TW_INV_N;14=TW_INV_OUT
- U2: 1=T1_OUT;2=T1_N;3=AGND;4=+12V;5=AGND;6=T2_N;7=T2_OUT;8=T3_OUT;9=T3_N;10=AGND;11=-12V;12=AGND;13=T4_N;14=T4_OUT
- U3: 1=TW_SUM_OUT;2=TW_SUM_N;3=AGND;4=+12V;5=TW_LP_B;6=TW_LP_N;7=TW_FINAL;8=BASS_LF_BUF;9=BASS_LF_BUF;10=BASS_LF_HP1;11=-12V;12=BASS_LF_N2;13=BASS_LF_FB;14=BASS_LF_HP2_OUT
- U4: 1=BASS_OUT;2=BASS_OUT;3=BASS_LF_OUT;4=+12V;5=AGND;6=B_INV_N;7=B_INV_OUT;8=B1_BP_OUT;9=B1_BP_N;10=AGND;11=-12V;12=AGND;13=B2_BP_N;14=B2_BP_OUT
- U5: 1=B3_BP_OUT;2=B3_BP_N;3=AGND;4=+12V;5=AGND;6=B4_BP_N;7=B4_BP_OUT;8=B_SUM_OUT;9=B_SUM_N;10=AGND;11=-12V;12=B_LP_B;13=B_LP_N;14=BASS_FINAL

## Connector mapping (functional, not yet physical pad numbering)

The eight logical nets remain:
1. +12V
2. -12V
3. PWR_0V
4. TWIN_IN
5. TWIN_OUT
6. BASSMAN_IN
7. BASSMAN_OUT
8. AGND

For the selected 805 16P connector, working electrical usage is eight contacts on one card face active and eight opposing-face contacts NC. This avoids inventing unplated through-connections on a single-sided home-etched board. The actual socket's pin numbering and which physical face corresponds to positions 1–8 must be taken from its drawing/sample before assigning pad numbers. Opposing contacts are not assumed internally common.

## Verification

- Five TLE2074AIN packages: all four amplifier sections mapped to physical pins, plus pins 4 and 11 supplies.
- DIP14 physical pin numbering is explicit in the corrected CSV.
- No changes to R0.7 component values, nets, or stage allocation.
- Connector pad numbering, mechanical footprint and edge-pad dimensions remain OPEN.
