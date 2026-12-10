# BAJA CV30M1960A — R045 routing checkpoint

Date: 2026-12-10
Branch: `rebuild/baja-cv30m1960a-schematic-first`
Source placement: `BAJA_CV30M1960A_R045_THT_PLACEMENT.kicad_pcb`
Source commit used by Actions: `4aee2078b016b4e5e37381d390d48fd5e5c6179a`
Current branch head when checkpoint resumed: `47a25fc63252ab2c97b262c66c82619a92be7c91`

## Routing result

GitHub Actions run: [48432719833](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/48432719833)
Artifact: `BAJA-R045-routing-output` (ID `16349134932`)

- KiCad 9.0.9 installed successfully.
- Specctra DSN export succeeded.
- Freerouting 2.6.0 completed; zero vias were used.
- SES import succeeded: 36 nets, 128 paths, 575 copper segments.
- Autorouter ended with 32 unrouted connections and 2 internal clearance violations.
- KiCad DRC failed: 38 violations and 32 unconnected items.

## Specific hard DRC blockers

- S1 pads 4 and 5 are co-located at (47.620, 121.000) mm but assigned to different nets `EFFECT_OUT` and `OUT_JACK`; this is a physical short, not a routing-only issue.
- S1 pad 9 (`NC`) and P1 pad 1 (`LEVEL_TOP`) overlap solder-mask apertures and are reported as shorting.
- The local `BAJA_THT` footprint library is not resolved by the runner, producing footprint-library warnings.
- 32 unconnected items remain after routing.

This candidate is NOT fabrication-ready. Do not print or order it as a finished board.

## Schematic gate remains open

The native KiCad schematic has not been generated. The source status file records the unresolved R12/R14 mid-network reference conflict and missing independent endpoint-by-endpoint audit of the 170+ terminal register. C23/C24 polarity and several physical footprints also remain unverified. No empty or synthetic schematic should be presented as complete.

## Source attachments

The existing `GMAIL_ATTACHMENT_VERIFICATION_R0.4.2.md` is the saved evidence index for the previously checked Gmail attachments and their hashes. The corresponding original image binaries are not present in this branch tree. Do not repeat the Gmail download/search loop; use the saved verification record and existing repository data unless the user explicitly supplies a new source file.

## Next engineering actions

1. Correct S1 pad geometry/net mapping and S1-to-P1 clearance before another autoroute.
2. Use the already-closed R12/R14 mapping from `MID_R12_R14_RESOLUTION.md`; independently audit the full terminal register and correct stale pass-2 notes.
3. Build the native `.kicad_sch` only from the reconciled netlist, then run ERC.
4. Re-run single-sided routing, import SES, verify all nets connected, and run DRC.
5. Export 1:1 copper PDF, Gerbers and drill files only after zero unresolved electrical/DRC blockers.
