# Technical references

These references support component-envelope checks only. They do not validate the proposed audio topology or the transformer/PSU safety design.

1. Texas Instruments, **TL07xx Low-Noise, FET-Input Operational Amplifiers**, datasheet SLOS080W, Rev. W (July 2025): https://www.ti.com/lit/ds/symlink/tl072.pdf
   - Includes TL071/TL072/TL074 family, recommended total supply voltage, input common-mode limits, package-dependent conditions, pinouts and application guidance.
   - Re-check the exact TL074 orderable suffix and package before locking the BOM. Do not treat all TL074 suffixes/packages as electrically identical.
2. Texas Instruments, **TL074CN product page**: https://www.ti.com/product/TL074/part-details/TL074CN
   - Product listing identifies TL074CN as a 14-pin PDIP quad op amp. Inventory/availability is distributor- and date-dependent.
3. Texas Instruments, **TL072 product page**: https://www.ti.com/product/TL072
   - Candidate dual op amp for the shared V_REF buffer only; verify exact suffix/package and single-supply operating envelope.

## Design implications

- TL074 is not rail-to-rail. In +12 V / 0 V mode, V_REF ≈ +6 V does not by itself guarantee adequate input common-mode range for a large bipolar audio signal.
- The TL07xx datasheet gives package/device-dependent minimum total supply and input common-mode conditions. Check the exact ordered variant, not only the family name.
- The proposed TL072 V_REF buffer is a candidate, not an approved production part. Confirm startup, load stability, output swing, noise and total V_REF_BUS current with all cards connected.
- Component availability and pricing must be checked at procurement time. No supplier stock claim is frozen by this document.

## Cabinet reference profiles — CAB-FENDER

4. Fender, **“Going Low: The History of the Bassman”**: https://www.fender.com/articles/parts-and-accessories/going-low-the-history-of-the-bassman
   - Manufacturer history for the Tweed Bassman 5F6-A family, its four 10-inch speakers and late Jensen P10Q fitment.
5. Jensen Loudspeakers, **“Vintage Amp Replacements”**: https://www.jensentone.com/vintage-amp-replacements
   - Historical replacement cross-reference lists Twin Reverb blackface 1963–1967 with Jensen C12N/Oxford variants and Tweed Bassman 1958–1960 with Jensen P10R/P10Q variants.
6. Jensen, **replacement cross-reference table**: https://jensen.com.pl/podstrona/21-tabela-zamiennikow
   - Additional historical cross-reference for Fender model/year and Jensen speaker families.
7. Mojotone, **“Fender Narrow Panel Tweed Bassman”**: https://mojotone.com/blogs/fender-field-guide/fender-narrow-panel-tweed-bassman
   - Cabinet and speaker-family reference for the 1955–1960 narrow-panel Tweed Bassman, including 4×10 P10R/P10Q fitment.

These sources establish the named historical reference families only. They do **not** provide validated electrical transfer curves for the finished cabinet/speaker systems. Obtain measured or otherwise defensible magnitude/phase data before choosing CAB-FENDER R/C values.

8. Jensen, **C12N specification sheet**: https://www.amplifiedparts.com/sites/default/files/associated_files/c12n_specification_sheet.pdf
   - 8 Ω version: Fs 112 Hz, Qts 0.92; includes individual-driver frequency/impedance response measured on an IEC baffle.
9. Jensen, **P10R specification sheet**: https://www.fullcompass.com/common/files/29317-JensenLoudspeakersP10RSpecSheet.pdf
   - 8 Ω version: Fs 97 Hz, Qts 1.62; includes individual-driver frequency/impedance response measured on an IEC baffle.

Important limitation: the Jensen plots are driver-on-IEC-baffle data, not finished Twin Reverb 2×12 or Tweed Bassman 4×10 cabinet measurements. Use them as component baselines only. Do not treat them as the final cabinet transfer target or double-count their response with later microphone simulation.

10. Line 6, **POD Go 2.0 Owner's Manual — Cab Models**: https://line6.com/data/6/0a020a3f1149b654a85686fd57/application/pdf/POD%20Go%202.0%20Owner
    - Lists a 2×12 Twin/C12N cabinet model and a 4×10 Tweed/P10R cabinet model. This corroborates the chosen cabinet/speaker families but does not publish the raw transfer data.
11. Jensen P10R, **SuperCabinet IR Library**: https://www.ilio.com/jensen-p10r-supercabinet-ir-library
    - Describes systematic P10R captures in 1×10, 2×10 and 4×10 open-back cabinets, with multiple microphones and positions. The mic/position content must be separated from the Cab-only target before use.
12. Tone Factor, **1965 Twin Reverb Jensen C12N 2×12 IR pack demo**: https://www.youtube.com/watch?v=JtDxPEsnibQ
    - Describes a vintage 1965 Twin Reverb 2×12 with original C12N speakers and multi-microphone/multi-position IR captures. Treat the resulting IRs as mic-plus-cab captures unless the microphone response is de-embedded.
