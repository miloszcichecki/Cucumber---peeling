# CAB card / 805 connector tongue and lift calculation R0.1
Date: 2026-12-08
Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`

## Purpose
Resolve the vertical geometry using the user's working assumptions: 805 connector height 16 mm; card insertion tongue already includes 2 mm extra reach so the contact pads reliably reach the bottom of the connector.

## Assumptions (not yet verified against the delivered connector)
- MAINBOARD top surface is Z = 0.
- The 805 connector is treated as 16.0 mm high in the card insertion direction.
- The card tongue reaches the bottom of the connector and has 2.0 mm extra insertion length.
- Therefore the current tongue projection below the lower edge of the card PCB is 16.0 + 2.0 = **18.0 mm**.
- The lower edge of the card PCB consequently sits nominally at Z = 18.0 mm above MAINBOARD.
- C5/C6 film capacitor body height above MAINBOARD is 19.6 mm.
- Required mechanical air gap above the capacitor body: 1.0 mm.

## Calculation
| Item | Dimension |
|---|---:|
| 805 connector assumed height | 16.0 mm |
| Existing tongue overtravel | +2.0 mm |
| Current tongue projection | **18.0 mm** |
| C5/C6 body top | 19.6 mm |
| Desired air gap | +1.0 mm |
| Required card lower-edge height | **20.6 mm** |
| Additional rise over current card position | **2.6 mm** |
| Required tongue projection to preserve full connector engagement | **20.6 mm** |
| Additional tongue length beyond the already extended 18 mm tongue | **+2.6 mm** |

## Result
Under these assumptions, the card itself needs to be raised **2.6 mm** relative to the current nominal insertion position if C5/C6 remain where they are. To preserve the same full-depth connector engagement, the insertion tongue must be lengthened from 18.0 mm to **20.6 mm total** (an additional 2.6 mm beyond the existing +2 mm allowance).

This is not a recommendation to raise the card yet. It is the consistent geometric result of the stated assumptions. The preferred PCB solution remains to relocate the interfering components and retain the original card insertion height, if placement and rerouting prove feasible.

## Important geometry caveat
This calculation treats “16 mm connector height” as the usable insertion depth from the connector mouth to its bottom contact limit, and assumes the tongue can project 2 mm past that limit without hitting the MAINBOARD or connector housing. If 16 mm is only the outer housing height and not usable contact depth, the real insertion datum will differ. Confirm against the delivered HONGQIWEI 805 connector before fabrication; do not alter the 805 footprint from this estimate alone.

## Disposition
- Calculation only; no PCB geometry changed.
- MAINBOARD R0.4 remains the rollback candidate (source SHA `f2acf7c9f24e9c5b7cb70f62663bc2e36cede2e5`).
- No KiCad DRC, 3D collision simulation or physical test was run.
- Next PCB task: implement the trial component relocations in a separate candidate, reroute affected nets without changing topology, then audit card corridors and all clearances.
