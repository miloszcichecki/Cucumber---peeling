# CAB-FENDER target-data method — R0.2

**Purpose:** derive defensible, reproducible target curves for the two Fender cabinet simulations using free, publicly accessible data only.

**Hard scope boundary:** this document specifies CAB (speaker + cabinet) only. It does not specify or model microphones, microphone position, microphone distance, proximity effect, polar response, or on/off-axis microphone behavior. Those belong exclusively to the separate MIC subsystem and must not be embedded in a CAB target.

**Cost rule:** no paid IR libraries, paid plugins, trials that require payment details, or purchased reference material will be used. Do not make the project dependent on the Jensen/Overloud commercial libraries or any other paid product.

**Status:** source-based driver baselines identified; cabinet-level target curves remain OPEN until free evidence can be extracted and assessed. No component values are approved.

## 1. CAB profiles and free manufacturer baselines

### CAB-F1 — Twin Reverb 2×12 / Jensen C12N

Use the current official Jensen 8 Ω C12N specification as the controlling driver reference:
- Fs = 113 Hz
- Qts = 1.02
- Re = 6.05 Ω
- Le = 0.90 mH at 1 kHz
- sensitivity = 97.7 dB (1 W / 1 m)
- ferrite/ceramic magnet

The published Jensen frequency-response and impedance plots are free and may be digitized. They describe an individual driver measured on the manufacturer's stated IEC baffle/test arrangement. They are not a measured Twin Reverb 2×12 open-back cabinet response.

Reference: https://www.jensentone.com/specification-sheet/16

### CAB-F2 — Tweed Bassman 5F6-A 4×10 / Jensen P10R

Use the current official Jensen 8 Ω P10R specification as the controlling driver reference:
- Fs = 97 Hz
- Qts = 1.62
- Re = 6.68 Ω
- Le = 0.54 mH at 1 kHz
- sensitivity = 94.2 dB (1 W / 1 m)
- AlNiCo magnet

The published Jensen frequency-response and impedance plots are free and may be digitized. They describe an individual driver under the manufacturer's stated test arrangement, not the complete Bassman 4×10 open-back cabinet.

Reference: https://www.jensentone.com/specification-sheet/36

## 2. Free-data policy and source hierarchy

Use evidence in this order:

1. Current manufacturer datasheets: Thiele-Small parameters, impedance, sensitivity, construction and published frequency-response plots.
2. Free, publicly accessible technical documents that describe the exact historical cabinet, baffle, dimensions, speaker complement and wiring.
3. Free IRs or audio captures only where their license permits the intended analysis and their provenance, processing and signal chain are documented.
4. Free simulation/model outputs as secondary engineering cross-checks, never as measured historical truth.

A free IR containing a microphone and capture chain is not automatically a valid CAB target. Do not feed a complete mic'd IR into the CAB design, because that would duplicate the separate MIC stage. Use such material only if the cabinet contribution can be isolated with a defensible, documented method; otherwise mark it MIC+CAB and exclude it from CAB target extraction.

Do not use a paid Jensen/Overloud library, paid plugin, or paid trial as a required source. Previously identified commercial libraries are excluded from the project's evidence plan.

## 3. Digitizing manufacturer graphs

For each Jensen driver:

1. Download the freely available official specification sheet and preserve the source URL, retrieval date and file checksum in a source manifest.
2. Digitize the magnitude response plot using a graph-digitization tool. Preserve the graph's logarithmic frequency axis and dB scale.
3. Record points densely enough to capture broad resonances and response trends, but do not imply precision finer than the printed graph resolution.
4. Record the digitized values as a CSV with columns for frequency, magnitude, source graph/page, digitization uncertainty and notes.
5. Keep impedance data separate from acoustic magnitude data.
6. Cross-check digitized curve landmarks against the published sensitivity and Thiele-Small values.
7. Mark these curves **DRIVER BASELINE — IEC BAFFLE**, not finished cabinet targets.

The uncertainty band must reflect line thickness, graph resolution, interpolation and ambiguity in reading the printed plot. Do not smooth away real broad response features.

## 4. Building a cabinet-level approximation without paid IRs

The driver plots alone do not uniquely determine the response of an open-back 2×12 or 4×10 array. Cabinet dimensions, baffle geometry, speaker spacing, rear radiation, room boundaries and observation position all matter.

Therefore:

- Keep each manufacturer's individual-driver curve as a separately inspectable baseline.
- Document the known historical cabinet format and speaker count for each profile.
- Do not arithmetically add the SPL curves of two or four drivers to predict the array response.
- Do not invent a frequency-dependent cabinet correction where no free evidence supports it.
- A simple array/geometry model may be developed as an explicitly provisional engineering approximation, with assumptions and uncertainty stated. It must not be labelled a measured cabinet response.
- If no free, license-compatible, cabinet-only response data can be found, retain the cabinet correction as OPEN and proceed only with a clearly named driver-baseline prototype. Do not silently convert that prototype into a final Twin/Bassman cabinet simulation.

Free synthetic cabinet tools may be used for qualitative cross-checks only when their speaker, cabinet, baffle and boundary assumptions are inspectable. If their output includes microphone coloration, it is not a CAB-only target.

## 5. Phase and analog realizability

- Do not infer the complete cabinet's acoustic phase from a magnitude-only manufacturer graph.
- If no free cabinet-only impulse response with a verified time reference exists, use a minimum-phase approximation derived from the approved magnitude target for the electrical filter, and mark spatial/rear-radiation phase as not reproduced.
- Declare source impedance, load impedance, cable capacitance, signal level and normalization before fitting any analog transfer function.
- Evaluate nominal and tolerance-corner responses under the actual declared loading.
- Keep the two CAB-FENDER profiles electrically independent. No shared signal filter components or common response-shaping network.

## 6. MIC separation — explicit exclusion from CAB

The following are not CAB parameters and must not appear in CAB target curves or CAB controls:
- microphone model or microphone frequency response;
- microphone horizontal POSITION;
- microphone distance/proximity effect;
- microphone ON-AXIS/OFF-AXIS or polar response;
- microphone blending.

Those functions are reserved for the independent MIC bank and manipulator cards. In particular, ON-AXIS/OFF-AXIS refers to microphone orientation/response only; it is not a cabinet switch or a CAB operating mode.

## 7. Required deliverables before component selection

For each CAB profile, produce:
- free-source manifest with URLs, access dates, licenses and checksums;
- digitized Jensen driver-response CSV and uncertainty;
- separate impedance/Thiele-Small baseline;
- documented cabinet geometry and speaker-wiring assumptions;
- cabinet-level target curve only to the extent supported by free evidence, otherwise a clearly labelled provisional model and OPEN items;
- declared magnitude normalization, smoothing and phase method;
- source/load impedance and signal-level assumptions;
- candidate analog transfer function and order;
- SPICE nominal and tolerance-corner results.

Only after these deliverables are reviewed may R/C values, active-device count, BOM and PCB placement be frozen.



## 9. First free graph extraction — R0.1 (provisional)

Two freely accessible manufacturer-format graph scans have been inspected visually:

- C12N 8 Ω: Jensen/SICA sheet ZJ06141, dated 20/09/2016, hosted at https://www.electroharmonix.co.jp/jensen/img/vintage/c/jensen-c12n/jensen-c12n.pdf. The graph is explicitly labelled frequency response on IEC baffle (DIN 45575), 1 W, 1 m; the 400 Hz notch is explicitly attributed to the IEC-baffle measurement.
- P10R 8 Ω: Jensen sheet ZJ05051, dated 25/03/2011, hosted at https://media.tubetown.net/info/datenblaetter/jensen/p10r.pdf. The graph is explicitly labelled frequency response on IEC baffle (DIN 45575), 1 W, 1 m, free-air impedance.

The initial CSV points are **visual read-offs from the published raster charts**, not precision digitization from original measurement data. Values are rounded to whole dB and assigned conservative reading uncertainty. They are suitable for identifying broad response shape and planning further work, not for freezing a final analog transfer function.

**Critical P10R revision mismatch:** the 2011 graph sheet reports Qts 1.50, Qms 23.55, Vas 31.6 L, Re 6.70 Ω and sensitivity 95.0 dB. The current Jensen 8 Ω P10R specification reports Qts 1.62, Qms 14.83, Vas 27.4 L, Re 6.68 Ω and sensitivity 94.2 dB. Do not treat the old graph and current T/S data as one internally consistent specimen. The old graph remains a legacy visual reference only until a current-revision free response chart is obtained or Jensen confirms the chart revision.

**C12N revision check:** the 2016 C12N 8 Ω sheet agrees with the current Jensen values relevant here (Re 6.05 Ω, Fs 113 Hz, Qts 1.02, Vas 22.6 L, Le 0.90 mH, sensitivity 97.7 dB). It is therefore a usable current-compatible driver-curve baseline, with the limitations of graph read-off and IEC-baffle measurement.

The plotted SPL curve is the loudspeaker's measured acoustic output on the stated IEC baffle at 1 W / 1 m. The measurement necessarily uses calibrated acoustic instrumentation; this is not the frequency response of a guitar microphone and must not be interpreted as a mic voicing curve. No guitar microphone model, polar response, placement, distance or proximity correction is included in the CSV.

Files:
- DRIVER_BASELINE.csv — current manufacturer T/S and sensitivity data, separate from plotted curve read-offs.
- DRIVER_GRAPH_DIGITIZATION.csv — provisional graph points with source revision and uncertainty.
- SOURCE_MANIFEST.csv — provenance and use limitations.

No cabinet-size or open-back enclosure correction has been extracted yet. These driver curves are not final CAB-F1 / CAB-F2 cabinet targets.



## 10. Free cabinet geometry evidence — provisional only

Free public cabinet references provide enough information to define a first geometry envelope, but not a fully dimensioned acoustic model:

- Twin Reverb blackface 2×12: Tube Amp Doctor's reproduction cabinet specification gives approximately 508 × 664 × 267 mm (H × W × D), a 2×12 baffle and two-piece open back. These are reproduction dimensions, not a verified original Fender factory drawing.
- Tweed Bassman 5F6-A 4×10: Tube Amp Doctor's reproduction cabinet specification gives approximately 597 × 575 × 267 mm (H × W × D), a floating 4×10 baffle and two-piece open back. Its separate baffle listing gives 558.8 × 533.4 × 9.525 mm. These are reproduction dimensions, not a verified original Fender factory drawing.
- Mojotone's public narrow-panel Bassman field guide independently lists a 4×10 cabinet envelope of 23 × 22.5 × 10.5 inches and P10R/P10Q speaker family, supporting the general size class but not replacing the TAD geometry record.

The geometry CSV records these as **PROVISIONAL_GEOMETRY**. It does not claim exact internal volume, panel dimensions, back-opening area, speaker center coordinates, baffle compliance or wood properties. Those remain OPEN. Do not calculate a cabinet transfer correction from external dimensions alone.

References:
- Twin cabinet: https://www.tubeampdoctor.com/en/cabinet-for-blackface-twin-reverb-style
- Bassman cabinet: https://www.tubeampdoctor.com/en/cabinet-for-tweed-bassman-style-5f6a
- Bassman floating baffle: https://www.tubeampdoctor.com/en/detail/index/sArticle/746
- Bassman cross-check: https://mojotone.com/blogs/fender-field-guide/fender-narrow-panel-tweed-bassman

## 11. Free references

- Jensen C12N current specification: https://www.jensentone.com/specification-sheet/16
- Jensen P10R current specification: https://www.jensentone.com/specification-sheet/36
- Jensen C12N product page and published response chart: https://www.jensentone.com/vintage-ceramic/c12n
- Jensen P10R product page and published response chart: https://www.jensentone.com/vintage-alnico/p10r
- Free C12N 2×12 capture listing (license restricts use to personal music use; not approved as a source for derived commercial products): https://amalgamcaptures.com/free-captures/
- Free Bass Cab Builder / generated IRs (synthetic model; not a Jensen P10R measurement): https://darwinscat.com/pl/felitronics/bass-cab-builder
- Free bass cabinet IR collection, CC BY 4.0, generated by a mathematical model rather than physical measurement: https://darwinscat.com/felitronics/ir/bass-cab-free-irs

**Licensing rule:** verify the exact license for every downloaded file before analysis or redistribution. Do not place third-party IR WAV files in the public repository unless the license explicitly permits it. Public repo may contain source manifests, our own digitized measurement tables where permitted, scripts and design notes.
