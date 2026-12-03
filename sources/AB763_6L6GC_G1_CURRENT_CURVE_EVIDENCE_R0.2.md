# AB763 6L6GC forward G1-current source evidence — R0.2

**Date:** 2026-12-03  
**Scope:** exact 6L6GC manufacturer data; forward control-grid current only.  
**Disposition:** a source-backed G1-current characteristic has now been located. The prior R0.1 source audit is superseded on the narrow point that no forward G1-current curve was available.

## Primary source located

**Tung-Sol Electric Inc., Electron Tube Division, 6L6GC TENTATIVE DATA, April 1, 1960, plate #5819.**

- Archived scan: https://archives.doctsf.com/documents/afficher_document.php?num_doc=85526&num_fic=1#page=9
- Mirror: https://frank.pocnet.net/sheets/127/6/6L6GC.pdf#page=9

The manufacturer's page contains an explicit graph titled **GRID #1 CURRENT (Ic1) vs. PLATE VOLTAGE** for the 6L6GC:
- Heater/filament: 6.3 V.
- Screen/grid No. 2: Ec2 = 400 V.
- Plate-voltage axis: 0–1000 V.
- G1-current axis: 0–30 mA.
- Positive control-grid curves: Ec1 = +4, +8, +12, +16 and +20 V.

This is direct forward G1-current evidence for the correct tube type, not a screen-current curve, reverse-leakage limit, 5881 substitute, or generic 6L6-family estimate.

The same scan also contains a separate G1-current-versus-plate-voltage graph at Ec2 = 250 V (plate #5817), with the same positive G1 voltage family and a 0–50 mA vertical scale. The 400 V graph is the closer source condition for the Twin output stage.

## Applicability to the present R0.7 operating point

The existing integrated VIBRATO model reports output-tube plate/screen voltages near 459 V. The Tung-Sol G1-current graph is specified at Ec2 = 400 V, approximately 59 V below that screen-voltage condition. It therefore supplies a valid 400 V screen anchor but does **not** directly validate extrapolation to the current approximately 459 V screen rail.

Do not silently treat 400 V as 459 V, and do not infer a 459 V curve by scaling current linearly. The R0.7 rail/screen operating point and the tube's published maximum screen-voltage rating also require an explicit design-limit review before final output-stage acceptance.

## Model-development requirements

1. Digitize the five positive-G1 current curves versus plate voltage from the original page image, preserving axis calibration and estimated reading uncertainty.
2. Keep G1 current at non-positive G1 voltage separate from the positive-grid forward-conduction curves; do not convert the reverse-leakage specification into forward current.
3. Build a provisional G1-current branch anchored at Ec2 = 400 V. Mark any screen-voltage interpolation/extrapolation toward the R0.7 operating point as unvalidated.
4. Validate the branch against the digitized manufacturer curves at the source's actual 400 V screen condition before integrating it into a canonical full-amplifier derivative.
5. Keep G2 screen current as a separate model branch and measurement channel.
6. Only after independent model validation, rerun the output-stage positive-G1 boundary and overload diagnostics. Do not reuse the previous no-G1-current positive-grid waveforms as physical results.

## Status

**SOURCE FOUND — PASS for existence and identity of the 6L6GC forward G1-current graph.**  
**CURVE DIGITIZATION — OPEN.**  
**G1-current model implementation/validation — OPEN.**  
**Application at approximately 459 V screen — OPEN / OUTSIDE THE 400 V SOURCE CONDITION.**  
**Clipping, output power, THD, blocking and recovery — NOT ACCEPTED.**

The canonical R0.7 tube model and full-amplifier decks remain unchanged.
