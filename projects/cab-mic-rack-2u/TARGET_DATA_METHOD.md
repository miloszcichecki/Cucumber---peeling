# CAB-FENDER target-data method — R0.1

**Purpose:** establish reproducible analog target curves for the two Fender cabinet simulations without access to original physical cabinets.

**Status:** methodology defined; IR files not yet imported or analyzed; no response target or component values are approved.

## 1. Evidence sources and confidence

### CAB-F1 — Twin Reverb 2×12 / Jensen C12N

- Current Jensen 8 Ω C12N data: Fs 113 Hz, Qts 1.02, Re 6.05 Ω, Le 0.90 mH at 1 kHz, sensitivity 97.7 dB (1 W/1 m). Use the current Jensen specification sheet as the controlling driver reference.
- The official Jensen/Overloud C12N IR library includes 1×12 open-back, 2×12 open-back and 2×12 closed-back captures; 1728 IRs in total, original and remastered versions. Capture metadata lists 18 microphones, four horizontal positions and two distances.
- The library product page contains an internal wording inconsistency calling the C12N AlNiCo in one descriptive sentence, while its title and Jensen specification identify the C12N as a ceramic/ferrite speaker. The manufacturer specification sheet controls material and driver data.
- The 2×12 open-back set is the closest cabinet-size reference for the Twin target. The 1×12 open-back set is the comparative baseline.

### CAB-F2 — Tweed Bassman 5F6-A 4×10 / Jensen P10R

- Current Jensen 8 Ω P10R data: Fs 97 Hz, Qts 1.62, Re 6.68 Ω, Le 0.54 mH at 1 kHz, sensitivity 94.2 dB (1 W/1 m).
- The official Jensen/Overloud P10R IR library includes 1×10, 2×10 and 4×10 open-back captures; 864 IRs. Capture metadata lists 18 microphones, four horizontal positions, two distances and two angulations.
- The 4×10 open-back set is the closest cabinet-size reference for the Bassman target. The 1×10 open-back set is the comparative baseline.

### Cross-check sources

- Fender's current Tone Master '59 Bassman confirms four 10-inch Jensen P10R drivers and offers factory IRs with microphone options. This is a modern product/capture chain, not proof of an original 1959 cabinet's exact response.
- Tone Factor's 1965 Twin Reverb C12N 2×12 pack is a secondary cross-check with named microphones and multiple speaker positions. Treat its IRs as mic-plus-cab captures.
- Fender Tone Master Twin IR material uses N-12K speakers, not C12N; it is not the primary CAB-F1 target.

## 2. Required capture selection

For each library, use only the original/unremastered, unenhanced, unprocessed IR captures for the baseline.

Hold constant across comparisons:
- exact microphone model;
- microphone horizontal position (cap, cap edge, cone, cone edge);
- distance;
- angle, where the library provides angle variants;
- sample rate, IR length, polarity and processing state.

Do not compare different microphones or different positions when calculating cabinet-size correction. Exclude remastered, enhanced, top-boost, EQ'd or blended captures from the baseline.

## 3. Deriving relative cabinet-size correction

For each matched microphone/position/distance capture pair:

- CAB-F1: compare C12N 2×12 open-back against C12N 1×12 open-back.
- CAB-F2: compare P10R 4×10 open-back against P10R 1×10 open-back.

After importing the WAV files:
1. Preserve original files and record their exact filenames, metadata, licensing and checksum.
2. Remove only leading silence consistently; do not time-align by ear or independently shift captures to maximize a preferred result.
3. Apply the same window, FFT size and frequency resolution to both members of each pair.
4. Calculate smoothed magnitude spectra and the frequency-dependent difference:
   `DeltaCab(f) = 20 log10(|H_multi(f)|) - 20 log10(|H_single(f)|)`.
5. Normalize each pair at a declared reference band/frequency, initially 1 kHz unless capture noise or a known artifact makes that unsuitable.
6. Repeat for multiple microphones and positions; use a robust median and retain the spread as an uncertainty band.
7. Reject capture pairs with clipping, unexplained processing, excessive noise, incompatible timing or inconsistent metadata.

This ratio largely cancels the shared microphone and capture-chain response. It is a relative cabinet-size correction, not an absolute anechoic cabinet measurement.

Combine the relative correction with the separate Jensen driver baseline only as a documented engineering approximation. Do not sum individual speaker SPL curves arithmetically to predict the array.

## 4. Phase and analog realizability

- Use complex phase ratios only if the two IRs have a verified common time origin and consistent phase reference.
- If timing/phase reference is not proven, use the magnitude target and derive a minimum-phase approximation for the analog filter design.
- Mark acoustic spatial phase, rear radiation and room reflections as not reproduced.
- The analog network must meet its declared loaded magnitude response and remain stable with real source/load impedances. Do not try to force a non-minimum-phase spatial cancellation into a low-order analog filter.

## 5. Separate MIC voicing and manipulator controls

The Cab target must not include the full microphone response if a separate MIC bank will be applied later.

- For microphone voicing, compare different microphones on the same cabinet, same speaker position, same distance/angle and same processing state. Cross-check with each microphone manufacturer's frequency-response data.
- For POSITION, compare cap, cap-edge, cone and cone-edge captures using the same microphone and distance. Fit a smooth control law between anchor responses; do not invent additional measurement points.
- For ON-AXIS/OFF-AXIS, use documented angular IR pairs and microphone polar/off-axis data. The C12N library documents two distances but does not document two angles; therefore it cannot independently validate the axis switch. The P10R library documents two angulations.
- Keep microphone distance/proximity effects separate from horizontal POSITION. The POSITION control must not silently combine both.
- If a specific mic's off-axis data are unavailable, label that mic's axis behavior provisional rather than copying another mic's polar response.

## 6. Engineering deliverables before component selection

For each CAB profile, produce:
- selected IR source manifest and checksums;
- raw and processed frequency-response data;
- median target magnitude curve and uncertainty band;
- phase target or documented minimum-phase approximation;
- normalization, smoothing, windowing and time-origin decisions;
- source/load impedance and signal-level assumptions;
- candidate analog transfer function and order;
- SPICE nominal and tolerance-corner results.

Only after these deliverables are reviewed may R/C values, active-device count, BOM and PCB placement be frozen.

## 7. References

- Jensen C12N current specification: https://www.jensentone.com/specification-sheet/16
- Jensen C12N IR library: https://www.ilio.com/jensen-vintage-ceramic-c12n-supercabinet-ir-library
- Jensen P10R current specification: https://www.jensentone.com/specification-sheet/36
- Jensen P10R IR library: https://www.ilio.com/jensen-p10r-supercabinet-ir-library
- Fender Tone Master '59 Bassman: https://www.fender.com/products/tone-master-59-bassman
- Fender Tone Master Twin Reverb IR update: https://support.fender.com/hc/en-us/articles/42521979921051-Fender-Tone-Master-Twin-Reverb-Firmware-and-IR-Manager-App-Update
- Tone Factor 1965 Twin Reverb C12N 2×12 IR pack: https://www.tonefactor.co/product-page/65-twin-reverb-c12n-2x12-xr-ir-pack

**Licensing note:** the Jensen/Overloud libraries are commercial products and require TH-U Premium or SuperCabinet. Use files only under the purchased license. Do not redistribute source IRs or place licensed WAV files in the public repository. Commit only our derived measurement tables, source manifest, scripts and design notes where permitted.
