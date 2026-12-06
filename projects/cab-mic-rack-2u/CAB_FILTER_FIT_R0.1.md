# CAB-FENDER analog target fit R0.1

**Profiles:** CAB-F1 Twin Reverb 2×12 C12N; CAB-F2 Tweed Bassman 5F6-A 4×10 P10R only.

## Fit method

The target input is CABINET_TARGET_PROVISIONAL.csv, generated from the current-compatible Jensen driver curves, a differential baffle-step approximation and a bounded first-order open-back LF scenario. The 400 Hz chart point is excluded from fitting because Jensen/SICA explicitly identifies that notch as typical of the IEC-baffle measurement. The fit is to a broad smoothed magnitude envelope; narrow cone-breakup peaks/dips are not treated as exact filter poles.

The fitted magnitude model is:

`H(s) = HP2(s) × HP1(s) × Bell_low(s) × Bell_presence(s) × LP4(s)`

where:
- HP2 is a second-order high-pass section;
- HP1 is a first-order low-frequency asymptote;
- Bell_low is a broad low-mid attenuation contour;
- Bell_presence is a broad presence peak;
- LP4 is a fourth-order Butterworth low-pass composite, represented by two second-order sections with Q = 0.5412 and 1.3065.

The resulting equivalent section parameters are in CAB_FILTER_FIT_R0.1.csv.

## Fitted values

| Parameter | Twin C12N | Bassman P10R |
|---|---:|---:|
| HP2 f0 | 112.97 Hz | 119.60 Hz |
| HP2 Q | 1.301 | 1.363 |
| HP1 fc | 70 Hz* | 70 Hz* |
| Low-mid bell | −0.98 dB @ 350 Hz | −3.87 dB @ 350 Hz |
| Presence bell | +12.0 dB @ 2.591 kHz | +12.0 dB @ 3.212 kHz |
| LP4 fc | 8.282 kHz | 7.245 kHz |
| Weighted RMS fit error | 0.70 dB | 0.66 dB |

* The HP1 optimization reached the 70 Hz upper bound. This is a fit-boundary warning, not a confirmed physical corner. The LF section must be re-fit with a wider range and corner sensitivity sweep before component selection.

The presence gain also reached the +12 dB fit bound for both profiles. Do not treat +12 dB as a locked physical response; widen the search and reassess with a higher-resolution digitization. The Bassman low-mid Q reached its lower bound (0.25), indicating a very broad contour rather than a narrow notch.

The reported fit errors are mathematical fit metrics against visually digitized and provisional targets. They do not measure agreement with an actual vintage cabinet. The source curve uncertainty (±2–4 dB) is larger than the RMS fitting error, so the latter must not be interpreted as physical accuracy.

## Circuit architecture candidate

A practical topology candidate for each electrically independent branch is:
1. Passive input HP1 / LF shaping with defined source and load impedance.
2. One active second-order HP2 section.
3. Passive or buffered broad low-mid and presence contour sections.
4. Two active second-order low-pass sections (LP4).
5. Dedicated output buffer/driver and output isolation.

The topology is a candidate, not a schematic. A quad op amp per profile is a plausible allocation if HP2, the two LP sections and the output driver each consume one amplifier channel; passive contours must be designed with loading and interaction included. Do not copy component values from the earlier isolated Sallen-Key resonance test. In particular, its Q and passband gain are not the fitted complete-target values.

## Critical gain/headroom issue

The complete target is normalized to 1 kHz. The filter sections' passband gains, peaking gains and overall level must be allocated so no internal stage clips at the declared maximum input. The source/load and maximum signal-level contract is not frozen. A final gain budget and real op-amp selection are still blocked.

## Next gate

- Widen HP1 and presence-peak fit bounds and report parameter uncertainty.
- Synthesize actual RC values for the HP2 and LP4 sections, with one topology and component set per branch.
- Derive passive broad contour sections and solve loaded interaction (do not multiply ideal independent curves blindly).
- Create one combined SPICE deck for both independent CAB branches with actual device macromodels and both supply modes.
- Run nominal and 1% R / 5% C corners, loaded AC response, phase, stability, headroom and noise.
- Keep exact cabinet rear-opening/driver-centre coordinates, baffle flex and measured cabinet-only phase OPEN. These are not inferred by this fit.
