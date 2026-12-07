# TLE2074 follower wiring correction

Date: 2026-12-07

The first 20-channel TI-model cascade diagnostic exposed two incorrect substitutions when ideal unity VCVS splitters were replaced by physical op-amp followers:

- Twin splitter: the TLE2074 inverting input was tied to 0 V instead of its own output.
- Bassman output buffer: the TLE2074 inverting input was tied to 0 V instead of its own output.

The original ideal VCVS elements did not have an explicit inverting-input node, so copying their zero-reference control pin into a real op-amp instance was incorrect. Both instances are now wired as true followers:

- Twin: +IN = TW_OUT, -IN = TW_SPLIT, OUT = TW_SPLIT.
- Bassman: +IN = BASS_LF_OUT, -IN = BASS_OUT, OUT = BASS_OUT.

All other 18 amplifier instances retain their feedback topology from the original ideal network. The next CI run checks whether this correction restores the expected small-signal transfer.
