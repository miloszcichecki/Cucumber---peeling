# Project status

**Last updated:** 2026-12-02  
**Repository baseline:** `575d1e5ffcae3527660a0f19fcc1fafe459c2207` (initial repository commit)

## Current verified state

- [x] New public repository created.
- [x] GitHub App installation now includes this repository with push permission.
- [x] Project scope and workflow documented in this commit.
- [ ] Original AB763 complete schematic transcription reviewed and frozen.
- [ ] Complete connected tube-reference netlist assembled.
- [ ] DC operating point validated.
- [ ] AC response validated.
- [ ] Transient/nonlinear behaviour validated.
- [ ] Output transformer and speaker-load model validated to stated fidelity.
- [ ] NFB loop polarity, gain/phase margins and stability validated.
- [ ] Tolerance/sensitivity study completed.
- [ ] Tube reference frozen.
- [ ] Any solid-state block substitutions started.

## Important execution limitation

At this checkpoint, no ngspice execution has been performed from this repository. Historical decks or results from other workspaces are not automatically validated by being mentioned here. The first technical checkpoint must import/reconstruct the source-backed full circuit and execute the protocol in [VALIDATION_PROTOCOL.md](VALIDATION_PROTOCOL.md).

## Known provenance risks to resolve before redistribution

- A historical 6L6GC model attributed to Adrian Immler/diyaudio was previously identified as lacking a clear redistribution license. Do not copy it into this public repository unless permission/licensing is established.
- A historical BC550C Cordell Audio model also requires license/provenance verification before redistribution.
- Models marked CC0 still require preservation of source attribution and verification of the associated license/source record.
- A Hammond 290FEX model previously discussed contains estimated parameters; it must not be presented as a fully verified electromagnetic transformer model.
- No complete audit of old repository history or secrets is claimed here. Do not copy the old repository wholesale.

## Next actions

1. Identify and record authoritative AB763 schematic/source revisions.
2. Transcribe the full in-scope circuit with node naming and cross-checks.
3. Select tube/device models with clear provenance and known limitations.
4. Build and run the complete tube reference in staged, reproducible test decks.
5. Save raw logs and a restore checkpoint before any design change.
