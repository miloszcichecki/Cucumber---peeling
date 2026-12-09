# BAJA R0.4.3 — physical pin closure (source-backed)

Checkpoint branch: `restore/baja-master-20261209-1711`
Parent: `restore/baja-r0.4.3-cuts-schematic-audit`
Date: 2026-12-09

## Q1 — Toshiba 2SK117, package 2-5F1D / JEITA SC-43 / TO-92

The Toshiba manufacturer drawing numbers the leads, viewed from the marked/flat face with leads pointing down:

| Physical lead | Toshiba terminal | Schematic net |
|---:|---|---|
| 1 (left) | DRAIN | +9V (subject to final supply reconciliation) |
| 2 (middle) | GATE | Q1_G |
| 3 (right) | SOURCE | Q1_S |

This matches the manufacturer's drawing: 1=Drain, 2=Gate, 3=Source. Do not substitute pinouts copied from unrelated 2SK117 reseller listings or other JFET families. Confirm the purchased part is actually Toshiba 2-5F1D or a traceable equivalent before using this physical pad map.

Primary datasheet references:
- Toshiba 2SK117 PDF: https://agelectronica.lat/pdfs/textos/2/2SK117.PDF
- Text extraction also available at https://www.eserviceinfo.com/pdfjsviewer.php?fileid=149837

## S1 — Taiway Series FS 3P-1, solder-lug variant M1

The manufacturer's terminal numbering and contact table are definitive. The numbered terminal view is a 3×3 grid:

```
1   2   3
4   5   6
7   8   9
```

Commons: 2, 5, 8. Throws: 1/3, 4/6, 7/9.

For this design, assign the circuit-active state to the 2-1 / 5-4 / 8-7 set, and bypass to the 2-3 / 5-6 / 8-9 set:

| S1 lug | Function | Net |
|---:|---|---|
| 1 | Effect input throw | IN_C1 |
| 2 | Input common | IN_JACK |
| 3 | Bypass input/output link throw | BYPASS_LINK |
| 4 | Effect output throw | EFFECT_OUT |
| 5 | Output common | OUT_JACK |
| 6 | Bypass input/output link throw | BYPASS_LINK |
| 7 | LED-on throw (ground) | GND |
| 8 | LED common | LED_SW |
| 9 | LED-off throw | NC (no copper connection) |

Fit a copper link between lugs 3 and 6 (or the equivalent two PCB pads). In effect state, contacts 2-1, 5-4 and 8-7 close. In bypass state, contacts 2-3, 5-6 and 8-9 close; because 3 and 6 are linked, input connects directly to output and the LED return is open.

**Footprint orientation:** use the manufacturer's terminal-side numbering view. Do not mirror this 3×3 numbering when transferring to a PCB footprint. Taiway lists both M1 solder lug and M2 PC-through-hole variants; this project needs the exact M1 or M2 mechanical drawing selected before footprint coordinates are frozen.

Manufacturer datasheet: https://www.taiway.com/userfiles/files/products/09.Foot_Switches/Series%20FS_20241231.pdf (pages 154–156; 3PDT contact table and terminal layout).

## S2 — SPDT selector

The circuit's electrical roles are:
- Common = S2_OUT
- PRE throw = corrected Vero row G / PRE OUT
- TUBE throw = TUBE_OUT after the 2×4k7 level trim

Do not assign physical footprint pad numbers yet: the source materials identify S2 as SPDT but do not specify a manufacturer/model or its physical terminal numbering/orientation. Use a logical symbol pin map only until the actual toggle part is selected and its datasheet is checked. This is a deliberate hold point, not a missing electrical function.

## Phantom power

No phantom-power generator, phantom-power feed, phantom-power switch, or phantom-power rail is part of this design. Do not add one. The unit is a balanced line-output device. The earlier mention of phantom power was only an external-connection risk note and must not be interpreted as a requested mixer feature or as circuitry to include in this pedal.

## Corrections to previous draft files

The earlier generated candidate netlist included guessed inter-stage nodes and op-amp connections that were not yet traced pin-by-pin against the corrected author schematic and Vero. Therefore it is **not approved as the source of truth** and must not be used to route or fabricate a PCB. Keep the author-source audit as authority. This pin-closure document closes the Q1 Toshiba pinout and S1 Taiway lug numbering only; it does not falsely certify the remaining analog topology or S2 physical pads.

## Next netlist rule

Every component pin must be assigned from the corrected Bajaman schematic, then cross-checked against the corrected Vero rows/strips and cuts. Each net row must include all endpoints and a source-evidence locator. No net is marked VERIFIED merely because a guessed circuit topology has no singleton nodes.
