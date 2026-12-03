# AB763 discrete implementation checkpoint — 2026-12-03 R0.2

**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `main`  
**Current HEAD:** `1df77b0eeed127585bf1baa4b8fbe41951531c4f`  
**Purpose:** restore the exact current state without repeating closed tube-reference measurements.

## 1. Binding user requirements

- Reproduce the original Fender passive tone-stack topology. It is not a tube stage. Do not redesign or simplify it.
- Bass, Treble, Mid and Volume controls must be actual three-terminal physical potentiometers with the selected resistance/taper/wiper model. Never replace a pot with fixed resistors or a frozen divider.
- The product has two physical guitar inputs labelled **NORMAL** and **HIGH**. Preserve their original input/jack differences; do not collapse them into one input.
- The discrete implementation and every load equivalent intended to remain in the product must contain only real physical PCB components. No ideal buffers, dummy devices, ideal current sources, controlled sources, artificial loads or placeholder models may appear in a claimed production circuit.
- Test sources, current-injection elements and other instruments are allowed only in separate measurement fixtures and must be clearly separated from the production netlist.
- The Normal channel signal path and spring-reverb wet transfer may be omitted, but their electrical loading on retained Vibrato stages/shared nodes must be preserved by physical transistor/resistor/capacitor networks, not by ideal behavioural equivalents in the production circuit.
- Preserve the original Vibrato dry path and all relevant loading. The V2B output boundary is PV2 → factory 20 nF C_VIB_DRY → connected Vibrato dry/reverb network. It is not a 100 nF / 220 kΩ phase-inverter interface.
- Shared cathode node KA retains the factory 820 Ω / 25 µF network and the omitted Normal V1B loading must be physically represented.
- The user's second private GitHub repository is optional and has not been consulted; do not guess its name.

## 2. Accepted original-reference work — reuse, do not repeat

- M-030: Normal-channel load-only equivalent accepted at reference level. It uses ideal current sinks and AC conductances for analysis, not a physical PCB implementation. Targets:
  - V1A: 1.384643 mA DC, 56.958 kΩ incremental plate/cathode resistance.
  - V1B: 1.324642 mA DC, 58.194 kΩ incremental plate/cathode resistance.
  - Retain model interelectrode capacitances and the 47 nF / 220 kΩ MIX branch.
  - Shared KA: 820 Ω / 25 µF.
- M-033: reverb load-only equivalent accepted at reference level; reuse its accepted V3/V4A targets.
- M-034: combined Normal/reverb reference-equivalent integration PASS. This closes reference analysis, not the physical load-equivalent design.
- M-035: tremolo Speed/Intensity nominal range tests complete; optical neon/LDR model remains behavioural and is not a physical component validation.
- M-036: V2A large-signal reference sweep completed with the corrected deck; use the accepted 100/250 mV data. Do not rerun without a specific decision need.
- V2A and V2B original two-port reports already exist. Reuse their AC gain, Zin and Zout targets; do not repeat original tube sweeps.

## 3. V2A discrete candidate status

### C1 — direct gain replacement rejected

- Physical candidate used TI OPA1655ID and official Central 2N5088 model, actual physical passive tone stack and physical CTS pot models.
- Small-signal 1 kHz gain and impedance magnitudes were close to the tube reference.
- It failed large-signal fidelity: THD 4.44% at 100 mVpk versus 0.425% tube reference; 26.84% at 250 mVpk versus 1.068%, with severe compression.
- **Do not use C1 as a direct V2A replacement.**

### C2 — promising lower-gain pre-TMB candidate, local result only

- Uses TI OPA1655ID + official Central 2N5088, physical components and original passive Fender TMB/Volume topology.
- C2 gain approximately 10.007 V/V; input impedance 1.9746 MΩ; output impedance 26.913 kΩ at 1 kHz.
- THD 0.2237% at 100 mVpk and 0.6166% at 250 mVpk, with no severe compression.
- Physical 1 MΩ + 105 pF C0G V2B input load was included. With this load, the TMB/Volume transfer at 1 kHz agrees with the tube reference to about 0.2%.
- C2 deliberately reduces V2A gain by about 13.2 dB. The following physical V2B stage must recover the missing gain; target approximately 271.9 V/V loaded at 1 kHz.
- C2 results are a local port-boundary candidate result, not a full-connected PASS.

## 4. V2B candidate correction

- The first standalone V2B C1 deck/workflow was invalidated. It used the wrong 100 nF / 220 kΩ PI output interface, omitted shared cathode node KA, and omitted the full connected dry/reverb downstream load.
- Correct design basis: `docs/AB763_V2B_DISCRETE_CANDIDATE_C2_R0.1.md`.
- Factory boundary: GV2/PV2, 20 nF C_VIB_DRY, complete connected Vibrato dry/reverb load for H(f); for Zout disconnect C_VIB_DRY/downstream load; preserve KA 820 Ω / 25 µF and Normal V1B loading.
- Original V2B two-port targets at 1 kHz: H 59.810 V/V; Zin 824.629 kΩ ∠−32.94°; Zout 36.622 kΩ ∠−3.54°. At 10 kHz H 58.064 V/V, Zin 150.026 kΩ ∠−70.74°, Zout 28.967 kΩ ∠−18.05°.
- **No V2B discrete candidate result is accepted yet.**

## 5. Immediate next work

1. Complete the physical Normal V1B load-cell measurement using a true differential PN2-to-KA AC injection and direct collector-current measurement.
2. Verify V1B DC current, differential impedance at 100 Hz / 1 kHz / 10 kHz, and collector-emitter headroom against M-030.
3. Only after V1B is accepted, design the analogous physical Normal V1A loading from M-030 targets.
4. Integrate both physical Normal load cells with the physical 47 nF / 220 kΩ MIX branch and retained Vibrato shared-node network.
5. Design the physical reverb load equivalent from M-033 targets (V3/V4A), preserving dry-path loading while omitting the wet tank transfer.
6. Only then build the V2B discrete candidate into the accepted full-connected R0.8 Vibrato fixture with factory 20 nF C_VIB_DRY and physical downstream dry/reverb load.
7. Reuse existing tube two-port and M-036 data. Run only minimum candidate DC, AC/Zin/Zout, and 100/250 mV large-signal tests needed for the decision.
8. Keep the passive tone stack and its real pots unchanged.

## 6. Important invalid-result warning

The standalone V2B C1 workflow run is an invalid fixture. Do not quote its gain, THD, impedance or headroom numbers as V2B candidate performance. The corrected V2B candidate must be built against the factory PV2/C_VIB_DRY/shared-KA boundary.

## 7. Physical Normal V1B load cell — active-region bias and impedance flatness OPEN

Design basis: `docs/AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_R0.1.md`  
Execution note: `reports/AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_EXECUTION_STATUS_R0.1.md`

- Candidate production parts: Central 2N5088, 247 kΩ / 100 kΩ base divider, 10 kΩ base series resistor, 1 kΩ emitter resistor, physical 100 µF series capacitor + 62 kΩ AC shunt, physical shared KA 820 Ω / 25 µF.
- Run 47147983919 (commit 9082bbf) corrected the measurement to differential PN2-to-KA AC injection and direct collector-current sensing. It measured 1.325031 mA collector current, VCE 0.1913 V, |Z| 56.522 kΩ at 1 kHz and 49.959 kΩ at 10 kHz. Low VCE means this is not accepted.
- Run 47148217512 (commit 9733120) used a 100 kH DC-only plate-bias feed fixture to force high collector headroom. It measured VCE 11.4689 V, collector current 1.341287 mA, |Z| 56.522 kΩ at 1 kHz and 49.958 kΩ at 10 kHz. This confirms high headroom but current is +1.256% and 10 kHz impedance is about 14.2% below the 58.194 kΩ reference. Not PASS.
- Latest test commit: `3bfc8b437b6e8dc8bd3d92b4af38891902917ca1`. It adds a physical 10 µF bypass capacitor from QB to ground to test bias-node AC stiffness and impedance flatness. Actions run 47148481457 was pending at the last inspection; inspect its artifact before further changes.
- The 100 kH feed, 1 Ω collector sense resistor, I_KA_BIAS and I_TEST are measurement-fixture instruments only, never production PCB components.
- **V1B remains OPEN.** Do not tune the shunt or build the V1A cell until the base-bypass result is inspected and the V1B electrical targets are met.
