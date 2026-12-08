# PSU PCB — electrical and mechanical design basis R0.1

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Status: preliminary PCB design definition; not a released schematic, routed PCB or fabrication package.

## 1. Scope

This board is the single central low-voltage supply board for the cabinet-simulator system. It feeds MAINBOARD through a dedicated three-position THT screw terminal. It is not a mains-voltage board.

The user's available adapter is an adjustable DC supply marked 3–12 V DC, 1200 mA, 15 W. The label does not establish a guaranteed current-versus-voltage curve. For design budgeting, treat 1.2 A as the maximum available current and 15 W as a separate maximum-power ceiling until the adapter's actual output capability is measured.

## 2. System output interface — fixed

Use one 3-position THT screw terminal, nominal 5.08 mm pitch as a CAD starting point, from PSU to MAINBOARD:

| Position | Net | Function |
|---:|---|---|
| 1 | +12V | Positive regulated analogue rail |
| 2 | PWR_0V | Supply midpoint / power return |
| 3 | -12V | Negative regulated analogue rail |

Mark polarity and pin order in copper-side and component-side silkscreen. Provide adjacent test points for all three nets. The exact terminal-block order code and current rating remain subject to TME availability and worst-case current calculation.

The matching MAINBOARD connector must use the same pin order. No polarity-reversal ambiguity is permitted.

## 3. Adapter input

Provide a separate two-position THT screw terminal for the existing external DC adapter:
- `VIN+`: adapter positive;
- `VIN-`: adapter negative / input return.

The input terminal is not interchangeable with the ±12 V output terminal. Use distinct reference designators, labels and physical spacing. Include reverse-polarity protection and input transient protection only after their voltage drop, dissipation and selected component ratings have been calculated. Do not assume the adapter's 1200 mA rating is guaranteed at every selector voltage.

The adapter remains external and isolated. Do not put mains circuitry, mains connector, transformer primary or exposed mains conductors on this PCB.

## 4. Rail-generation decision — intentionally open

The board's required output is +12 V / PWR_0V / −12 V. A single 12 V DC adapter cannot produce these rails directly. The negative rail therefore requires an inverting converter or another verified dual-rail source.

Do not freeze the converter IC, module footprint, switching frequency, inductors, compensation, or filter values yet. The negative-rail implementation must be selected only after:
1. the full simultaneous load budget is calculated;
2. the exact converter/module data sheet is checked;
3. switching ripple and conducted/radiated noise are tested in the audio path;
4. thermal and startup behaviour are checked.

Reserve a replaceable converter area on the PSU PCB. Keep its switching loop and magnetic components physically separated from the quiet output terminals, MAINBOARD audio input/buffer region and high-impedance signal traces. Provide space for post-converter filtering, but do not populate guessed filter values.

The PCB must not silently tie AGND to PWR_0V. The system grounding note keeps those conductors distinct pending a complete single-point bond review.

## 5. Preliminary PCB layout requirements

- THT screw terminals for adapter input and MAINBOARD output.
- THT test points: VIN+, VIN−, +12V, PWR_0V and −12V.
- Clear separation between adapter-input area, switching-converter area and quiet output/filter area.
- Wide power tracks sized from the actual load, copper thickness, temperature rise and home-etch capability; do not freeze widths from a generic rule.
- Keep converter hot loop compact; no switching node routed under or beside audio-reference connectors.
- Use explicit polarity markings for electrolytic capacitors and protection devices.
- Mounting holes and enclosure dimensions remain parametric until chassis stack-up is available.
- Board dimensions remain open; do not invent a fixed outline before converter and terminal-block selection.

## 6. Required verification before fabrication

- Adapter output polarity, regulation and current limit measured at 12 V.
- Positive and negative rail regulation under nominal and worst-case simultaneous load.
- Startup overshoot, shutdown behaviour and short-circuit/current-limit response.
- Converter efficiency, thermal rise and input-current budget.
- Ripple spectrum and audio-band contamination at MAINBOARD and cabinet-card supply pins.
- Screw-terminal contact rating, wire gauge, copper width and voltage drop.
- Confirmation that the PSU board introduces no unintended AGND↔PWR_0V bond.

## 7. Release boundary

This document fixes the PSU-to-MAINBOARD screw-terminal interface and board partition. It does not claim that a converter has been selected, that a complete PSU schematic exists, or that a PCB has been routed or passed ERC/DRC. The board remains not fabrication-ready.
