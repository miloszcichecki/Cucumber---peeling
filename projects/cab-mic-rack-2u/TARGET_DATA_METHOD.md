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

## 11. Geometry evidence update and bounded first-order model — R0.3

A second public-source pass located replacement-baffle dimensions for both profiles:

- **CAB-F1 Twin 2×12:** Tube Amp Doctor lists a 24-1/2 in × 16-9/16 in × 1/2 in replacement baffle (622.3 × 420.7 × 12.7 mm), excluding its optional 1/4 in trim strip. This is reproduction hardware, not an original Fender factory drawing.
- **CAB-F2 Bassman 4×10:** Tube Amp Doctor lists a 22 in × 21 in × 3/8 in floating baffle (558.8 × 533.4 × 9.525 mm), with an additional 1/4 in trip/trim strip noted separately. Again, reproduction dimensions only.

A new `CABINET_GEOMETRY_MODEL.csv` records source-backed dimensions, derived width-only baffle-step midpoints, and explicit OPEN fields. The provisional simple baffle-step midpoint uses the KFilter6 published engineering approximation: `f0 = 115 / W[m]`. This gives 184.8 Hz for the 622.3 mm Twin baffle width and 205.8 Hz for the 533.4 mm Bassman baffle width. These are **not measured transition frequencies**, and the simple width-only shelf is not a model of either complete open-back guitar cabinet. It is retained only as a transparent first-order comparison baseline.

### Acoustic model decomposition (do not collapse these into one guessed EQ)

1. **Driver electromechanical response:** current Jensen T/S and impedance data plus the separate IEC-baffle SPL chart. The P10R chart remains legacy-only pending a current-revision curve.
2. **Finite front-baffle diffraction:** use an inspectable rectangular-edge model with baffle width/height and actual driver-centre coordinates. KFilter6 GPL-3.0-or-later documents both a simple width-only shelf and a complex rectangular edge-diffraction approach. The complex model requires coordinates that are still OPEN. Its current hybrid magnitude blend is a software engineering choice, not a physical law; if reproduced, preserve that status.
3. **Open-back front/rear cancellation:** model as a separate dipole/path-difference contribution. At sufficiently low frequency, an open baffle tends toward a 6 dB/octave cancellation slope, but the effective acoustic path depends on the actual baffle perimeter, driver location, cabinet depth, rear aperture and observation point. The two-piece back description alone does not provide those values. Do not assign a corner frequency from external cabinet dimensions.
4. **Multi-driver array:** calculate the complex pressure sum from individual driver positions and propagation delays, not an arithmetic sum of dB curves. Speaker centre coordinates are OPEN for both cabinets. Do not assume +6 dB, +3 dB or a fixed comb-filter pattern without the geometry, phase and observation point.
5. **Cabinet structural effects:** floating-baffle compliance, panel vibration, joints, grille cloth and damping are not represented by the present rigid-baffle model. Keep these as unmodelled uncertainty, not fabricated correction filters.

### What can be calculated now

- Reproduction baffle dimensions and their uncertainty/provenance.
- Width-only simple baffle-step comparison values (184.8 Hz Twin; 205.8 Hz Bassman).
- Parameterized model equations and sensitivity runs once coordinates/opening geometry are supplied from a dimensioned source or a measured cabinet.

### What remains blocked

- Speaker-centre X/Y coordinates and exact cutout diameters.
- Rear-opening dimensions, split-panel positions and internal clearances.
- Side/top/bottom panel thicknesses and internal dimensions.
- Actual cabinet wood, baffle compliance and damping.
- A valid cabinet-only complex response or phase reference.
- A current-compatible P10R free-air/IEC response chart.

No cabinet-level target curve is approved by this update. No R/C values, filter orders or component tolerances are selected. If geometry cannot be substantiated from free sources, these fields stay OPEN and the design remains a clearly labelled driver-baseline prototype.


## 12. Driver-frame geometry bounds — new concrete result

Current Jensen manufacturer dimensions make it possible to constrain, but not uniquely recover, the speaker-centre coordinates:

- C12N overall frame diameter: **307 mm** (current Jensen sheet).
- P10R overall frame diameter: **259 mm** (current Jensen sheet).

Using the documented reproduction baffle dimensions and requiring the complete circular frames to fit without overlapping:

### CAB-F1 Twin 2×12
For a symmetric side-by-side arrangement on a 622.3 mm-wide baffle:
- horizontal centre spacing must be **307.0 to 315.3 mm**;
- left/right X-centres from the left edge are bounded to **153.5–157.65 mm** and **464.65–468.8 mm** respectively;
- each speaker centre can lie vertically between **153.5 and 267.2 mm** from the top edge; a centred vertical placement would be 210.35 mm, but that is a scenario, not a sourced placement.

This is a tight geometric bound, not a recovered factory layout. The lower spacing bound allows zero frame clearance. Do not select one exact coordinate without a dimensioned baffle drawing or measurement.

### CAB-F2 Bassman 4×10
For a symmetric 2×2 arrangement on a 533.4 × 558.8 mm baffle:
- horizontal centre spacing: **259.0–274.4 mm**;
- vertical centre spacing: **259.0–299.8 mm**;
- left/right X-centres: **129.5–137.2 mm** and **396.2–403.9 mm**;
- top/bottom Y-centres: **129.5–149.9 mm** and **408.9–429.3 mm**.

These intervals are purely geometric fit bounds based on the 259 mm overall frame diameter. They do not prove the actual vintage mounting coordinates, mounting-stud positions, or baffle cut-out diameters. The P10R manufacturer's current drawing and current dimensions should control over generic nominal 10-inch cutout assumptions.

### Consequence for array simulation
The model can now run a defensible *coordinate sweep* over these bounded intervals rather than inventing a single speaker layout. Use complex pressure summation with the selected observation direction and distance. Keep all possible layouts inside the bounds as uncertainty cases. No exact multi-driver comb-filter target is approved until the actual centre coordinates and measurement geometry are known.

A separate free technical reference gives a 1959 Bassman 4×10 cabinet dimensional drawing/table with a 568 mm front-width dimension and 597 mm height/depth envelope, broadly cross-checking the TAD reproduction size class. It does not publish driver-centre coordinates and is not an original Fender factory drawing.


## 13. First quantitative array baseline (ideal broadside, fixed total power)

The current Jensen manufacturer sensitivities give a useful *absolute level reference* for each array, even though they do not establish the cabinet frequency-response shape:

- C12N 8 Ω: 97.7 dB SPL at 1 W / 1 m per driver.
- P10R 8 Ω: 94.2 dB SPL at 1 W / 1 m per driver.

For N identical, equal-phase sources observed on the symmetric broadside axis, with **total electrical input power held at 1 W** and divided equally among drivers, ideal coherent pressure summation gives an array sensitivity increase of `10 log10(N)`:

- CAB-F1, 2×C12N: +3.010 dB, ideal array reference **100.71 dB SPL (1 W total / 1 m)**.
- CAB-F2, 4×P10R: +6.021 dB, ideal array reference **100.22 dB SPL (1 W total / 1 m)**.

The ideal array sensitivity references differ by only **0.49 dB**. This is a useful first normalization result: the two historically different driver arrays have broadly similar ideal on-axis sensitivity per total watt. It is not a measured cabinet sensitivity and does not include baffle, open-back, mutual-coupling, room, thermal or compression effects. If instead each driver were individually driven at 1 W, total system input power would be N watts and the apparent gain would be 6.02 dB (2 drivers) or 12.04 dB (4 drivers); do not confuse that comparison with a 1 W total system sensitivity.

### Critical IEC-baffle correction rule

The Jensen frequency-response charts are already measured with the driver mounted on a standardized IEC baffle. Therefore the width-only KFilter6 simple baffle-step shelf must **not** simply be added to the Jensen chart as though the chart were free-air data. That would double-count at least part of the baffle/directivity transition. A future actual-cabinet correction must be formulated as a ratio/difference between the actual baffle model and the IEC reference baffle model, with compatible phase and observation conditions. The present graph read-offs do not provide complex phase, so a fully complex correction is not yet possible.

### Open-back low-frequency result: what is established

Celestion's freely available Cabinet Handbook (theory section, p. 6) explicitly describes the open-back guitar-cabinet mechanism: without a cabinet, rear radiation cancels some front radiation and reduces bass; the cabinet sides lengthen/alter the path and reduce that cancellation. It states that open-back guitar cabinets do not act like sealed or bass-reflex alignments and should not be modelled as such. This supports a separate finite-path/open-back model stage, but does not publish a transfer function for either target cabinet. We therefore do **not** apply an invented dipole high-pass or assign a low-frequency corner from cabinet depth alone.

### Current characteristic status

- **Mid/high driver signature:** provisional Jensen IEC-baffle graph read-off, with C12N current-compatible and P10R legacy-only.
- **Array level:** ideal broadside fixed-1-W normalization calculated above.
- **Front-baffle correction:** not yet applied; IEC double-counting guard is now explicit.
- **Open-back bass response:** physically identified but quantitatively OPEN for both cabinets.
- **Cabinet resonances and phase:** OPEN.
- **Cabinet-only target curve:** not yet released; no R/C selection authorized.


## 14. First usable filter-shaping envelope (driver-only, not cabinet final)

A 1 kHz-normalized version of all 31 chart read-offs per driver is stored in `DRIVER_NORMALIZED_TARGET_PROVISIONAL.csv`. The reference is the digitized 1 kHz point (100 dB for the C12N chart; 95 dB for the legacy P10R chart). Uncertainty is conservatively propagated as the sum of the read-off uncertainty at each point and at 1 kHz.

Selected points from the provisional curves:

| Frequency | C12N relative to 1 kHz | P10R relative to 1 kHz (legacy) |
|---:|---:|---:|
| 80 Hz | −4 dB | −5 dB |
| 100 Hz | 0 dB | +2 dB |
| 200 Hz | −1 dB | +1 dB |
| 400 Hz | −5 dB | −6 dB |
| 800 Hz | −1 dB | −1 dB |
| 1 kHz | 0 dB | 0 dB |
| 1.25 kHz | +3 dB | +3 dB |
| 2 kHz | +10 dB | +10 dB |
| 2.5 kHz | +8 dB | +11 dB |
| 4 kHz | +8 dB | +12 dB |
| 6.3 kHz | −2 dB | +1 dB |
| 8 kHz | −4 dB | −3 dB |
| 10 kHz | −8 dB | −7 dB |

These are visual read-offs from the published IEC-baffle driver charts, not cabinet measurements. The P10R series is legacy-only and cannot be frozen as the current P10R target. The abrupt point-to-point changes, especially around 1.6–2 kHz, must be smoothed/checked against the original chart before synthesis; do not make a high-Q notch/peak that simply follows raster noise.

### Initial analog filter partition — candidate only

The broad shape suggests four independently adjustable sections per CAB path, to be synthesized after smoothing:

1. **Low-frequency contour:** second-order high-pass / low-shelf region, with the transition to be fitted around the 70–110 Hz region. This is a starting fitting window, not a released cutoff.
2. **Low-mid contour:** broad, low-Q attenuation centered approximately 350–500 Hz; C12N read-off reaches about −5 dB at 400 Hz and P10R legacy about −6 dB.
3. **Upper-mid/presence contour:** broad peaking section in the 2–3 kHz region. The chart read-offs show a large region above the 1 kHz normalization, but its final gain and Q must be reduced/confirmed by chart re-digitization and must not reproduce isolated raster spikes.
4. **High-frequency contour:** second-order roll-off beginning in the approximate 5–8 kHz region, with the exact corner and damping fitted to the smoothed curve.

**Important:** this is the first actual filter architecture proposal, but not a component-value release. The four sections must be implemented independently for CAB-F1 and CAB-F2; no shared filter components or cascaded Twin/Bassman paths. Source/load impedances, maximum signal levels, and the final P10R chart remain unresolved, so selecting R/C now would create false precision. Next synthesis task: smooth these normalized curves (1/3-octave/log-frequency), fit low-order pole/zero sections, then calculate practical E-series R/C values and verify the resulting analog transfer in SPICE under the agreed source/load and both PSU modes.


## 15. P10R current chart source located — digitization pending

A current SICA/Jensen P10R product page now provides the present driver specification set (including Fs 97 Hz, Qts 1.62, Re 6.68 Ω, sensitivity 94.2 dB) and exposes a dedicated **Frequency Response** section. The current Jensen P10R 8 Ω chart endpoint is also publicly listed. The page notes that the approximately 400 Hz notch is typical of the IEC-baffle measurement.

Sources:
- SICA/Jensen P10R current product page: https://sica.it/prodotto/p-10-r/
- Jensen P10R 8 Ω frequency-response chart page: https://www.jensentone.com/frequency-response-chart/36/8
- Jensen current specification sheet: https://www.jensentone.com/specification-sheet/36

This changes the research status: a current-revision chart source has been located, but its plotted trace has **not yet been numerically digitized and checked against the graph image**. Therefore the P10R values in the existing provisional normalized CSV remain explicitly legacy-only and must not be used to set CAB-F2 filter gains or corners. Replace them only after a trace digitization from the current chart is saved with source/date/uncertainty. The old ZJ05051 chart remains useful as a legacy comparison, not as the present P10R response.


## 16. First calculated analog block: driver electromechanical LF pole pair (R0.4)

The current driver Thiele–Small resonance pair can be represented as a second-order high-pass baseline block:

`H(s)=K s^2 / (s^2 + (ω0/Q)s + ω0^2)`, where `ω0=2πFs` and the target `Q=Qts`.

For an equal-component Sallen–Key high-pass stage (`R1=R2=R`, `C1=C2=C`):
- `f0=1/(2πRC)`
- `Q=1/(3-K)`
- `K=1+Rf/Rg`

A first THT-friendly calculation uses C1=C2=100 nF, Rg=10.0 kΩ, and 1% resistors:

| Profile | Fs / Qts | R1=R2 | Rf / Rg | Calculated f0 | Calculated Q |
|---|---:|---:|---:|---:|---:|
| CAB-F1 C12N 8 Ω | 113 Hz / 1.02 | 14.0 kΩ | 10.2 kΩ / 10.0 kΩ | 113.68 Hz | 1.0204 |
| CAB-F2 P10R 8 Ω | 97 Hz / 1.62 | 16.5 kΩ | 13.8 kΩ / 10.0 kΩ | 96.46 Hz | 1.6129 |

The stage passband gains are K=2.02 (+6.11 dB) for C12N and K=2.38 (+7.53 dB) for P10R. Those gains are part of the Sallen–Key Q-setting method and must be included in the complete gain budget; they are not an approved final output level. The values are initial calculated candidates, not a released BOM.

**Source/load test envelope (provisional bench condition only):** drive from a low-impedance buffer (Rs ≤100 Ω) and load the stage with at least 100 kΩ, with ideal interstage buffering. This is a declared simulation condition so the section can be evaluated; it does not freeze the rack's actual input/output impedance. Re-run with realistic op-amp macromodels and both PSU modes before selecting the active device.

### Important boundary: IEC 400 Hz notch is not a CAB EQ instruction

Both Jensen manufacturer-format P10R and C12N sheets describe the notch around 400 Hz as typical of measurement on the IEC baffle. It is therefore a fixture/baffle measurement feature, not evidence that the actual Twin or Bassman cabinet has a fixed 400 Hz attenuation. **Do not implement the earlier proposed 350–500 Hz notch as a fixed CAB filter.** Keep actual cabinet low-mid correction OPEN until a valid actual-baffle versus IEC-reference model or cabinet-only measurement exists.

### Current P10R chart revision resolved at source level

A 2017 Jensen P10R specification sheet hosted by Full Compass reports the current-compatible 8 Ω T/S set (Fs 97 Hz, Qts 1.62, Qms 14.83, Re 6.68 Ω, Vas 27.4 L, sensitivity 94.2 dB) and includes an IEC-baffle frequency-response graph. This supersedes the earlier assumption that only the 2011 legacy sheet was available. The old ZJ05051 data remains a legacy comparison and must not be used as current P10R graph data. The 2017 graph still requires a separate trace digitization before its mid/high response is used to set CAB-F2 filter gains.


## 17. LF candidate tolerance and ideal AC test

The initial candidate values have been checked for independent worst-case passive corners using 1% resistors and 5% film capacitors:

| Profile | f0 nominal | f0 min–max | Q nominal | Q min–max |
|---|---:|---:|---:|---:|
| C12N | 113.68 Hz | 107.19–120.87 Hz | 1.0204 | 0.9998–1.0423 |
| P10R | 96.46 Hz | 90.96–102.56 Hz | 1.6129 | 1.5448–1.6888 |

The ideal-op-amp AC testbench is `CAB_DRIVER_HP_AC_TEST.cir`. It includes two electrically independent Sallen–Key high-pass networks, 100 Ω source resistance and 100 kΩ load. It is intended for import into ngspice-compatible software to verify the transfer shape and gain. It is **not** a real-op-amp or PSU-mode validation, and no PASS is claimed until it is executed and the output inspected.



## 13. P10R current-compatible manufacturer chart located — R0.4

A public Jensen/SICA manufacturer-format P10R 8 Ω sheet dated **30/01/2015** was located at:
https://www.electroharmonix.co.jp/jensen/img/vintage/p/jensen-p10r/jensen-p10r.pdf

This sheet reports the same 8 Ω Thiele–Small values as the current Jensen specification used in DRIVER_BASELINE.csv: Re 6.68 Ω, Fs 97.0 Hz, Qms 14.83, Qts 1.62, Mms 15.2 g, Cms 177 µm/N, Bxl 5.83 Tm, Sd 330.1 cm², Vas 27.4 L and Le 0.54 mH. Its response graph is explicitly identified as the IEC-baffle, 1 W / 1 m response, and its 400 Hz notch is explicitly attributed to IEC-baffle measurement.

This resolves the prior source mismatch: the 2011 chart remains legacy-only, but the 2015 chart is current-compatible with the present 8 Ω P10R T/S baseline. DRIVER_GRAPH_DIGITIZATION.csv and DRIVER_NORMALIZED_TARGET_PROVISIONAL.csv now use the 2015 sheet for CAB-F2. The 2015 values are visual chart read-offs, not raw measurement data; per-point uncertainties remain ±2 to ±4 dB. The narrow ~400 Hz IEC-baffle notch must not be copied as a cabinet feature.

The 2015 chart is a driver-on-IEC-baffle response, not a Bassman 4×10 cabinet response. No open-back, floating-baffle, microphone or room correction is included. CAB-F2 therefore remains a provisional driver baseline pending cabinet modelling.


## 14. Reproduction shell wall construction — R0.5

Two independent reproduction descriptions specify a 3/4-inch solid-pine shell and 1/4-inch Baltic-birch back panels for the Twin and narrow-panel Bassman families. These values have been added to CABINET_GEOMETRY_MODEL.csv as PROVISIONAL_REPRODUCTION inputs. Combining them with the TAD external dimensions and the documented baffle thicknesses gives first-order internal box bounds of 625.9 × 469.9 × 247.95 mm (Twin) and 536.9 × 558.9 × 251.125 mm (Bassman), approximately 72.925 L and 75.356 L geometric box volume.

These are not sealed-box volumes or measured acoustic compliance. Both enclosures are open-back. The split rear-panel dimensions, aperture area, panel placement, braces and effective rear path remain OPEN. The sources are reproduction descriptions, not original Fender factory drawings.
