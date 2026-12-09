# BAJA R0.4.3 — physical pin closure (revised against full Rev.1 schematic)

Checkpoint: `restore/baja-master-20261209-1732`

## Q1 — Toshiba 2SK117, package 2-5F1D / JEITA SC-43 / TO-92

Viewed from marked/flat face with leads down:
- physical pin 1 (left) = DRAIN → +9V;
- physical pin 2 (middle) = GATE → Q1_G;
- physical pin 3 (right) = SOURCE → Q1_S.

Manufacturer references:
- https://agelectronica.lat/pdfs/textos/2/2SK117.PDF
- https://www.eserviceinfo.com/pdfjsviewer.php?fileid=149837

This assignment is specifically Toshiba's 2-5F1D package drawing. Confirm the purchased part's manufacturer/package before freezing PCB pads.

## S1 — Taiway Series FS 3P-1 M1, nine-lug 3PDT

Terminal-side grid:
```
1   2   3
4   5   6
7   8   9
```
Commons: 2, 5, 8. Throws: 1/3, 4/6, 7/9.

**Correct mapping read from the full Rev.1 schematic:**

| Lug | Pole function | Net |
|---:|---|---|
| 1 | S1a effect throw from input jack | IN_JACK |
| 2 | S1a common, to C1 input | IN_SW |
| 3 | S1a bypass throw, grounds circuit input | GND |
| 4 | S1b effect throw, from 1k after LEVEL wiper | EFFECT_OUT |
| 5 | S1b common, output jack tip | OUT_JACK |
| 6 | S1b bypass throw, directly from input jack tip | IN_JACK |
| 7 | S1c effect throw, LED return | GND |
| 8 | S1c common, LED switch node | LED_SW |
| 9 | S1c bypass throw | NC |

Effect state closes 2-1, 5-4, 8-7. Bypass closes 2-3, 5-6, 8-9. **There is no link between lugs 3 and 6.** In bypass the circuit input is grounded while input jack is connected straight to output jack by the independent S1b pole.

Manufacturer source: Taiway Series FS datasheet, 3P-1 contact table and terminal-side numbering, pages 154–156:
https://www.taiway.com/userfiles/files/products/09.Foot_Switches/Series%20FS_20241231.pdf

## S2 — SPDT ON-ON mini toggle

Logical functions from full schematic:
- COM → 100n tube-filter input capacitor.
- PRE throw → IC1a non-inverting input node (PRE OUT).
- TUBE throw → junction of series 4k7 and shunt 4k7 to VBIAS (TUBE OUT).

Physical pad numbering remains unassigned until exact switch manufacturer/model is selected. Do not freeze a generic footprint.

## Phantom power

No phantom-power generator, feed, switch, rail, or feature is part of the design. Do not add one. The XLR is a balanced line output.

## Important source correction

This revised mapping supersedes the earlier erroneous S1 map. The original drawing's 1M5 input shunt is present in Rev.1 but is excluded from the corrected design per Bajaman's author-confirmed change. Do not restore it to the final BOM/netlist.

