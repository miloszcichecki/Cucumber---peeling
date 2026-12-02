# Twin Reverb speaker-system source review R0.2

**Status: REPRESENTATIVE MODEL DEFINED / PROVISIONAL PARAMETERS.** This revision adopts a practical historical reference load so the complete amplifier reconstruction can proceed. It does not claim that every original AB763 shipped with one exact speaker model, nor that modern published C12N data are identical to a 1960s production sample.

## Binding project decision

Use a **two-driver, 12-inch, nominal 8-ohm-per-driver pair in parallel**, connected to the factory 4-ohm speaker output. This is the canonical electrical load topology for the reference model.

The baseline driver shall be a **period-class ceramic guitar-speaker surrogate**, anchored initially to the published 8-ohm Jensen C12N data because C12N is a well-supported standard-reference candidate for blackface Twin Reverb. The surrogate represents the common electrical behaviour of a pair of classic 12-inch guitar speakers; it is not a claim that the vintage Jensen, Oxford and JBL units were acoustically identical.

This is deliberately a useful engineering abstraction:
- Preserve nominal 4-ohm system impedance and the non-resistive, frequency-dependent loudspeaker impedance.
- Use one shared baseline for the first complete-reference simulation and all block-level comparisons.
- Treat Jensen/Oxford/JBL differences as a bounded sensitivity envelope and optional variants, not as three separate mandatory amplifier projects.
- Do not let unavailable archival T/S data block completion of the reference netlist.
- Keep speaker acoustic frequency response and cabinet radiation outside the electrical OT load model unless explicitly coupled in a later electro-acoustic model.

## Historical configuration basis

- Fender's '65 Twin Reverb specification gives two 12-inch, 8-ohm Jensen speakers and a 4-ohm output. Two nominal 8-ohm drivers in parallel give 4 ohms nominal. This is a Fender reissue specification, not a serial-number-level BOM for every 1963–1967 amp.
- Jensen's vintage amp replacement/application table lists Twin Reverb Black '63–'67 with C12N, Oxford 12T6 and JBL D120F. This supports a family of historically plausible drivers, not exact equivalence.
- JBL's period D120F brochure lists an 8-ohm version and 100 W power capacity. JBL is therefore retained as an optional sensitivity case, not the baseline.
- The factory layout confirms the speaker/extension-speaker connection arrangement; it does not define the individual driver's impedance curve.

## Provisional baseline parameters — 8-ohm C12N-class proxy

The following published current C12N 8-ohm specification is used as a **provisional proxy**, not vintage-original measurement:

| Parameter | Per driver | Pair, identical drivers in parallel |
|---|---:|---:|
| Nominal impedance | 8 ohm | 4 ohm nominal |
| Voice-coil DC resistance Re | 6.05 ohm | 3.025 ohm DC |
| Voice-coil inductance Le (1 kHz) | 0.90 mH | approx. 0.45 mH |
| Free-air resonance Fs | 113 Hz | same resonance |
| Qms | 7.52 | Not directly halved |
| Qts | 1.02 | Driver Q parameters remain per-driver model inputs |
| Derived Qes | approx. 1.18 | Derived per driver |
| Mms | 29.9 g | Two separate mechanical systems |
| Cms | 66 um/N | Two separate mechanical systems |
| BL | 10.46 Tm | Two separate electromechanical systems |
| Vas | 22.6 L | Two drivers; cabinet coupling treated separately |

The pair must be represented as **two individual driver models connected in parallel**, not as a single fictitious driver with casually averaged mechanical parameters. The pair's DC resistance is about 3.0 ohms while its nominal impedance is 4 ohms; this is normal and must not be “corrected” to a 4-ohm resistor.

## SPICE implementation strategy

1. First integration baseline: two identical C12N-class small-signal electromechanical impedance models in parallel, using the provisional parameters above.
2. Keep the 4-ohm resistor as a separate diagnostic fixture only.
3. Add a low/nominal/high historical envelope for resonance, Re, Le and Q/electromechanical damping. Until primary vintage measurements are available, label these as **engineering sensitivity bounds**, not measured historical production tolerances.
4. Add optional Oxford 12T6 and JBL D120F variants only when defensible data or impedance measurements are available. For now, they are qualitative historical variants; do not fabricate numeric parameter sets.
5. The speaker impedance model is a small-signal load. Large-signal cone compression, heating, excursion limits and power compression are outside the first-pass electrical reference and can be added as nonlinear refinements.
6. Validate magnitude and phase of Z(f), including the low-frequency resonance peak and rising high-frequency inductive impedance. Confirm the reflected primary load through the output transformer model.

## What this unlocks — and what remains open

**Unlocked:** complete-reference schematic/netlist work may proceed using the defined two-speaker, 4-ohm nominal, frequency-dependent surrogate. Exact vintage speaker serial/model is no longer a blocker.

**Still open:** cabinet internal volume/geometry and acoustic response; vintage-specific Jensen/Oxford/JBL parameter spread; exact original speaker model for any particular amp; OT-to-speaker reflected-load validation.

## Sources

- Fender '65 Twin Reverb owner's manual, speaker and output specification: https://manuzoid.com/manuals/DMjjY-Fender%20%2765%20Twin%20Reverb%C2%AE%20Owner%27s%20manual
- Jensen C12N current published specification sheet (used only as provisional proxy): https://www.jensentone.com/specification-sheet/16
- Jensen vintage amp replacement/application table: https://www.jensentone.com/index.php/vintage-amp-replacements
- JBL Musical Instrument Loudspeakers brochure (D120F specifications): https://www.cieri.net/Documenti/JBL/Documenti%20tecnici/Cataloghi/JBL%20-%20Musical%20Instrument%20Loudspeakers%20-%20D110F%2C%20D120F%2C%20D130F%2C%20D140F%20-%20Brochure%20%281970%29%20%28English%29.pdf
- Fender AB763 Twin Reverb factory layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
