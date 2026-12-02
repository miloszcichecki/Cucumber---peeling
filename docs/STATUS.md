# Scope correction — 2026-12-02

**Current governing scope:** the complete original Fender Twin Reverb AB763 factory reference, including both Normal and Vibrato channels, complete spring reverb/tank interface, tremolo/optical modulation, original PSU, shared tube stages, PI, four 6L6GC output stage, OT, global NFB and frequency-dependent factory speaker/cabinet load.

This supersedes all earlier status bullets and next-action items below that describe a Vibrato-only/dry-only reference or list Normal, reverb or tremolo as exclusions. Those records remain historical evidence of the earlier, now superseded scope and must not be used as current acceptance criteria.

**Current repository checkpoint:** `1cdac69e4e03c5fac57ab37feeb6dc2cd6c09a50` on `main`. The complete-reference scope is documented in `docs/FULL_FACTORY_REFERENCE_SCOPE_DECISION_R0.1.md`, `docs/PROJECT_BRIEF.md`, `docs/DECISIONS.md` and the root README.

**Current engineering state:** scope/documentation corrected; circuit transcription and complete connected netlist are NOT COMPLETE; full-reference SPICE validation is NOT RUN. The existing first-pass Vibrato dry-path, shared-node and PI/output worksheets are partial source-tracing artifacts only, not a complete factory reference.

**Immediate work order:**
1. Reconcile all existing maps/registers with the complete scope and mark prior dry-only documents as partial/historical.
2. Trace the Normal channel and both input systems pin-to-pin from factory C-FD schematic/layout.
3. Trace full reverb send/driver/TR4/tank/recovery/return/mix circuit and all interactions with V4 and shared cathode node [E].
4. Trace complete tremolo oscillator, roach/LDR, intensity control and signal-path loading.
5. Complete exact socket pin-to-net transcription for all tube stages, power stage, heaters, fixed bias, transformers, grounding and switching.
6. Establish factory speaker model/configuration from primary/credible sources; build frequency-dependent driver/cabinet model and keep 4-ohm resistor only as a diagnostic fixture.
7. Assemble complete connected netlist, validate model provenance, then run DC/AC/transient/NFB/load and tolerance test matrix.

---

# Project status

**Last updated:** 2026-12-02  
**Status snapshot origin:** `4514232ec87697a58f158e2b471433aba8533971` (subsequent commits add register links and metadata)

## Current verified state

- [x] New public repository created and write access verified.
- [x] Project scope, decisions and validation protocol committed.
- [x] Legacy tube-head branch inspected; useful source-derived work and explicit validation blockers identified.
- [x] Primary Fender C-FD AB763 schematic/layout and '65 Twin manual registered as governing sources.
- [x] First-pass factory-source block/node map recorded, including known shared-node and omitted-effects interactions.
- [x] Initial component transcription register created with explicit confidence/status and unresolved endpoints.
- [x] Factory C-FD schematic visually reviewed: two 70 µF / 350 V series reservoir sections with two 220 kΩ / 1 W balancing resistors; three downstream 20 µF / 525 V sections at B/C/D; six silicon rectifier diodes in two three-diode strings. Earlier three-70-µF OCR reading corrected.
- [x] Generic physical basing and provisional Twin socket/stage cross-reference recorded for V1–V10; the first-pass V1/V2 nomenclature mismatch has been corrected: V1 remains Normal and V2 is Vibrato; the dry mix-driver is V4B. Stage-to-pin electrode net endpoints and PI/output-pair assignments remain OPEN.
- [x] Shared cathode nodes [A]/[E] analysis note added: documents the 2.0 V factory anchor, 2.439 mA combined-current arithmetic, naive-deletion risk and scope-preserving companion-triode test variants. No variant is yet approved or validated.
- [x] Corrected the Vibrato preamp tube identifiers to V2A/V2B (V1 remains Normal) and the dry mix-driver to V4B; corrected the component register and shared-node analysis accordingly.
- [x] Expanded the Vibrato input register to both HIGH/LOW jacks and both 68 kΩ input paths; recorded the Input 1 1 MΩ jack-side leak and normalled-contact loading behaviour as cross-checked, with physical jack lug numbers still OPEN.
- [x] Recorded functional TMB/Volume control roles: treble wiper is stack output, bass control is a variable inter-cap resistor, middle control varies the lower stack return, Volume wiper feeds V2B, and Bright cap bridges Volume top/wiper. Physical pot lug numbering and exact factory junctions remain OPEN.
- [x] Added the previously omitted V4B grid's 470 kΩ reverb-return feed to the component register and dry-path map; it is distinct from the 500 pF reverb-send branch. Dry-only loading consequences remain OPEN.
- [x] Added `AB763_PI_OUTPUT_PIN_TRACE_WORKSHEET_R0.1.md`: cross-checks V6 driven/feedback PI functions, 82 kΩ/100 kΩ plate-load roles, coupling/NFB topology and four 6L6 phase-bus loading. Physical V6 pin assignment, V7–V10 primary pairing and exact factory endpoints remain OPEN.
- [x] Legacy deck R1.8I identified as out-of-scope for direct reuse because it includes reverb and optical-tremolo circuitry.
- [ ] Pin-to-pin transcription of the complete in-scope tube reference reviewed and frozen.
- [ ] All shared-node loading consequences of excluding Normal/reverb/tremolo resolved.
- [ ] Scope-correct complete connected tube-reference netlist assembled.
- [ ] Model validity and provenance approved for every included tube, diode and transformer element.
- [ ] DC operating point validated for the complete circuit.
- [ ] AC response validated.
- [ ] Transient/nonlinear behaviour validated.
- [ ] Output transformer and 4-ohm load model validated to stated fidelity.
- [ ] NFB loop polarity, gain/phase margins and stability validated.
- [ ] Tolerance/sensitivity study completed.
- [ ] Tube reference frozen.
- [ ] Any solid-state block substitutions started.

## Important engineering findings from legacy audit

1. The old branch contains meaningful AB763 source studies, block decks and a complete-ish integration deck, but the latest R1.8I deck is not the agreed project reference: it includes reverb driver/recovery/mix and the live optical tremolo/roach-LDR chain.
2. The latest R1.8K checkpoint records unresolved NFB stability. Its historical R1.8f direct open-loop test failed a 10 Hz polarity gate; R1.8g showed multiple -180-degree crossings and negative gain-margin candidates for both transformer orientations. The R1.8c Middlebrook fixture remained open.
3. The R1.8b output-stage result was only a small-signal integration smoke test: approximately 0.512 mW into 4 ohms, not rated output power or clipping qualification.
4. The old 6L6GC model is a CC0 Koren-form fit to one RCA Class-A1 anchor point, but has no grid-current or heater model. It is not automatically qualified for high-drive Twin operation.
5. The old Hammond 1750W / 125A29A replacement-equivalent OT model is linear and does not establish equivalence to an original Fender transformer. The Hammond 290FEX supply model is also a replacement implementation, not the factory TR1 model.
6. The original factory Vibrato second-stage cathode node [A] is shared with the Normal-channel second stage; the dry mix-driver cathode node [E] is shared with the reverb recovery triode. These shared DC/dynamic loads must be explicitly resolved before claiming an original-equivalent Vibrato path with Normal/reverb omitted.
7. No ngspice run has been executed from this new repository. Legacy results are recorded as historical evidence with their original narrow test scope; they are not new validation passes.

## Next actions

1. Trace the C-FD input-jack physical lug/switch contacts and V2A pins 1/2/3 directly; then resolve exact tone-stack junctions and physical pot lugs before tracing V2B pins 6/7/8. Keep V1 = Normal, V2 = Vibrato, V4A = reverb recovery, V4B = dry mix driver, V6 = PI, V7–V10 = output tubes.
2. Trace the exact V1B/V2B and V4A/V4B pin-level endpoints, then compare the factory two-triode baseline against a companion-triode dry-only variant at [A]/[E]. Quantify both the 500 pF reverb-send branch at V2B and the 470 kΩ reverb-return branch at the V4B grid, plus optical-LDR loading.
3. Trace V6 PI physical pins and exact coupling/NFB junctions; trace the two 6L6 phase buses and physical V7–V10/OT primary pairing using the new pin-trace worksheet.
4. Build the scope-correct full netlist: original supply, Vibrato dry tube path, 12AT7 PI, four 6L6GC output tubes, OT, 4-ohm load, fixed bias, heaters and closed NFB.
5. Reconcile NFB measurement convention and stability using a verified Middlebrook fixture before closing the integrated loop.
6. Run the complete-circuit DC/AC/transient sequence only after the schematic/netlist transcription is complete.
7. Preserve each source revision, raw log and restore checkpoint in this repository.
