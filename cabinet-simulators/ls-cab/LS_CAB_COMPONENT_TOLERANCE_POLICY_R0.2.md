# LS-Cab component tolerance assumptions — R0.2

## User-approved resistor tolerance
All resistors listed as metal-film 1/4 W in the source BOM are modelled as nominal value ±1% (standard precision metal-film assumption). Nominal values are never tuned to the response plot.

## Other component tolerances
The source PDF gives capacitor dielectric/type, capacitance and voltage rating, but no tolerance class or manufacturer/series. Do not silently assign a single exact tolerance and call it source-specified. For deterministic nominal AC runs use nominal capacitance values; for a separate sensitivity run use explicitly labelled conventional procurement assumptions (film ±5%, ceramic ±10%, electrolytic ±20%) unless a specific manufacturer/series is identified. Those sensitivity assumptions are not claims about the author's actual parts.

## Trimmer
3362P 500 kΩ. The adjustment section says start fully clockwise, then turn counter-clockwise to set desired output level without audible distortion. The actual final wiper position used for the published frequency-response plot is not specified. Do not assume a 50% setting as the reference result. Parameterize the wiper position and report it.

## Op amp
BOM says TL072 DIP8, without manufacturer or suffix. Use a vendor's published TL072-family macromodel, with the vendor and model revision documented; do not silently substitute TL072H. The TI TL072/TL072A/TL072B PSpice model is a suitable explicitly labelled vendor model, but cannot prove the original physical IC manufacturer.

## Validity gate
The earlier ideal-op-amp R0.1 deck and its numerical response are withdrawn as evidence. The schematic must be re-transcribed from the source image, including all six amplifier sections, actual TL072 pin connections and the single-supply 1/2U network. No response result is accepted until that exact netlist passes a node-by-node schematic audit and the model include is confirmed in the Actions log.
