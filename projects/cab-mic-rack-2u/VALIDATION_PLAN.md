# Prototype validation plan — Cab Sim / Mic Sim rack

**Status:** tests NOT RUN unless a result is explicitly added below. No PASS is implied by this plan.

## Gate 0 — specification freeze

- [x] Confirm base board count: 8 signal cards + separate PSU card.
- [x] Confirm CAB-FENDER is one card with two independent simulations: Twin Reverb 2×12 C12N and Tweed Bassman 5F6-A 4×10 P10R.
- [x] Confirm CAB-MARSHALL is the second Cab card with two independent profiles (profile targets OPEN).
- [ ] Define source types, input impedance, max peak/RMS level and connectors.
- [ ] Verify each Cab card's two circuits are electrically independent, including inputs, filter networks, feedback paths, outputs and controls.
- [ ] Verify CAB-FENDER's Twin and Bassman circuits are independent, including inputs, filter networks, feedback paths and outputs.
- [ ] Verify CAB-MARSHALL's two profiles are similarly independent.
- [ ] Verify eight passive MIC networks are independent; test two 2P8T break-before-make selectors with same-network and different-network selections.
- [ ] Verify each selector pole routes the Cab source only to its selected filter input and the selected filter output only to its own MAN input.
- [ ] Define POSITION control law and ON-AXIS/OFF-AXIS transfer targets independently for MAN-1 and MAN-2.
- [x] Locate free Jensen driver specification sheets and inspect C12N/P10R IEC-baffle response charts. Add provisional visual read-offs and source provenance; preserve uncertainty and flag the P10R 2011/current-spec mismatch.\n- [ ] Replace visual read-offs with calibrated pixel-level digitization when source chart images are available as files; do not overstate current P10R curve accuracy.\n- [ ] Find free, license-compatible cabinet-only response evidence or validate the provisional geometry model; keep the cabinet correction explicitly provisional until then. Do not include microphone response or microphone axis/position in CAB targets.
- [ ] Define CAB targets from speaker + cabinet evidence only; define MIC targets separately from microphone evidence. Do not combine the two transfer functions at the target-definition stage.
- [ ] Define source/load impedances, nominal/max signal levels, controls, switches and control laws.
- [ ] Define bench supply input tolerance/current and rack transformer secondary/current budget.
- [ ] Confirm enclosure usable dimensions, card guides, front/rear panel and ventilation with eight signal-card positions; CAB-FENDER board orientation is 60 mm vertical × 90 mm front-to-back.
- [ ] Verify every PCB, including low-voltage PSU, can be etched and drilled using the actual home thermotransfer process; verify mains primary remains off PCB.

## Gate 1 — power and safety

- [ ] Verify transformer primary/secondary insulation and manufacturer ratings.
- [ ] Calculate primary fuse from transformer VA, nominal mains, inrush and fuse time-current curve; fit fuse in line conductor.
- [ ] Verify protective-earth bond resistance and mechanical retention.
- [ ] Verify primary/secondary separation, strain relief, grommets and no exposed live parts.
- [ ] Check toroid mounting cannot create a closed conductive turn around the core.
- [ ] Check no partition, cover or fastener touches winding insulation or any conductor.
- [ ] Verify 3-pin mode jumper continuity in each position with power disconnected.
- [ ] Confirm the unused mode cannot short or back-feed a supply rail.
- [ ] Measure +12 V, 0 V, −12 V and ripple at no load and worst-case load; verify startup/shutdown overshoot.
- [ ] Measure regulator temperature at maximum ambient and full load.
- [ ] Verify bench and transformer inputs cannot be connected simultaneously.

## Gate 2 — individual audio cards

For each card and each supported supply mode:
- [ ] Record DC operating points and quiescent current.
- [ ] Measure input/output impedance versus frequency.
- [ ] Measure loaded magnitude and phase response over the intended audio band.
- [ ] Measure maximum clean output swing and clipping symmetry.
- [ ] Measure THD/noise at low, nominal and maximum declared signal levels.
- [ ] Test all switch positions and confirm no floating inputs or audible switching pops.
- [ ] Test component tolerance corners and active-device spread.
- [ ] Confirm unused TL074 sections are terminated and stable.
- [ ] In 12 V single-supply mode, verify the exact TL074 variant's input common-mode range and output swing at the worst negative/positive signal peaks; record margin to datasheet limits and THD/clipping onset.
- [ ] Repeat the same level/headroom test in ±12 V mode; document any mode-dependent gain or headroom reduction.

## Gate 3 — connected system

- [ ] Measure IN-BUF loading with each branch connected/disconnected.
- [ ] Measure branch isolation and crosstalk with one branch active and the other switched/bypassed.
- [ ] Confirm A/B summing or selection has no unexpected gain change or phase cancellation.
- [ ] Measure complete transfer for every Cab/Mic combination and compare against the source-based target curves.
- [ ] Verify both channels can select the same passive MIC network simultaneously without response shift, excess loading or crosstalk; also test two different filters active simultaneously and selector transitions.
- [ ] Verify independent POSITION and ON/OFF-AXIS settings, including same-mic/different-position combinations.
- [ ] Test output load range, DC offset, clipping and recovery.
- [ ] Verify switching does not leave any branch input floating.

## Gate 4 — rack hum, EMC and thermal

- [ ] Measure residual 50/100 Hz hum at output with all branches active.
- [ ] Repeat while rotating the toroid and varying distance/orientation where mechanically possible.
- [ ] Compare transformer compartment partition fitted/removed only in a controlled safe test.
- [ ] Verify secondary twisted-pair routing and separation from audio harnesses.
- [ ] Measure card, regulator and transformer temperatures after thermal equilibrium.
- [ ] Test with lid fitted and all rack ventilation openings unobstructed.

## Release status

| Item | Status |
|---|---|
| Block architecture | PROPOSED |
| Schematic capture | NOT DONE |
| SPICE / transfer analysis | NOT RUN |
| Prototype measurements | NOT RUN |
| Mains safety review | NOT DONE |
| BOM release | BLOCKED |
| PCB fabrication release | BLOCKED |

- [ ] Record CAB-F1 Twin replacement-baffle dimensions as reproduction-only: 622.3 × 420.7 × 12.7 mm; keep speaker-centre coordinates and rear aperture OPEN.
- [ ] Record CAB-F2 Bassman floating-baffle dimensions as reproduction-only: 558.8 × 533.4 × 9.525 mm; keep speaker-centre coordinates and rear aperture OPEN.
- [ ] Treat KFilter6 width-only baffle-step values as engineering comparison only; do not treat them as cabinet targets or open-back correction.
- [ ] Implement/validate complex baffle diffraction only after actual speaker-centre coordinates are source-backed; keep open-back dipole/path difference as a separate model stage.
- [ ] Calculate multi-driver pressure as a complex positional sum; do not add SPL in dB or assume a fixed 3/6 dB gain.

- [ ] Sweep CAB-F1 symmetric speaker X-centres over geometric fit bounds 153.5–157.65 mm and 464.65–468.8 mm; do not freeze exact coordinates without a dimensioned source.
- [ ] Sweep CAB-F2 symmetric 2×2 speaker X/Y centres over geometric fit bounds in CABINET_GEOMETRY_MODEL.csv.
- [ ] Include frame-clearance margin as a parameter; the current lower bounds permit zero frame-to-frame gap and are only hard geometric limits.

- [ ] Verify the ideal fixed-total-power broadside array sensitivity arithmetic: 2×C12N = 100.71 dB SPL at 1 W total / 1 m; 4×P10R = 100.22 dB SPL at 1 W total / 1 m.
- [ ] Do not add a simple baffle-step shelf directly to Jensen IEC-baffle curves; require an actual-baffle versus IEC-reference correction and compatible phase.
- [ ] Keep open-back LF response OPEN until a validated finite-path transfer or actual cabinet-only measurement exists; do not substitute a sealed/ported alignment or arbitrary dipole corner.

- [ ] Compare the 1 kHz-normalized driver-only curves in DRIVER_NORMALIZED_TARGET_PROVISIONAL.csv; retain uncertainty and P10R legacy status.
- [x] Produce first broad LF/low-mid/presence/HF magnitude fit with 400 Hz IEC-baffle notch excluded; parameters remain provisional in CAB_FILTER_FIT_R0.1.csv.
- [ ] Synthesize separate CAB-F1 and CAB-F2 low-order analog pole/zero networks; only then select E-series R/C values.
- [ ] Confirm current-revision P10R response evidence before freezing CAB-F2 filter values.

- [ ] Digitize the current SICA/Jensen P10R frequency-response chart at https://www.jensentone.com/frequency-response-chart/36/8; retain legacy ZJ05051 data separately.
- [ ] Do not use legacy P10R normalized values to set CAB-F2 filter parameters until current-chart digitization is verified.

- [ ] Verify CAB-F1 Sallen-Key HP candidate: 14.0 kΩ / 100 nF, Rg=10.0 kΩ, Rf=10.2 kΩ; f0=113.68 Hz, Q=1.0204.
- [ ] Verify CAB-F2 Sallen-Key HP candidate: 16.5 kΩ / 100 nF, Rg=10.0 kΩ, Rf=13.8 kΩ; f0=96.46 Hz, Q=1.6129.
- [ ] Include Sallen-Key passband gain (2.02 / 2.38) in overall gain/headroom budget.
- [ ] Exclude a fixed 350–500 Hz notch from CAB synthesis unless an actual cabinet-only target supports it; Jensen attributes the ~400 Hz notch to IEC-baffle measurement.
- [x] Locate and visually digitize the 2015-01-30 current-compatible P10R 8 Ω IEC response chart; T/S values match current Jensen baseline. Keep ±2–4 dB read-off uncertainty and do not call it a cabinet response.
- [x] Run rounded HP1/HP2/LP4 RC candidate deck in ngspice with ideal VCVS op amps; section-level AC regression passes. See CAB_FILTER_RC_CANDIDATE_SPICE_RESULTS_R0.1.md.
- [ ] Validate the complete cascade, including low-mid/presence sections, with actual op-amp models, source/load corners, component tolerances and both supply modes.

- [x] Run isolated CAB_DRIVER_HP_AC_TEST.cir in ngspice and verify nominal AC response. This PASS applies only to the isolated ideal-op-amp LF candidate, not the complete CAB-F1/CAB-F2 response.
- [ ] Repeat AC analysis with 1% R / 5% C corners from CAB_DRIVER_HP_TOLERANCE.csv.
- [ ] Replace ideal VCVS op-amp with the selected manufacturer's macromodel; verify stability, output swing, common-mode range and THD.
- [ ] Repeat under +12 V / V_REF=+6 V and ±12 V / 0 V modes; do not mark either mode PASS until actual device model limits are checked.

- [x] Record provisional 3/4-inch shell wall and 1/4-inch rear-panel construction references for both reproduction cabinets; derive internal box dimensions only as geometric estimates. Keep rear opening and acoustic volume OPEN.
