# BAJA CV30M1960A — preliminary BOM transcription (R0.4 corrected-source pass)

**Not purchasing-ready.** This is an inventory transcribed from the supplied schematic, corrected Vero layout, prototype photograph, and Bajaman's author-confirmed forum corrections. Exact quantities, pin mapping, ratings, and footprints still require the complete netlist.

## Active devices
- 4 × dual op-amp, DIP-8 socketed. Prototype: OPA2134. Bajaman-approved alternatives: TL072, NE5532, LM833; TL062 is an option when low current is desired. Select one model for the build, not a mixture.
- 1 × 2SK117 N-channel JFET input buffer. Bajaman says any suitable small-signal N-channel JFET should work; exact pinout and substitute remain to be verified.

## Controls / switching / connectors
- 1 × 25 kΩ B control (detail drawing labels b25k)
- 1 × 100 kΩ B level control
- S1: 3PDT footswitch
- S2: SPDT mini-toggle
- S1b: output bypass switch contact (confirm pole mapping against corrected drawing)
- XLR-M3 balanced record output connector
- Input/output and internal pre-out/tube-out connections per corrected schematic

## Passive values visible in supplied Rev.1 source, with R0.4 corrections
- Capacitors: 1 µF (multiple), 100 nF, 220 nF, 330 nF, 270 nF, 220 µF (2), 33 nF (2), 22 nF (2), 8.2 nF, 6.8 nF (one network), 820 pF (2), 330 pF, 27 nF, 2.2 nF.
- Resistors: 1 MΩ, 100 kΩ, 10 kΩ, 4.7 kΩ (2 in tube-driven output divider), 12 kΩ (multiple), 15 kΩ (multiple), 5.6 kΩ (corrected mid-notch resistor), 6.8 kΩ (retain in the separate 22 nF network), 820 Ω, 3.3 kΩ, 3 kΩ, 27 kΩ, 1 kΩ (multiple), 33 kΩ (blue status LED prototype value).
- **Do not populate:** 1.5 MΩ input resistor; Bajaman confirms it is omitted from the finished pedal and corrected Vero.
- **Do not use:** 1.5 kΩ LED resistor; prototype uses blue LED with 33 kΩ series resistor.

## Hold points
- Confirm exact quantities, electrolytic polarity/voltage ratings, resistor wattages, capacitor dielectric/voltage ratings, JFET pinout and switch pole mapping from the complete corrected schematic/netlist.
- Balanced output capacitors must be checked for possible 48 V phantom power; 16 V parts are not acceptable.
- Bajaman recommends higher supply headroom (18–30 V), but the final rail must be selected only after every device and capacitor rating is checked. Do not infer a finalized supply from this note.
- Do not order from this preliminary list.
