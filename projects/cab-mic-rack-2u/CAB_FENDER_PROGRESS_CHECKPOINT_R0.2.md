# CAB-FENDER engineering checkpoint R0.2

**Checkpoint date:** 2026-12-06  
**Scope:** only two independent cabinet simulations on CAB-FENDER:
- CAB-F1 — Blackface Fender Twin Reverb 2×12, Jensen C12N 8 Ω drivers.
- CAB-F2 — Tweed Fender Bassman 5F6-A 4×10, Jensen P10R 8 Ω drivers.

No Marshall, other cabinet family, or microphone model/position/axis function is part of this card's work.

## Work completed in this checkpoint

1. Corrected CAB-F2's driver-curve provenance. The 2015-01-30 P10R 8 Ω manufacturer chart matches the current 8 Ω T/S baseline; the 2011 chart is now legacy-only and excluded from the target.
2. Rebuilt P10R's provisional visual-read-off curve with ±2–4 dB uncertainty and preserved the Jensen IEC-baffle 400 Hz notch warning.
3. Added a reproducible first-order cabinet target model with a differential baffle-step approximation and a bounded open-back LF dipole scenario. The model is explicitly provisional, not measured cabinet truth.
4. Added reproduction shell wall and back-panel thickness references and calculated internal geometric box estimates:
   - Twin: 625.9 × 469.9 × 247.95 mm; 72.925 L geometric volume.
   - Bassman: 536.9 × 558.9 × 251.125 mm; 75.356 L geometric volume.
   These are not sealed-box acoustic volumes.
5. Fitted separate broad magnitude targets for the Twin and Bassman and recorded fit-boundary warnings for HP1 and presence gain.
6. Mapped HP1/HP2/LP4 sections to rounded RC candidates.
7. Added ngspice 45.2 ideal-op-amp AC tests for both the original isolated LF candidate and the rounded HP1/HP2/LP4 candidate chain.

## Test evidence

Workflow: https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47697242423

**PASS scope:** deterministic target CSV regeneration; previous isolated LF deck; rounded HP1/HP2/LP4 RC candidate deck.

Rounded candidate results:
- Twin: +14.935 dB at 1 kHz, −26.240 dB at 20 Hz, −15.389 dB at 20 kHz.
- Bassman: +15.067 dB at 1 kHz, −27.026 dB at 20 Hz, −20.267 dB at 20 kHz.

This is a section-level ideal-op-amp AC PASS only. It is not a full CAB-F1/CAB-F2 simulation PASS.

## Current engineering blockers

- The broad low-mid and presence contour networks have not yet been synthesized as loaded RC circuits.
- The fitted HP1 and presence parameters reached optimization bounds and need a wider sensitivity fit.
- Sallen-Key HP2/LP4 candidates have about 15 dB combined passband gain before final gain allocation. Input/output level contract and internal headroom must be solved.
- No actual op-amp macromodel has been validated for both +12 V single-supply and ±12 V operation.
- No component tolerance-corner AC/phase analysis of the complete cascade has been run.
- Rear-opening panel dimensions/positions, exact speaker centres, baffle flex and measured cabinet-only phase remain OPEN.
- No complete schematic, production BOM, PCB layout, prototype measurements or release approval exists.

## Next mandatory work sequence

1. Widen/re-fit HP1 and presence bounds and report uncertainty.
2. Synthesize the low-mid and presence contour circuits with explicit source/load loading.
3. Re-optimize the complete loaded cascade for each profile independently; include gain scaling and headroom.
4. Select an actual op-amp topology/device and run macromodel tests in both supply modes.
5. Run nominal and 1% R / 5% C corners for both complete branches, including phase/stability and maximum signal level.
6. Complete the two independent schematics, BOMs and the shared 60 × 90 mm THT-first PCB only after those tests pass.

**Release state:** NOT COMPLETE. No final component values are approved. Preserve all earlier source data and test results; do not treat this checkpoint as permission to fabricate the card.
