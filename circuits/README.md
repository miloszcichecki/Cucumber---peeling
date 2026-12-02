# Circuit files

Store source-backed schematic transcriptions and complete SPICE decks here.

Suggested structure:
- `reference/` — original AB763 Vibrato-channel complete tube reference
  - `AB763_PI_OUTPUT_PIN_TRACE_WORKSHEET_R0.1.md` — V4B reverb-return loading and PI/output-stage trace checklist
- `candidates/` — separately versioned transformer/load or component alternatives
- `replacements/` — post-reference-freeze block replacement studies

Do not put unvalidated fragments in the reference folder without clearly marking them. Preserve the original topology and keep baseline decks immutable after a validation checkpoint.
