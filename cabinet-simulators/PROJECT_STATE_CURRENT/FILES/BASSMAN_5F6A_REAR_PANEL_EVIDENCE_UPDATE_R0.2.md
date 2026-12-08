# BASSMAN 5F6-A REAR-PANEL EVIDENCE UPDATE R0.2

Date: 2026-12-07
Branch: `cab-fender-twin-bassman`
Starting checkpoint: R3.28 (71c9c0673604e09d7c1a59c1aace54b1338e9efe)

## New evidence

A current specialist reproduction cabinet explicitly listed for the Tweed Bassman 5F6A describes:
- external dimensions 59.7 × 57.5 × 26.7 cm;
- solid pine shell and floating 4×10 baffle;
- **“Back wall: two-part open.”**

Source: Tube Amp Doctor, “Cabinet for Tweed Bassman Style 5F6A”, product K-CBM:
https://www.tubeampdoctor.com/en/cabinet-for-tweed-bassman-style-5f6a

This is materially better evidence for the enclosure class than the earlier assumption that the 5F6-A should be modelled as a sealed or bass-reflex box. It is still a reproduction cabinet specification, not a dimensioned Fender factory drawing, so it does not prove the exact dimensions of every original 1958–1960 cabinet.

Fender's own historical account separates the 1952 TV-front 1×15 Bassman, whose closed cabinet had two large round ports, from the later narrow-panel 4×10 lineage culminating in the 5F6-A. The 1952 ports must not be copied into the 5F6-A model:
https://www.fender.com/articles/parts-and-accessories/going-low-the-history-of-the-bassman

## Geometry sanity check

Using TAD reproduction dimensions and an illustrative 19.05 mm (3/4 in) solid-pine shell:
- internal gross envelope before baffle, drivers, chassis and bracing: approximately 536.9 × 558.9 × 228.9 mm;
- gross rectangular volume: approximately 68.7 L.

This is an upper bound only. It is not net acoustic volume. The 75.4 L vented model remains geometrically impossible for this cabinet envelope and is withdrawn from the physical Bassman target.

## Engineering decision

1. Reclassify the Bassman 5F6-A enclosure target as **partially open / two-part open rear**, not sealed and not bass-reflex.
2. Keep the 75.4 L / 80 Hz / QL=7 vented alignment only as a separate exploratory experiment. It is not part of the 5F6-A reference.
3. Do not assign a guessed rear aperture area or an arbitrary Helmholtz tuning.
4. The next LF model must use a rear-radiation / dipole low-frequency envelope parameterized by the actual open-panel dimensions. The two rear openings, cabinet depth, front/rear path difference and speaker array must be represented explicitly.
5. The exact aperture dimensions, panel heights, net volume and driver displacement remain OPEN. TAD's page supplies the two-part-open construction class but not a dimensioned rear drawing.
6. The Jensen P10R driver parameters remain the existing project target; no speaker change is made.

## Circuit consequence

The existing `CAB_FENDER_LOW_FREQUENCY_FILTERS_R0.4.cir` Bassman path implements the withdrawn vented-box response using two MFB high-pass sections. It must not be frozen, released to PCB, or described as a validated Bassman cabinet response. The Bassman LF target must be rebuilt from the partially-open rear geometry first.

## Status

- Rear construction class: **PROVISIONALLY IDENTIFIED — two-part open**, based on specialist 5F6A reproduction specification.
- Exact original factory rear-panel dimensions: **OPEN**.
- Net internal acoustic volume: **OPEN**.
- Bassman physical LF target: **OPEN / NOT FROZEN**.
- Prior 75.4 L vented target: **WITHDRAWN from physical 5F6-A reference**.
- Twin Reverb model: unchanged.
- No PCB/BOM freeze is authorized by this evidence update.
