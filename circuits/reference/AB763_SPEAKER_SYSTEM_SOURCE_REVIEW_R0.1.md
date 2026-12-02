# Twin Reverb speaker-system source review R0.1

**Status: PARTIAL / NOT MODEL-READY.** This note records grounded configuration evidence and prevents an unsupported single-driver assumption. It does not claim that a vintage loudspeaker model has been parameterized or validated.

## Electrical configuration baseline

- The Twin Reverb cabinet uses two 12-inch loudspeakers.
- The documented '65 Twin Reverb specification gives two 12-inch, 8-ohm Jensen speakers and a 4-ohm output impedance. Two nominal 8-ohm drivers in parallel give 4 ohms nominal.
- Keep the 4-ohm resistor only as a diagnostic baseline. The canonical loudspeaker load must be frequency-dependent and include the two drivers in parallel; the cabinet/acoustic response is a distinct layer from the electrical impedance seen by the output transformer.
- The AB763 factory layout shows the internal and extension speaker connections, but the OCR text does not establish a unique vintage driver model or its T/S parameters.

## Candidate driver configurations — not interchangeable

1. **Jensen C12N pair — primary standard-reference candidate.** Jensen's own vintage-replacement/application table lists the black Twin Reverb (1963–1967) with C12N, alongside Oxford 12T6. Fender's '65 reissue manual says its reissue speakers are duplicates of the original Jensen 12-inch "Specially Designed for Fender" speakers used during the 1960s. This supports Jensen as a credible baseline family, but does not prove that every original AB763 shipped with identical C12N drivers.
2. **Oxford 12T6 pair — alternate historical configuration.** Jensen's application table lists Oxford 12T6 as another Twin Reverb black-era speaker. Keep this as a separate model/configuration pending stronger original-production sourcing and vintage driver parameters.
3. **JBL D120F pair — premium/optional configuration.** Multiple historical/secondary sources identify JBL D120F as a Twin Reverb factory option. Treat as a separate option model, not as the default Jensen baseline. Verify exact option availability and era before freezing a particular reference variant.

## Evidence and limits

- Fender '65 Twin Reverb owner's manual: output 4 ohms; speaker complement two 12-inch, 8-ohm Jensen drivers. This is a Fender reissue specification, not a complete bill of materials for every 1963–1967 vintage production unit.
- Fender '65 Twin Reverb manual introduction: the reissue speakers are described as duplicates of the original Jensen 12-inch "Specially Designed for Fender" speakers used for many years during the 1960s. This is useful manufacturer context but not an exact vintage Jensen model number.
- Jensen Loudspeakers' vintage amp replacement/application table: Twin Rev Black '63–'67, 80W, C12N / Oxford 12T6 / JBL D120F. This is supplier replacement guidance, not a factory serial-number-level production register.
- AB763 factory layout: confirms speaker and extension-speaker connections; does not provide speaker impedance curve or electro-mechanical parameters.

## Model plan

For each candidate pair:
- Model each driver's small-signal electrical impedance from its own measured/documented parameters: DC voice-coil resistance, voice-coil inductance, free-air resonance, Q parameters and electromechanical coupling.
- Connect the two driver impedances in parallel at the factory output connection.
- Add a cabinet/acoustic model only as a separate, explicitly defined subsystem. Do not mix acoustic response into the electrical load unless the acoustic/mechanical feedback is represented consistently.
- Validate impedance magnitude and phase versus frequency against measurement or reliable manufacturer data. Vintage driver age, recone state and production spread require ranges.
- Until vintage T/S data or impedance measurements are obtained, mark candidate models BLOCKED / PARAMETER DATA INCOMPLETE. Do not fill missing values with modern replacement-speaker data and label it vintage.

## Sources

- Fender '65 Twin Reverb owner's manual, specification: https://manuzoid.com/manuals/DMjjY-Fender%20%2765%20Twin%20Reverb%C2%AE%20Owner%27s%20manual
- Fender '65 Twin Reverb manual, introduction: https://wiki.newadelphi.uk/wiki/images/5/5b/Fender65TwinReverbManual.pdf
- Jensen Loudspeakers, Vintage Amp Replacements: https://www.jensentone.com/index.php/vintage-amp-replacements
- Fender AB763 Twin Reverb factory layout: https://el34world.com/charts/Schematics/Files/Fender/Fender_twin_reverb_ab763_layout.pdf
- Secondary historical cross-check for the Jensen/Oxford/JBL alternatives: https://tcguitar.com/fender-twin-reverb-guide/

