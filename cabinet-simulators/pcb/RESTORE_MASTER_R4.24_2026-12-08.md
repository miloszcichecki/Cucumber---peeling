# RESTORE MASTER R4.24 — home-etch margin rules and test coupon

Repository: `miloszcichecki/Cucumber---peeling`
Branch: `cab-fender-twin-bassman`
Previous restore point: R4.23 at `99bce042f17e468176438c58ade2644ddc8d1602`

## New artifacts
- `cabinet-simulators/pcb/TONER_TRANSFER_ETCH_TEST_COUPON_R0.1_2026-12-08.kicad_pcb` — single-sided toner-transfer calibration coupon.
- `cabinet-simulators/pcb/HOME_ETCH_MANUFACTURING_RULES_R0.1_2026-12-08.md` — home-etch design/manufacturing rules.

## User's manufacturing concern captured
The user expects rough trace edges and possible toner pinholes/undercut from home transfer and etching. Production routing must be deliberately conservative: ≥1.00 mm track width and ≥1.00 mm copper-edge clearance absolute minima, wider/greater preferred, no narrow necks, no tiny slivers, no relying on soldering to thin tracks.

## Coupon contents
- 1.00 mm track-pair lanes at 0.6/0.8/1.0/1.2/1.5 mm copper-edge gaps, separated vertically to prevent overlap.
- Track width ladder 0.8/1.0/1.2/1.5/2.0 mm.
- Sub-1 mm features are calibration-only and do not relax production rules.

## Repair approach
- PCB resist pen is intended for pre-etch toner-transfer touch-up only.
- After etch: magnified visual inspection and continuity/isolation testing.
- Do not repair narrow traces with solder blobs; use a documented wire link only if architecture/rules permit.
- THT pads need robust annular rings and broad track fanout.

## Preserve
- Variant 1 baseline remains untouched.
- Variant 2 placement baseline remains untouched.
- R0.2 pad candidate remains a separate unrouted copy.

## Validation state
- Coupon source file and rules document committed.
- Coupon geometry was revised to separate all test lanes; no KiCad CLI parse, DRC, Gerber/plot inspection or physical etch test has been performed. No production routing has been performed.
- Not a fabrication-ready MAINBOARD.
