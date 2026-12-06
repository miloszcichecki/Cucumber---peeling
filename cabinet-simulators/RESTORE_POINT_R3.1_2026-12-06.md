# RESTORE POINT R3.1 — TLE2074 Figure 72 pin mapping sourced; model coefficient discrepancy isolated

Date: 2026-12-06
Branch: cab-fender-twin-bassman
Base checkpoint: RESTORE_POINT_R3.0_2026-12-06.md
Branch HEAD before this checkpoint: de35401c5b50742645e73ea7224f4f7de56957ae
Clarification CI run: 47710175397 — SUCCESS
https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47710175397

## New source finding
TI TLE207x datasheet Figure 72 explicitly maps the five-pin Boyle subcircuit:
- pin 1 = IN+
- pin 2 = IN-
- pin 3 = VCC+
- pin 4 = VCC-
- pin 5 = OUT

Source: TI datasheet Figure 72, mirrored PDF of Rev. C and TI's published TLE207x family documentation:
https://www.ti.com/lit/ds/symlink/tle2071a-q1.pdf
The Figure 72 visual/text explicitly labels IN− as pin 2, IN+ as pin 1, OUT as pin 5, and supply pins 3/4. The earlier conclusion that pin order was unresolved is now superseded by this source-backed mapping. The old coefficient/polarity matrix did not establish the mapping; it is not the basis for this conclusion.

## Critical coefficient discrepancy — do not hide it
- TI Figure 72 printed listing in the Rev. C source shows FB polynomial coefficient 5.607E-6.
- Existing ngspice 45.2 smoke test found that this literal transcription gives |H|≈0.0003339 at 1 kHz, not unity.
- The adjusted 5.607E6 variant gives |H|≈0.9999855 and passed the simple follower smoke test.
- This is a material source/model discrepancy. E6 is currently only an empirically adjusted ngspice compatibility transcription; it is NOT verified against TI's downloadable SLOJ114.ZIP and must not be described as the official TI model.
- Added `TLE2074_TI_FIG72_LITERAL_R0.1.lib` to preserve the literal Figure 72 transcription unchanged.
- Updated header of `TLE2074_LEGACY_BOYLE_SINGLE_CHANNEL_R0.1.lib` to identify its E6 coefficient as an adjustment and document the pin order.
- Neither model is accepted as production-grade until checked against the actual SLOJ114 archive or independent TI-confirmed source.

## Existing engineering baseline retained
- Ideal PEQ deck R0.3 remains unchanged and is still ideal-VCVS only.
- 20 active amplifier channels remain required: Twin 10, Bassman 10.
- Candidate remains TLE2074IN PDIP-14, subject to complete validation.
- No buffers, selector, microphone model, or additional cabinet families are in scope.
- Twin: open/semi-open 2×12 C12N. Bassman: 4×10 P10R enclosure model. Both independent modules share the first physical card and ±12 V rails.

## Next technical gate
1. Retrieve/inspect TI SLOJ114.ZIP through an accessible official route or independently verify its model text.
2. Resolve why the datasheet literal coefficient fails the ngspice follower test before using the compatibility model in cabinet circuits.
3. Build real-op-amp stage tests only after this model gate is resolved: loaded AC gain/phase, noise, output swing, overload recovery, transient, capacitive load and supply interaction.
4. Keep ideal R0.3 unchanged. No claim of completed cabinet hardware or production BOM.

Status: Figure 72 external pin mapping confirmed; coefficient/model-source conflict explicitly isolated; no complete real-opamp cabinet validation yet.
