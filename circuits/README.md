# Circuit files

Store source-backed schematic transcriptions and complete SPICE decks here.

Suggested structure:
- `reference/` — complete original Fender Twin Reverb AB763 factory reference: both channels, reverb/tank, tremolo/optical modulation, shared stages, PSU, PI, four-tube output stage, OT, speaker/cabinet load and NFB.
- `candidates/` — separately versioned transformer, speaker/tank model or component alternatives.
- `replacements/` — post-reference-freeze block removal and semiconductor replacement studies.

Do not put unvalidated fragments in the canonical reference folder without clearly marking them. Diagnostic fixtures, reduced models and product-scope variants must remain separate from the complete factory reference. Preserve validated baseline decks immutably.
