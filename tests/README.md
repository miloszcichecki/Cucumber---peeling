# Test decks

Keep tests reproducible and independent:
- `op/` — complete-circuit DC operating point
- `ac/` — frequency response and loop analysis
- `transient/` — signal-level, clipping and recovery tests
- `corners/` — min/typ/max and sensitivity studies

Each deck must identify simulator/version, included models, input level, control settings, supply conditions, load and expected measurements. Store raw logs alongside concise summaries. Never overwrite a known-good baseline.
