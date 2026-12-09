# LS-Cab R1.1 — source schematic audit gate

Date: 2026-12-09

## Source re-opened
The original user-supplied `LS-Cab Build Doc (EN).pdf`, page 2, has now been re-read as an image, including the complete schematic and BOM. The PDF is the source of truth; the current branch does not contain a copy of that PDF.

## What is confirmed from the BOM
- 3 × TL072 DIP-8 (six amplifier sections).
- One 500 kΩ 3362P trimmer.
- Resistor values/quantities exactly as listed in the PDF, metal-film 1/4 W.
- Capacitor values, dielectric families, voltage ratings and quantities exactly as listed.
- User-approved resistor tolerance for modelling: ±1%. This is a modelling assumption; PDF itself does not state a tolerance.
- Capacitor tolerance grades are not specified by the PDF.

## R1.0 must not be treated as a validated schematic transcription
The R1.0 deck has the right general component inventory, but its node names were assigned by a hand interpretation and have not passed a pin-by-pin audit against the actual drawing. It also fixes the 500 kΩ trimmer at an arbitrary 50% position. The PDF's adjustment procedure says to start fully clockwise and turn counter-clockwise until the desired output level is reached without audible distortion; it does not specify 50% as the measurement condition.

Therefore:
- The R1.0 AC table is a result of that provisional deck only.
- It is not a verified LS-Cab response.
- Do not use the apparent mismatch to accuse the published graph of being false.
- Do not use R1.0 for any design decisions or as a validated reference.

## Exact next calculation sequence
1. Transcribe the six TL072 sections from the source image, checking every physical pin (1–8) and every junction dot/crossing. Preserve the actual three dual packages (U1A/U1B, U2A/U2B, U3A/U3B) in the netlist for auditability.
2. Check the transcribed netlist component inventory against the PDF BOM automatically: resistor and capacitor value/count totals must match exactly; no extra or missing parts.
3. Run DC operating point at 9 V and 12 V using the TI TL072 macromodel. Record every op-amp input/output DC voltage and flag common-mode/output-swing violations. The model's own supply-domain limits must be documented.
4. Only after steps 1–3 pass, run nominal AC response.
5. Sweep the trimmer over its physical travel, not just 50%, and compare shape separately from absolute gain.
6. Run resistor Monte Carlo/corners at ±1%; keep capacitor tolerances nominal until a source part/grade is identified, then optionally add labelled sensitivity scenarios.
7. Compare digitized PDF plot to the calculated curves and report numerical residuals. Do not optimize values away from the BOM.

## Current gate status
- BOM inventory: can be checked.
- Topology audit: NOT PASSED.
- DC operating point: NOT YET VALIDATED.
- AC response: NOT ACCEPTED as a circuit result.
- 1% resistor tolerance sweep: NOT RUN.
