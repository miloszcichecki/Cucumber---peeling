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

### 4.1 Target-data hierarchy and microphone separation

Since no original cabinets are available, use this evidence hierarchy:
1. Current Jensen manufacturer specification sheets and frequency-response/impedance curves for the exact C12N and P10R variants. These define the individual-driver baseline, not the complete cabinet.
2. Systematic Jensen/Overloud IR libraries that capture the same speaker model in multiple cabinet sizes and with repeatable microphone/position combinations. These provide the best available cabinet-size and placement comparisons.
3. Independent Twin/Bassman IR packs and official Fender/Line 6 model documentation as cross-checks only. Their microphone, processing and capture chain must be documented before using them quantitatively.

**Preferred comparative IR method:**
- For CAB-F1, compare Jensen C12N 1×12 open-back and 2×12 open-back IRs captured with the same microphone, same speaker position, same distance and same processing state.
- For CAB-F2, compare Jensen P10R 1×10 open-back and 4×10 open-back IRs captured with the same microphone, same position, same distance/angle and same processing state.
- Use only original/unremastered, unenhanced captures for the reference target. Do not mix remastered, enhanced, top-boost or post-EQ versions into the baseline.
- Calculate a frequency-dependent magnitude difference between the matched larger-cab and single-speaker captures. The same-microphone ratio largely cancels the microphone and capture-chain coloration, yielding a defensible *relative cabinet-size correction*. Use multiple common microphones/positions and a robust median rather than trusting one capture.
- Keep the individual-driver Jensen curve as a separate baseline. Do not simply add individual speaker SPL curves together; spacing, phase, baffle geometry, cabinet loading and measurement position affect the array response.
- Use the resulting relative cabinet correction with the driver baseline only as a documented engineering approximation. Record the normalization, frequency smoothing, capture selection and uncertainty band.
- Use complex phase ratios only if the IR files have a verified common time origin and consistent phase reference. Otherwise, derive a realizable minimum-phase approximation from the approved magnitude target and mark acoustic/spatial phase as not reproduced.

**Microphone/position separation:**
- The separate MIC bank must not receive the full mic'd Cab IR as its target.
- For microphone voicing, compare different microphones captured on the same cabinet, same speaker position, same distance/angle and same processing state; cross-check against the microphone manufacturer's published frequency response.
- For continuous POSITION shaping, use the relative response differences between cap, cap-edge, cone and cone-edge captures, then fit a smooth, monotonic control law between measured anchor positions.
- For ON-AXIS/OFF-AXIS, use documented angular capture pairs where available and microphone polar/off-axis manufacturer data. The C12N library documents two distances but not two angles; its IR set alone cannot validate an off-axis switch. The P10R library documents two distances and two angulations.
- Treat distance/proximity effects separately from horizontal POSITION. Do not let the POSITION potentiometer silently combine both.

Do not claim the result is an exact acoustic reconstruction. The target is a repeatable, evidence-backed analog approximation with documented limitations.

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
| C12N driver variant 8 Ω each / parallel 4 Ω total | PROVISIONAL ELECTRICAL ASSUMPTION |\n| C12N current Jensen 8 Ω data: Fs 113 Hz / Qts 1.02 | SOURCE-BASED DRIVER BASELINE |
| Tweed Bassman 5F6-A 4×10 Jensen P10R reference | PROVISIONAL REFERENCE |
| P10R driver variant 8 Ω each / parallel 2 Ω total | PROVISIONAL ELECTRICAL ASSUMPTION |\n| P10R current Jensen 8 Ω data: Fs 97 Hz / Qts 1.62 | SOURCE-BASED DRIVER BASELINE |
| 60 × 90 mm outline and upright orientation | CONFIRMED |
| THT / thermotransfer manufacturing constraint | CONFIRMED |
| Source/load impedance and level envelope | OPEN |
| Target magnitude/phase curves | OPEN — manufacturer data + systematic IR comparison required |
| Filter topology and component values | OPEN |
| SPICE validation | NOT RUN |
| PCB layout and fabrication artwork | NOT DONE |
| Prototype measurements | NOT RUN |

No schematic, BOM value or fabrication release is implied by this specification.
