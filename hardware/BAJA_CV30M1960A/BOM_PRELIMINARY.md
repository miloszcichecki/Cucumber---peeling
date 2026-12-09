# BAJA CV30M1960A — preliminary BOM transcription

**Not purchasing-ready.** This is a label inventory read from the supplied Rev.1 schematic and Vero placement reference. Quantities/values must be reconciled in the pin-to-pin schematic transcription before ordering.

## Active devices
- 4 × TL072 dual op-amp, DIP-8
- 1 × 2SK117 N-channel JFET (input buffer; schematic says any small-signal N-channel JFET should work; no substitution selected)

## Controls / switching / connectors
- 1 × 25 kΩ B control (detail drawing labels b25k)
- 1 × 100 kΩ B level control
- S1: 3PDT footswitch
- S2: SPDT mini-toggle
- S1b: output bypass switch contact
- XLR-M3 balanced record output connector
- Input/output and internal pre-out/tube-out connections per schematic

## Passive values visible in Rev.1 source
- Capacitors: 1 µF (multiple), 100 nF, 220 nF, 330 nF, 270 nF, 220 µF (2), 33 nF (2), 22 nF (2), 8.2 nF, 6.8 nF (2), 820 pF (2), 330 pF, 27 nF, 2.2 nF
- Resistors: 1M5, 1M, 100k, 10k, 4k7 (2), 12k (multiple), 15k (multiple), 5k6 (author detail correction), 6k8, 820Ω, 3k3, 3k, 27k, 1k (multiple), 1k5 (schematic LED value; prototype-specific correction needs source reconciliation), 33k (reported blue-LED prototype correction; not yet approved into schematic)

## Hold points
- Confirm exact quantities, electrolytic polarity/voltage ratings, resistor wattages, capacitor dielectric/voltage ratings, JFET pinout and switch pole mapping.
- Balanced output capacitors must be checked for possible 48 V phantom power; 16 V parts are not acceptable.
- Do not order from this preliminary list.
