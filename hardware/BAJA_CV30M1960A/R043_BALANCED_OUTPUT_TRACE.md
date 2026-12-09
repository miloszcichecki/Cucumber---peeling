# BAJA R0.4.3 — output level, balanced line driver and XLR trace

Source: complete Rev.1 schematic right-hand block.

## IC4b buffer and IC3b input

- IC4b pin 7 output = `IC4B_OUT`.
- IC4b pin 7 is directly connected to IC4b pin 6 (voltage follower).
- IC4B_OUT → C=1uF series → `IC3B_PLUS`.
- `IC3B_PLUS` → R=100k → VBIAS.
- IC3b pin 5 = `IC3B_PLUS`.

## Level control / effect output path

- IC4B_OUT → C=1uF → top of LEVEL pot, 100kB.
- LEVEL pot bottom → GND.
- LEVEL wiper → R=1k series → S1b effect throw (Taiway lug 4).
- S1b common (lug 5) → output jack tip.
- S1b bypass throw (lug 6) → input jack tip.
- S1a effect throw (lug 1) → input jack tip; S1a common (lug 2) → circuit input; S1a bypass throw (lug 3) → GND.

## IC3b / IC2b balanced line driver

- IC3b pin 5 = `IC3B_PLUS`.
- IC3b pin 6 = `IC3B_FB`.
- IC3b pin 7 = `IC3B_OUT`.
- IC3b is a voltage follower: pin 7 tied to pin 6.
- IC3B_OUT → R=1k → C=220uF series → XLR-M3 pin 2 (positive leg).
- IC3B_OUT → R=10k → `IC2B_MINUS` (IC2 pin 6).
- IC2b pin 5 = VBIAS.
- IC2b pin 6 = `IC2B_MINUS`.
- IC2b pin 7 = `IC2B_OUT`.
- IC2b feedback: R=10k from pin 7 to pin 6. This makes IC2b a unity-gain inverter around VBIAS, driven from IC3B_OUT through the other 10k.
- IC2B_OUT → R=1k → C=220uF series → XLR-M3 pin 3 (negative leg).
- XLR-M3 pin 1 → GND / cable shield.

## Phantom power

There is no phantom-power circuit. XLR pins 2 and 3 are AC-coupled balanced line outputs through 220uF capacitors and 1k series resistors. XLR pin 1 is ground/shield. No +48V generator, feed, or switch is present or to be added.

## Important implementation checks

- The two 220uF output capacitors must have polarity assigned from the DC operating point of the output buffers, not guessed from the symbol drawing alone. Confirm bias polarity before selecting radial electrolytics.
- Use matching 1k output resistors and matched 220uF capacitors for balanced impedance/low-frequency symmetry.
- XLR pin numbers are viewed from the connector's mating face per the selected Neutrik-compatible chassis connector drawing; verify footprint pad orientation before PCB release.
