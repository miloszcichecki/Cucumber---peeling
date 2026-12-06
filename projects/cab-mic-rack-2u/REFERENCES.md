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

## Current Jensen driver specifications and systematic IR data

13. Jensen, **C12N current specification sheet**: https://www.jensentone.com/specification-sheet/16
    - Current 8 Ω version: Fs 113 Hz, Qts 1.02, Re 6.05 Ω, Le 0.90 mH at 1 kHz, sensitivity 97.7 dB (1 W/1 m). This current manufacturer sheet supersedes the older C12N PDF values previously recorded above.
14. Jensen, **P10R current specification sheet**: https://www.jensentone.com/specification-sheet/36
    - Current 8 Ω version: Fs 97 Hz, Qts 1.62, Re 6.68 Ω, Le 0.54 mH at 1 kHz, sensitivity 94.2 dB (1 W/1 m).
15. Overloud / Jensen, **C12N SuperCabinet IR Library**: https://www.ilio.com/jensen-vintage-ceramic-c12n-supercabinet-ir-library
    - 1728 IRs; C12N in 1×12 open-back, 2×12 open-back and 2×12 closed-back cabinets; 18 microphones, four horizontal positions and two distances. The product page has one sentence incorrectly describing C12N as AlNiCo; use Jensen's current driver specification sheet, which identifies it as ceramic/ferrite, for material and electrical data.
16. Overloud / Jensen, **P10R SuperCabinet IR Library**: https://www.ilio.com/jensen-p10r-supercabinet-ir-library
    - 864 IRs; P10R in 1×10, 2×10 and 4×10 open-back cabinets; 18 microphones, four horizontal positions, two distances and two angulations.
17. Fender, **Tone Master '59 Bassman**: https://www.fender.com/products/tone-master-59-bassman
    - Confirms four 10-inch Jensen P10R drivers and documents factory IR output with multiple microphone options. This is a modern product/capture chain and a cross-check, not an original 1959 cabinet measurement.
18. Fender Support, **Tone Master Twin Reverb firmware and IR Manager update**: https://support.fender.com/hc/en-us/articles/42521979921051-Fender-Tone-Master-Twin-Reverb-Firmware-and-IR-Manager-App-Update
    - Documents the Tone Master Twin's Jensen N-12K line-out IR capture variants using SM57 and Royer 121; N-12K is not the C12N reference driver, so use only as a workflow/microphone cross-check.
19. Overloud / Jensen, **C12N IR Library export capability**: https://www.overloud.com/products/jensen-vintage-ceramic-c12n-supercab-ir-library
    - Describes export of crafted IRs in WAV for hardware modelers/software loaders. Commercial library access and license terms apply.
20. Tone Factor, **1965 Twin Reverb C12N 2×12 XR IR Pack**: https://www.tonefactor.co/product-page/65-twin-reverb-c12n-2x12-xr-ir-pack
    - Secondary cross-check with nine microphones and four speaker positions. The pack includes enhanced and top-boost versions; use only the unaltered single-mic captures for any comparison.


## Free Jensen driver response charts used for CAB baseline

- Jensen C12N 8 Ω, manufacturer/SICA sheet ZJ06141 (20/09/2016), IEC-baffle response chart: https://www.electroharmonix.co.jp/jensen/img/vintage/c/jensen-c12n/jensen-c12n.pdf
- Jensen P10R 8 Ω, manufacturer sheet ZJ05051 (25/03/2011), IEC-baffle response chart: https://media.tubetown.net/info/datenblaetter/jensen/p10r.pdf
- Current C12N specification: https://www.jensentone.com/specification-sheet/16
- Current P10R specification: https://www.jensentone.com/specification-sheet/36
- Jensen explanation of IEC-baffle frequency-response plots: https://www.jensentone.com/what-is-frequency-response-chart

See `DRIVER_BASELINE.csv`, `DRIVER_GRAPH_DIGITIZATION.csv`, `SOURCE_MANIFEST.csv`, and `TARGET_DATA_METHOD.md`. The P10R 2011 graph is legacy-only because its T/S data do not match the current P10R specification. The C12N graph is current-compatible for the parameters listed in the current sheet. Neither graph represents a finished cabinet response or a guitar-microphone response.


## Free cabinet geometry references (provisional reproduction dimensions)

- Tube Amp Doctor, Blackface Twin Reverb style 2×12 open-back cabinet: https://www.tubeampdoctor.com/en/cabinet-for-blackface-twin-reverb-style
- Tube Amp Doctor, Tweed Bassman 5F6-A 4×10 cabinet, floating baffle and two-part open back: https://www.tubeampdoctor.com/en/cabinet-for-tweed-bassman-style-5f6a
- Tube Amp Doctor, Bassman 4×10 floating baffle dimensions: https://www.tubeampdoctor.com/en/detail/index/sArticle/746
- Mojotone, narrow-panel Bassman cabinet reference dimensions and speaker complement: https://mojotone.com/blogs/fender-field-guide/fender-narrow-panel-tweed-bassman

See `CABINET_GEOMETRY_BASELINE.csv`. These are reproduction/reference dimensions, not verified original factory drawings, and are not sufficient alone to derive a measured acoustic response.

## Open-source cabinet/baffle modelling references

21. KFilter6, open-source loudspeaker design application (GPL-3.0-or-later): https://github.com/erdies/kfilter6
   - Documents a width-only simple baffle-step estimate and a geometry-aware rectangular-edge diffraction model using baffle width/height and driver-centre coordinates. The published simple midpoint rule is f0 = 115/W[m]. Its current hybrid magnitude blend is a software design/trust choice, not a fundamental acoustic law. Use as an inspectable engineering reference, not as measured guitar-cabinet truth.
22. Juha Backman, **A Model of Open-Baffle Loudspeakers** (1999): https://espacenomeutente.altervista.org/wp-content/uploads/2021/03/A-Model-of-Open-Baffle-Loudspeakers-1999-Juha-Backman.pdf
   - Explains finite open-baffle edge scattering and the low-frequency dipole limit, including approximately 6 dB/octave cancellation behaviour. The paper also discusses limitations of first-order scattering approximations. It does not supply the missing Twin/Bassman geometry.
23. Society of Broadcast Engineers, **Audio Loudspeaker Systems — Baffle Design**: https://sbe.org/handbook/fundamentals/Audio/Audio-Loudspeakers.pdf
   - Explains front/rear opposite-phase radiation and path-difference cancellation in open-rear cabinets. General theory only; not a measured response for either target combo.
24. Tube Amp Doctor, **Blackface Twin Reverb replacement baffle**: https://www.tubeampdoctor.com/en/baffle-for-blackface-twin-reverb-style
   - Reproduction baffle dimensions 24-1/2 × 16-9/16 × 1/2 in (622.3 × 420.7 × 12.7 mm), excluding optional trim strip.


25. Jensen, **current C12N 8 Ω specification sheet**: https://www.jensentone.com/specification-sheet/16
   - Current nominal overall frame diameter 307 mm; use this for conservative frame-fit bounds, not cone diameter.
26. Jensen, **current P10R 8 Ω specification sheet**: https://www.jensentone.com/specification-sheet/36
   - Current nominal overall frame diameter 259 mm; use this for conservative frame-fit bounds, not cone diameter.
27. Teemu Kyttälä, **Solid-State Guitar Amplifiers**, cabinet dimension reference, PDF: https://www.jeanpierrepoulin.com/PDF/transistor.pdf
   - The cabinet-dimension table includes a Fender Bassman '59 4×10 open-back reference with a 568 mm front-width dimension and 597 mm height/depth envelope. Secondary engineering reference only; not an original Fender drawing and does not provide baffle speaker-centre coordinates.
28. Guitar Cabinets Direct, **Narrow Panel Tweed Bassman reproduction cabinet**: https://guitarcabinetsdirect.com/cabinets/tweed-bassman/
   - Describes 3/4 in solid-pine shell, 3/8 in Baltic-birch baffle and 1/4 in back panels. Reproduction construction evidence only; dimensions differ slightly from TAD, so do not combine as one exact cabinet.
29. Guitar Cabinets Direct, **Blackface Twin Reverb reproduction cabinet**: https://guitarcabinetsdirect.com/cabinets/black-twin-reverb/
   - Describes 3/4 in solid-pine shell and Baltic-birch baffle/back panels; reproduction construction evidence only.


30. Celestion, **Cabinet Handbook**, theory section “Open Backed Cabinets”, p. 6: https://celestion.com/wp-content/uploads/2019/10/109.pdf
   - Describes front/rear acoustic cancellation without a baffle/cabinet and the role of open-back cabinet sides in reducing this cancellation. General guitar-cabinet theory; no Twin/Bassman transfer curve.
31. Jensen, **C12N 8 Ω current manufacturer data**: https://www.jensentone.com/vintage-ceramic/c12n
   - Current driver sensitivity 97.7 dB (1 W/1 m), frame diameter 307 mm, and current T/S data.
32. Jensen, **P10R 8 Ω current manufacturer data**: https://www.jensentone.com/vintage-alnico/p10r
   - Current driver sensitivity 94.2 dB (1 W/1 m), frame diameter 259 mm, and current T/S data.
