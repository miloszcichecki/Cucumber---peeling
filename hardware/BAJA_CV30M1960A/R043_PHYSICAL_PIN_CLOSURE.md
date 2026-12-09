# BAJA R0.4.3 — physical pin closure (source-backed)

Checkpoint branch: `restore/baja-master-20261209-1711`
Parent: `restore/baja-r0.4.3-cuts-schematic-audit`
Date: 2026-12-09

## Q1 — Toshiba 2SK117, package 2-5F1D / JEITA SC-43 / TO-92

Viewed from the marked/flat face with leads pointing down, Toshiba numbers:
- Physical pin 1 (left) = DRAIN → +9V (rail remains a design hold point).
- Physical pin 2 (middle) = GATE → Q1_G.
- Physical pin 3 (right) = SOURCE → Q1_S.

Manufacturer references:
- https://agelectronica.lat/pdfs/textos/2/2SK117.PDF
- https://www.eserviceinfo.com/pdfjsviewer.php?fileid=149837

This is specifically Toshiba's 2-5F1D package drawing. Do not copy alternate reseller pinouts.

## S1 — Taiway Series FS 3P-1, M1 solder-lug variant

Taiway's numbered terminal-side view is:

```
1   2   3
4   5   6
7   8   9
```

Commons: 2, 5, 8. Throws: 1/3, 4/6, 7/9. For this netlist, define the effect-active state as 2-1 / 5-4 / 8-7 and bypass as 2-3 / 5-6 / 8-9.

**Corrected electrical assignment, read directly from the Rev.1 schematic switch poles:**

| Lug | Function | Net |
|---:|---|---|
| 1 | S1a effect throw, from input jack | IN_JACK |
| 2 | S1a common, to circuit input node before C1 | IN_SW |
| 3 | S1a bypass throw, grounds circuit input | GND |
| 4 | S1b effect throw, from level control through 1k | EFFECT_OUT |
| 5 | S1b common, to output jack tip | OUT_JACK |
| 6 | S1b bypass throw, direct from input jack tip | IN_JACK |
| 7 | S1c effect throw, LED return | GND |
| 8 | S1c common, LED resistor/cathode switching node | LED_SW |
| 9 | S1c bypass throw | NC (unconnected) |

Important: **there is no link between lugs 3 and 6.** In bypass, S1a connects the circuit input to ground (2-3), while S1b independently connects input jack to output jack (5-6). In effect, S1a connects input jack to circuit input (2-1), S1b connects circuit output to output jack (5-4), and S1c grounds the LED return (8-7).

This corrects the earlier erroneous draft map which linked lugs 3 and 6. Do not use that earlier map.

Manufacturer datasheet: https://www.taiway.com/userfiles/files/products/09.Foot_Switches/Series%20FS_20241231.pdf, pages 154–156. The datasheet lists commons 2/5/8 and throws 1/3, 4/6, 7/9 and supplies the terminal-side numbering.

## S2 — SPDT selector

Logical circuit roles:
- Common = S2_OUT, feeding the tube-filter input path.
- PRE throw = IC1a pre-out connection, corrected Vero row G.
- TUBE throw = output of the two-4k7 tube-output attenuator.

Physical pad numbering remains unassigned until the exact mini-toggle manufacturer/model is selected. Keep a logical 1=PRE, 2=COM, 3=TUBE symbol only; do not freeze a footprint from a generic assumed toggle pinout.

## Phantom power

No phantom-power generator, feed, switch, rail, or feature is part of this design. Do not add one. The unit is a balanced line-output device.

## Netlist integrity warning

The earlier generated candidate netlist contained guessed analog-stage connections and is not approved as the source of truth. This pin-closure file closes Q1 and S1 only. The remaining component pins must be traced from the corrected Bajaman schematic and independently cross-checked against the corrected Vero layout and cuts before any PCB routing.
