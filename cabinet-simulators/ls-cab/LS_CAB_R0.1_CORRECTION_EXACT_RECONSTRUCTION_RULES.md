# LS-Cab R0.1 — correction and exact-model requirements

The first-pass deck `LS_CAB_SIX_CHANNEL_IDEAL_R0.1.cir` is **withdrawn as a circuit reconstruction**. It used an idealized op-amp and provisional hand-assigned node connections. Its AC result is not evidence about the published LS-Cab circuit and must not be used to judge the author’s plot.

## What the source PDF actually specifies

From page 2 schematic and page 2 parts list:

- ICs: 3 × TL072, DIP-8. The PDF does not identify a semiconductor manufacturer or suffix (TL072/TL072A/TL072B).
- Trimmer: 3362P, 500 kΩ. The PDF does not state manufacturer, tolerance code, or adjustment position for the response plot. The setup instructions say to start fully clockwise, then turn counter-clockwise to set output level.
- Resistors: metal film, 1/4 W, values and quantities listed in the PDF. No resistance tolerance or manufacturer/series is specified.
- Capacitors: dielectric/type, value and voltage ratings are listed (ceramic disc, ceramic, film R=5 mm, electrolytic). No capacitance tolerance or manufacturer/series is specified.
- Supply: single positive supply, 9–12 VDC. The schematic includes 1/2U bias rail and local supply filtering.
- Output load / measurement impedance: not explicitly specified in the PDF schematic or parts list.

## Exactness policy

1. Reconstruct the wiring from the original schematic image, not from the withdrawn provisional netlist.
2. Use a vendor SPICE macromodel for the specified TL072 family. TI publishes a TL072/TL072A/TL072B PSpice model; the PDF itself does not identify TI as the physical manufacturer, so the model vendor is a documented modelling choice, not a claim about the original BOM.
3. Do not silently substitute TL072H or another amplifier.
4. Use only component values, types, ratings and quantities stated in the PDF.
5. Where manufacturer, tolerance, or measurement loading is absent from the source, mark it unknown. Do not invent a value and do not claim a unique one-to-one reproduction.
6. Treat the response-plot measurement conditions and trimmer setting as unknown until evidence is found. Run a clearly labelled sensitivity sweep only after the schematic topology and named parts are correctly reconstructed.

## Current conclusion

No conclusion about whether the author’s graph is true or false is justified by the first-pass run. That run is invalid for that purpose. The LS-Cab response must be re-measured after the exact schematic transcription and documented model/unknowns audit.
