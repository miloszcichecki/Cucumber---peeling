# RESTORE MASTER R3.86 — 2026-12-08 — MAINBOARD R0.2 routing repair attempt

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Starting checkpoint: `a63a66d6e7ced6b4bd52cea654a7ecbfec8fb0e5`
Repair commits:
- `5a76b770374bc903aac7d6997f9c2903e3ae2536` — add direct F.Cu routes for U6 +12V, MODE_SELECTED and C8.1-to-PWR_0V bus.
- `c6e40ac75e4229bfee92c92d1ba3d819c68e0739` — reorder -12V/PWR_0V outer feed corridors to remove the known track crossing.

Status: repair code committed; generated PCB and DRC have NOT yet been rerun on these commits. This is not a fabrication release.

## Preserved system architecture
- Four physical CAB cards, each with two independent simulations: eight outputs total.
- One external 1P8T break-before-make selector selects exactly one output.
- MAINBOARD 1 sends CAB_SELECTED one-way to MAINBOARD 2.
- MAINBOARD 2 owns microphone processing/selection/manipulation, final output driver and system OUTPUT jack.
- No audio return from MAINBOARD 2 to MAINBOARD 1.
- ±12 V, AGND separate from PWR_0V, THT/socketed DIP, F.Cu-only, no vias/B.Cu.
- No loose-wire jumpers accepted as production connectivity.

## Repairs applied
- Added a direct copper route from C3.1 to U6.7 for the positive rail.
- Added a direct F.Cu route from J_MODE.2 to U7.5 for MODE_SELECTED.
- Extended the slot-3 PWR_0V branch from C8.1 to the existing bus branch endpoint.
- Swapped the -12V and PWR_0V outer feed corridors so their F.Cu paths no longer cross at the previously reported location.

## Last verified baseline diagnostics (before these repairs)
The Actions run `48110051681` at starting commit `a63a66d6e7ced6b4bd52cea654a7ecbfec8fb0e5` generated a diagnostic artifact with:
- 1 DRC track crossing: -12V feed crossing PWR_0V feed.
- 3 unconnected items: +12V between C3.1/U6.7, MODE_SELECTED between J_MODE.2/U7.5, and PWR_0V between slot-3 bus/C8.1.
- Three proposed jumper entries. These are not accepted as a production solution.

## Required next validation
1. Run `.github/workflows/mainboard-kicad.yml` on this branch after the repair commits.
2. Inspect the new KiCad DRC report; require zero DRC violations and zero unconnected pads/open pairs.
3. Confirm F.Cu-only/no-via validation and inspect all new direct copper routes for clearance.
4. Confirm the jumper schedule is empty; no jumper workaround is permitted.
5. Inspect the generated board and reports from the same run/revision before calling MAINBOARD production-ready.

Do not reuse the pre-repair R0.2 artifact as a fabrication file. Do not mark the CAB card or MAINBOARD production-ready until same-revision validation passes.
