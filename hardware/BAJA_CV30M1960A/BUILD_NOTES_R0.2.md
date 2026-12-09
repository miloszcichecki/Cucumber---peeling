# BAJA CV30M1960A — R0.2 build status

## Source files inspected
The source schematic GIF, author Vero layout, author Vero cuts, and prototype gutshot were retrieved from the user's Gmail attachments and inspected.

## Author-confirmed corrections applied to the stripboard transfer artwork
- Omit the 1M5 input resistor. Bajaman states it is unnecessary because the input capacitor is grounded in bypass; it does not affect frequency or phase response.
- Change the 6k8 connected to the pair of 33n capacitors in the mid-notch section to 5k6.
- Connect S2 PRE OUT to Vero row G.
- LED current-limiting resistor: 33k with the blue LED used in the prototype, not the 1k5 shown on the schematic.

Sources:
- https://www.freestompboxes.org/viewtopic.php?t=28982
- https://www.freestompboxes.org/viewtopic.php?start=20&t=28982
- https://www.freestompboxes.org/viewtopic.php?start=40&t=28982

## Output generated in the conversation
- `BAJA_CV30M1960A_COPPER_STRIPBOARD_1to1.pdf`: 1:1 copper-side stripboard artwork, derived from the author Vero cut map.
- `BAJA_CV30M1960A_LAYOUT_AND_BUILD_NOTES.pdf`: source schematic, component-side Vero layout, copper-side cuts and correction notes.

## Important scope limit
This is a transfer-ready reproduction of the corrected Vero strip topology on a 2.54 mm grid. It is **not** a newly optimized/rerouted KiCad PCB and has not been electrically validated by ERC/DRC or SPICE. Before etching, print at 100%, verify the 50 mm scale bar, inspect the artwork against the original Vero layout/cuts, and confirm component polarity/connector wiring. In particular, balanced XLR output electrolytics must be rated for possible 48 V phantom power; 16 V parts are unsuitable.
