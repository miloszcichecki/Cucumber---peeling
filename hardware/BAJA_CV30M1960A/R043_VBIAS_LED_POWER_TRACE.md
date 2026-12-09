# BAJA R0.4.3 — VBIAS reference, status LED and power pins

Source: complete Rev.1 schematic lower-left bias/LED block.

## VBIAS generator

- +9V → R=10k → `VBIAS_RAW`.
- `VBIAS_RAW` → R=10k → GND.
- `VBIAS_RAW` → C=1uF → GND.
- IC1b non-inverting input = TL072 IC1 pin 5 = `VBIAS_RAW`.
- IC1b output IC1 pin 7 = `VBIAS`.
- IC1b inverting input IC1 pin 6 is tied directly to IC1 pin 7 (voltage follower).
- `VBIAS` feeds the many bias points in the analog signal chain.

## Status LED

- +9V → orange LED anode.
- LED cathode → R=1k5 → S1c common / Taiway lug 8 = `LED_SW`.
- S1c effect throw lug 7 → GND (LED on in effect mode).
- S1c bypass throw lug 9 → NC (LED off in bypass).
- Preserve the original orange LED and 1k5 series resistor as shown in Rev.1 unless an explicitly approved later LED colour/resistor change is applied. The prior candidate's blue LED/33k substitution is not supported by this source schematic and must not silently replace it.

## TL072 power pins

All four TL072 DIP8 packages use:
- pin 8 = +9V;
- pin 4 = GND;
- section A pins 1/2/3 = OUT/IN−/IN+;
- section B pins 7/6/5 = OUT/IN−/IN+.

This is the original single +9V supply topology. Any proposed higher supply rail is a separate approved design change and requires checking the ratings of all ICs, electrolytics, and other parts.
