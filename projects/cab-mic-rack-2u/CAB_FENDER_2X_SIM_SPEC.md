# CAB-FENDER 2×SIM — karta dwóch niezależnych symulatorów

**Revision:** R0.1 — architecture/specification, not a released schematic  
**PCB:** 60 × 90 mm, common project outline  
**Mounting:** upright card; 60 mm vertical, 90 mm front-to-back  
**Manufacturing:** home thermotransfer, THT-first, single-sided preferred

## 1. Purpose and confirmed scope

One physical CAB-FENDER PCB contains exactly two complete, electrically independent analog cabinet/speaker simulators:

1. **CAB-F1 — Fender Twin Reverb blackface, 2×12 Jensen C12N reference**
2. **CAB-F2 — Fender narrow-panel Tweed Bassman 5F6-A, 4×10 Jensen P10R reference**

These are two separate simulations on one board. They are not cascaded, blended, summed, switched as two stages of one circuit, or connected through shared filter components. Each has its own signal input, response-shaping network, active feedback path (if used), output stage and signal output. Shared items are limited to correctly designed power distribution and 0 V/reference infrastructure.

The card does not simulate the amplifier circuit, microphone response, microphone position, room, power stage distortion or speaker nonlinearities unless those are separately specified and validated. Its initial target is the loaded, small-signal cabinet-plus-speaker frequency response.

## 2. Reference definitions

### CAB-F1 — Twin Reverb 2×12

- Reference family: Fender Twin Reverb blackface era, nominally 1963–1967.
- Cabinet: open-back 2×12 combo.
- Speaker reference: two Jensen C12N, 12-inch, **8 Ω each** as the provisional driver variant. If wired in parallel, nominal combined load is 4 Ω.
- The current official Jensen 8 Ω C12N sheet gives Fs = 113 Hz and Qts = 1.02; these are individual-driver parameters, not the finished 2×12 cabinet response. An older C12N PDF gives slightly different figures; the current Jensen specification is the controlling source for this project.
- This is a declared historical reference, not a claim that every Twin Reverb year or surviving example had the same speakers. Twin Reverb production varied by era and options; JBL and Oxford variants are outside this first profile.

### CAB-F2 — Tweed Bassman 5F6-A 4×10

- Reference family: Fender narrow-panel Tweed Bassman 5F6-A, nominally 1958–1960.
- Cabinet: 4×10 combo with the characteristic relatively flexible/floating baffle construction.
- Speaker reference: four Jensen P10R, 10-inch, **8 Ω each** as the provisional driver variant. If wired in parallel, nominal combined load is 2 Ω. Late examples may use P10Q; P10Q is not a second selectable profile in this first card revision.
- The current official Jensen 8 Ω P10R sheet gives Fs = 97 Hz and Qts = 1.62; these are individual-driver parameters, not the finished 4×10 cabinet response.
- Do not substitute a later blackface/silverface Bassman cabinet or a different 1×15 Bassman family.

### Evidence and remaining reference uncertainty

Fender's Bassman history identifies the 5F6-A four-10-inch arrangement and late-model Jensen P10Q fitment. Jensen's vintage replacement table identifies Twin Reverb blackface 1963–1967 with C12N/Oxford variants and Tweed Bassman 1958–1960 with P10R/P10Q. The first prototype uses the named Jensen references above to make the target unambiguous. The user has no access to original reference cabinets. Therefore, the project will use current Jensen manufacturer data plus documented IR captures as its evidence base. Exact vintage production variants, cone codes, cabinet dimensions and baffle details remain uncertain and must be recorded as model assumptions rather than represented as measured facts. The 8 Ω driver choice and parallel wiring are provisional assumptions to be checked against the exact historical amplifier/cabinet reference.

References:
- Fender, “Going Low: The History of the Bassman”: https://www.fender.com/articles/parts-and-accessories/going-low-the-history-of-the-bassman
- Jensen, “Vintage Amp Replacements”: https://www.jensentone.com/vintage-amp-replacements
- Jensen replacement cross-reference: https://jensen.com.pl/podstrona/21-tabela-zamiennikow
- Mojotone, “Fender Narrow Panel Tweed Bassman”: https://mojotone.com/blogs/fender-field-guide/fender-narrow-panel-tweed-bassman

## 3. Electrical independence and interfaces

Each simulation shall have:

- its own input pin/net from the upstream distribution system;
- its own input impedance and input coupling/bias network, if required;
- its own complete filter network and any dedicated active stages;
- its own feedback network and compensation;
- its own output isolation/driver and output pin/net;
- separate test points for input, key response nodes and output.

No shared signal node, filter capacitor, resistor, feedback element, gain control or output summing node is allowed between CAB-F1 and CAB-F2 on this PCB. Shared +12 V, 0 V, −12 V (if used), and a deliberately distributed signal-reference rail are permitted, subject to decoupling and return-current design.

The upstream input distribution must provide separately isolated feeds to the two card inputs. Do not rely on a copper trace that joins the two filter inputs and then claim the modules are independent. If the rack is intended to feed both simultaneously, the source/fan-out impedance and branch isolation must be included in the loaded-response analysis.

## 4. Transfer-function specification — no guessed component values

For each profile, establish a target magnitude response and phase response over the intended audio band, with declared:

- source impedance and signal level;
- load impedance and cable/capacitance assumptions;
- reference normalization frequency and gain;
- low-frequency corner/resonance and damping;
- low-mid contour;
- upper-mid/presence structure;
- high-frequency roll-off;
- allowable magnitude/phase error;
- nominal and worst-case component tolerances.

Do not choose R/C values from a generic “guitar cabinet curve”. Do not copy one profile's values into the other. The Twin 2×12 and Bassman 4×10 targets must be derived separately from reliable measurements or explicitly approved reference curves. Jensen's published frequency plots are individual-driver measurements on an IEC baffle; they are useful speaker baselines but are not measurements of the complete open-back Twin or Bassman cabinet. They cannot by themselves define the final Cab Sim transfer curve.

The electrical network should reproduce the chosen cabinet/speaker transfer target under its declared source and load conditions. A passive/active hybrid is permitted. The final choice of filter topology, op-amp count and component values remains OPEN until target curves and signal-level limits exist.

### 4.1 Free target-data policy and strict MIC separation

Use free, publicly accessible manufacturer data and license-compatible open material only. No paid Jensen/Overloud IR libraries, paid plugins, or paid trials are part of this project. The current Jensen C12N and P10R specification sheets provide individual-driver baselines; their published frequency-response plots are IEC-baffle driver measurements, not finished open-back cabinet measurements.

The CAB target contains only the loudspeaker(s) and cabinet. It must not include microphone response, microphone model, microphone position, distance/proximity effect, polar response, or ON-AXIS/OFF-AXIS behavior. Those belong exclusively to the separate MIC subsystem. ON-AXIS/OFF-AXIS is a microphone control, not a cabinet property.

A mic'd IR may be used for CAB analysis only if the cabinet contribution can be isolated by a documented, defensible method and the license permits the intended use. Otherwise it is MIC+CAB material and must not be used as the CAB target. Do not assume that dividing or subtracting an unrelated microphone curve reliably de-embeds the microphone.

If free evidence does not establish a cabinet-level correction, keep that correction OPEN. A provisional geometry/model-based estimate may be explored only with explicit assumptions and uncertainty; it must not be described as a measured Twin 2×12 or Bassman 4×10 response. Do not invent response points or add individual speaker SPL curves arithmetically.

See TARGET_DATA_METHOD.md for the free-source hierarchy, digitization method, uncertainty handling and required deliverables. The separate MIC design will define microphone voicing and its own POSITION / ON-AXIS / OFF-AXIS behavior.

## 5. Signal level, power and active-device constraints

- Design against the actual rack signal level, not an assumed guitar-pickup level.
- Establish maximum input peak/RMS, nominal level, required output level and downstream load before selecting gain.
- If active filters are used, verify input common-mode range, output swing, slew rate, stability, noise and THD at both supported supply configurations (+12 V single-supply and ±12 V dual-supply) if this card must operate in both.
- TL074 is not rail-to-rail and is not approved by family name alone. The exact suffix and measured signal envelope must pass datasheet-limit and SPICE/prototype checks.
- Every unused op-amp section must have a defined stable configuration.
- Local bypassing and bulk decoupling must be placed at the actual device supply pins.
- All DC bias/reference requirements must be explicit. Do not connect a +6 V-biased node directly to a 0 V-centered stage without a deliberate coupling or level-translation network.

## 6. PCB floorplan and home fabrication

Board outline: 60.0 × 90.0 mm. The 60 mm dimension is vertical in the 2U rack; the 90 mm dimension runs front-to-back. The PCB plane is perpendicular to the front panel and parallel to the chassis side wall when installed in the card row.

Reserve two clearly separated functional zones, one per simulator. The exact zone split and connector edge are OPEN until the rack backplane/card-guide geometry is measured. Do not force a 45/45 mm split if it causes poor routing or unusable component spacing.

Manufacturing rules:
- THT resistors, capacitors, connectors and DIP ICs preferred.
- Single-sided copper preferred.
- No required plated-through holes or hidden vias.
- Any unavoidable crossovers must use clearly documented insulated wire jumpers, preferably kept outside high-impedance nodes.
- Use generous pads, large drill sizes compatible with the user's tools, 0.4 mm or larger preferred clearances, and trace widths validated by a thermotransfer coupon.
- Keep input and output routes apart; avoid long parallel runs and shared return-current paths.
- Label CAB-F1 and CAB-F2 distinctly on the copper-side assembly drawing and test documentation.
- Add independent input/output and supply test points for both branches.
- Do not put panel-mounted controls on this card unless the mechanical drawing explicitly requires them.

## 7. Required schematic and simulation sequence

1. Freeze source/load impedance and signal-level envelope for both profiles.
2. Collect or approve separate target magnitude/phase curves for Twin 2×12 C12N and Bassman 4×10 P10R.
3. Build a parameterized SPICE subcircuit for CAB-F1 only; check nominal and component-tolerance corners.
4. Build CAB-F2 independently; repeat the same checks.
5. Test each network under its specified source/load and with the other card branch active and inactive.
6. Verify no measurable transfer change from the other branch beyond the agreed crosstalk/loading limit.
7. Check clipping/headroom, noise, THD, stability and switching transients.
8. Only after both circuits pass, place them on one 60 × 90 mm THT-first PCB and run layout/DRC plus fabrication-coupon checks.
9. Prototype and measure each circuit separately before full-rack integration.

## 8. Status

| Item | Status |
|---|---|
| One CAB-FENDER card with two independent simulations | CONFIRMED |
| Twin Reverb 2×12 Jensen C12N reference | PROVISIONAL REFERENCE |
| C12N driver variant 8 Ω each / parallel 4 Ω total | PROVISIONAL ELECTRICAL ASSUMPTION |
| C12N current Jensen 8 Ω data: Fs 113 Hz / Qts 1.02 | SOURCE-BASED DRIVER BASELINE |
| Tweed Bassman 5F6-A 4×10 Jensen P10R reference | PROVISIONAL REFERENCE |
| P10R driver variant 8 Ω each / parallel 2 Ω total | PROVISIONAL ELECTRICAL ASSUMPTION |
| P10R current Jensen 8 Ω data: Fs 97 Hz / Qts 1.62 | SOURCE-BASED DRIVER BASELINE |
| 60 × 90 mm outline and upright orientation | CONFIRMED |
| THT / thermotransfer manufacturing constraint | CONFIRMED |
| Source/load impedance and level envelope | OPEN |
| Driver response curves | PROVISIONAL VISUAL READ-OFF — C12N 2016 chart compatible with current T/S; P10R 2011 chart legacy-only due to T/S revision mismatch |\n| Cabinet-level magnitude/phase curves | OPEN — free reproduction geometry documented, but no free cabinet-only measurement yet; no microphone response may be included |
| Filter topology and component values | OPEN |
| SPICE validation | NOT RUN |
| PCB layout and fabrication artwork | NOT DONE |
| Prototype measurements | NOT RUN |

No schematic, BOM value or fabrication release is implied by this specification.


## 9. Initial filter architecture candidate (R0.2 — no component values released)

The first driver-only normalized chart envelope and its caveats are recorded in `DRIVER_NORMALIZED_TARGET_PROVISIONAL.csv` and `TARGET_DATA_METHOD.md`. The initial analog synthesis is partitioned into four sections per independent path:

1. low-frequency contour (candidate second-order high-pass / low shelf; fit window roughly 70–110 Hz);
2. broad low-mid attenuation (candidate centre roughly 350–500 Hz);
3. broad upper-mid/presence shaping (candidate centre roughly 2–3 kHz);
4. high-frequency roll-off (candidate transition roughly 5–8 kHz).

These are fit windows read from provisional driver-only charts, not final cabinet transfer breakpoints. P10R chart data remains legacy-only. No E-series component values are approved. Next step is log-frequency smoothing, low-order pole/zero fitting, and independent SPICE synthesis under declared source/load and signal-level conditions. Do not copy component values between CAB-F1 and CAB-F2.


## 10. First calculated LF driver block (R0.3 — candidate, not released)

A second-order Sallen–Key high-pass block is calculated separately for the driver electromechanical resonance using current manufacturer T/S values. See `CAB_DRIVER_HP_SYNTHESIS.csv` for component arithmetic and assumptions.

- CAB-F1 C12N: Fs=113 Hz, Qts=1.02; R1=R2=14.0 kΩ, C1=C2=100 nF, Rg=10.0 kΩ, Rf=10.2 kΩ; calculated f0=113.68 Hz, Q=1.0204.
- CAB-F2 P10R: Fs=97 Hz, Qts=1.62; R1=R2=16.5 kΩ, C1=C2=100 nF, Rg=10.0 kΩ, Rf=13.8 kΩ; calculated f0=96.46 Hz, Q=1.6129.

Both stages have passband gain K=1+Rf/Rg (2.02 and 2.38 respectively); include this in the gain budget. Initial AC test condition only: source resistance ≤100 Ω and load ≥100 kΩ, with ideal buffering between stages. These are candidate values pending exact op-amp selection, signal-level definition, tolerance-corner analysis and both supply-mode checks.

This block models only the driver's low-frequency electromechanical resonance. It is **not** a cabinet low-frequency target or a substitute for open-back path/baffle modelling. No fixed 350–500 Hz notch is included: the Jensen sheets identify the ~400 Hz notch as typical of IEC-baffle measurement, so it must not be copied as an assumed Twin/Bassman cabinet feature.


## 11. LF filter tolerance and testbench

`CAB_DRIVER_HP_TOLERANCE.csv` records 1% resistor / 5% capacitor worst-case corners. `CAB_DRIVER_HP_AC_TEST.cir` is the ideal-op-amp AC testbench for both independent candidate stages (100 Ω source, 100 kΩ load). It is not a hardware model and has not been marked PASS. Actual op-amp macromodels, single/dual supply operation, input/output headroom, THD and stability remain mandatory before the candidate can be released.


## 9. Engineering update — provisional target and fit (2026-12-06)

The P10R response source is now the 2015-01-30 Jensen/SICA 8 Ω manufacturer sheet, whose T/S values match the current Jensen 8 Ω baseline. The 2011 P10R chart is legacy-only and is not used in the normalized target. Both C12N and P10R graph curves remain visual read-offs with explicit uncertainty and are driver-on-IEC-baffle curves, not finished cabinet responses.

A first-order geometry scenario and broad analog magnitude fit are recorded in CABINET_TARGET_MODEL_R0.1.md, CABINET_TARGET_PROVISIONAL.csv and CAB_FILTER_FIT_R0.1.md. This work advances the Twin and Bassman profiles separately but remains provisional. The model includes an assumed open-back LF path-length proxy and a differential baffle-step estimate; it does not claim exact rear-opening geometry, driver coordinates, baffle vibration or measured cabinet phase. The fit is a synthesis target only, not an electrical schematic or SPICE PASS.

The earlier Sallen-Key HP candidate remains a separately validated nominal test stage. It must not be blindly cascaded on top of the full driver-response curve because that would double-count the driver's acoustic LF resonance. The complete response network must be fitted and validated as one transfer system.


Rounded HP1/HP2/LP4 component candidates and their isolated ngspice deck are recorded in [CAB_FILTER_RC_CANDIDATES_R0.1.csv](CAB_FILTER_RC_CANDIDATES_R0.1.csv), [CAB_FILTER_RC_CANDIDATES_R0.1.md](CAB_FILTER_RC_CANDIDATES_R0.1.md) and [CAB_FILTER_RC_CANDIDATE_AC_TEST.cir](CAB_FILTER_RC_CANDIDATE_AC_TEST.cir). These are section-level candidates only; the low-mid/presence contour, stage gain/headroom, actual op-amp model and full cascade validation remain open.


The rounded HP1/HP2/LP4 RC candidate sections now pass an independent ngspice 45.2 ideal-op-amp AC regression; see [CAB_FILTER_RC_CANDIDATE_SPICE_RESULTS_R0.1.md](CAB_FILTER_RC_CANDIDATE_SPICE_RESULTS_R0.1.md). This is only a section-level pass: low-mid/presence sections, complete cascade, real op-amp limits, tolerance corners and supply-mode checks remain open.
