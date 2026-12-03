# AB763 discrete implementation checkpoint — 2026-12-03 R0.2

> **Architecture supersession (2026-12-03):** The high-voltage cascode path described in this historical checkpoint/gate is no longer the semiconductor product direction. The final product is tube-free and uses one common symmetric low-voltage supply pair, with nominal voltage selected by full-connected comparison. Do not continue HV-cascode work to connect 2N5088 cells to factory PN1/PN2. Preserve the isolated ±15 V load-cell measurements as local port-characterization evidence only. See [common power architecture decision](AB763_SEMICONDUCTOR_POWER_ARCHITECTURE_DECISION_R0.1.md) and [V2B cascade brief](AB763_V2B_CASCADE_DESIGN_BRIEF_R0.1.md). The factory tube-reference model remains unchanged.

**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `main`  
**Checkpoint status:** V1A/V1B isolated 15 V characterization gates PASS; direct factory-node connection BLOCKED by 2N5088 VCEO; high-voltage cascode redesign OPEN.  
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

1. **Resolve high-voltage compatibility before any connected V1A/V1B integration.** M-034 factory DC operating points are PN1=270.549640 V, PN2=276.549742 V and D=409.013943 V. The C1 physical cells use Central 2N5088 (VCEO=30 V) and were tested only with a 15 V plate-feed fixture. They must not be directly connected to PN1/PN2.
2. Design and validate the high-voltage cascode with THT-first parts. The leading candidate is Sanken 2SC4304 (ACTIVE, TO-220F THT, VCEO=800 V, published DC SOA) as a single common-base device above the existing 2N5088; nominal dissipation estimate is ~0.35 W per cell. Its SOA plot bottoms at 5 mA and hFE data at 0.7 A, so the 1.3–1.4 mA target is outside the directly characterized range: model uncertainty and low-current behavior must be resolved. Simulate startup/signal stress, VCE margin, DC SOA, thermal derating, leakage, base bias and AC impedance. BUX87 (450 V VCEO) is a THT fallback only; a two-device stack may be studied if the 2SC4304 route fails. DSSHV8560E (600 V NPN, SOT223) remains SMD comparison-only. See `docs/AB763_HV_CASCODE_THT_COMPONENT_POLICY_AND_CANDIDATE_SCREEN_R0.1.md`. Do not select any device yet.
3. Re-run V1A and V1B quantitative acceptance in the actual factory 100 kΩ plate-feed / 409 V environment, using the real factory cathode nodes and physical 47 nF / 220 kΩ Normal MIX branch. Preserve the original Normal tone-stack and three-terminal pots.
4. Only after both high-voltage-compatible cells pass, integrate them with retained Vibrato shared-node loading, KN1 1.5 kΩ / 25 µF and shared KA 820 Ω / 25 µF. KA current in the production circuit must come from the physical V2B stage, not a fixture source.
5. Compare the connected MIX magnitude/phase and DC nodes with accepted M-030/M-034 data. Reuse accepted references; do not repeat original tube measurements.
6. Build a physical reverb load equivalent from accepted M-033 V3/V4A targets, then proceed to the corrected V2B C2 candidate at PV2 → factory 20 nF C_VIB_DRY → connected dry/reverb boundary.
7. Reuse existing tube two-port and M-036 data. Run only the minimum candidate DC, AC/Zin/Zout, and 100/250 mV large-signal tests needed for decisions. Keep the passive tone stack and its real three-terminal pots unchanged.

## 6. THT assembly/serviceability requirement

The user cannot solder SMD and requires THT mounting for discrete parts wherever practical. Resistors, capacitors, diodes, transistors and other discrete components should be THT. ICs may be SMD only when pre-mounted on adapters with THT pins; do not require direct SMD soldering by the user. Apply this to candidate selection, BOM, footprints and PCB serviceability. The BUX87 candidate is TO-126 THT; DSSHV8560E SOT-223 is not the preferred production choice.

## 7. Important invalid-result warning

The standalone V2B C1 workflow run is an invalid fixture. Do not quote its gain, THD, impedance or headroom numbers as V2B candidate performance. The corrected V2B candidate must be built against the factory PV2/C_VIB_DRY/shared-KA boundary.

## 8. Physical Normal V1B C1 — isolated 15 V characterization PASS; high-voltage use BLOCKED

Design basis: `docs/AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_R0.1.md`  
Execution evidence: `reports/AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_EXECUTION_STATUS_R0.1.md`

- Accepted physical parts: Central 2N5088, R_BIAS_TOP 249 kΩ, R_BIAS_BOTTOM 100 kΩ, R_BASE_SER 10 kΩ, C_BIAS_BYP 10 µF, R_E 1 kΩ, C_RP_AC 100 µF + R_RP 59.6 kΩ, shared KA 820 Ω / 25 µF.
- Quantitative run [47148999131](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47148999131) passed on the official Central 2N5088 model. Collector current 1.328539 mA (+0.294% vs 1.324642 mA); |Z| 58.1379 kΩ at 100 Hz, 58.1331 kΩ at 1 kHz, 57.9449 kΩ at 10 kHz; phase +0.000097°, −0.007845°, −0.079153°; VCE 11.4922 V.
- Workflow enforces current ±1.0%, impedance ±0.5%, phase ±0.1° and VCE >= 2.0 V. All criteria passed.
- The 100 kH plate feed, I_KA_BIAS, 1 Ω collector sense resistor and differential I_TEST are fixture instruments only, never production PCB components.
- **V1B isolated 15 V characterization is PASS only.** It is not approved for direct factory plate-node connection.

## 9. Physical Normal V1A C1 — isolated 15 V characterization PASS; high-voltage use BLOCKED

Design basis: `docs/AB763_NORMAL_V1A_PHYSICAL_LOAD_CELL_C1_R0.1.md`  
Execution evidence: `reports/AB763_NORMAL_V1A_PHYSICAL_LOAD_CELL_C1_EXECUTION_STATUS_R0.1.md`

- Accepted physical parts: Central 2N5088, R_BIAS_TOP 252 kΩ, R_BIAS_BOTTOM 100 kΩ, R_BASE_SER 10 kΩ, C_BIAS_BYP 10 µF, R_E 1 kΩ, C_RP_AC 100 µF + R_RP 58.4 kΩ, original KN1 1.5 kΩ / 25 µF.
- Quantitative run [47149451419](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47149451419) passed on the official Central 2N5088 model. Collector current 1.383072 mA (−0.114% vs 1.384643 mA); |Z| 56.9691 kΩ at 100 Hz, 56.9644 kΩ at 1 kHz, 56.7874 kΩ at 10 kHz; phase +0.000092°, −0.007684°, −0.077532°; VCE 11.5371 V.
- Workflow enforces current ±1.0%, impedance ±0.5%, phase ±0.1° and VCE >= 2.0 V. All criteria passed.
- The 100 kH plate feed, 1 Ω collector sense resistor and differential I_TEST are fixture instruments only, never production PCB components.
- **V1A isolated 15 V characterization is PASS only.** It is not approved for direct factory plate-node connection.
- Next gate is the high-voltage cascode/load-stack design and validation described in `docs/AB763_NORMAL_V1A_V1B_HV_CASCODE_DESIGN_GATE_R0.1.md`. Only after that gate passes may connected Normal/Vibrato integration begin.

## 10. High-voltage compatibility audit — C1 direct connection BLOCKED

Audit: `reports/AB763_NORMAL_V1A_V1B_HIGH_VOLTAGE_COMPATIBILITY_AUDIT_R0.1.md`  
Design gate: `docs/AB763_NORMAL_V1A_V1B_HV_CASCODE_DESIGN_GATE_R0.1.md`

- Accepted M-034 baseline run [47122762275](https://github.com/miloszcichecki/Cucumber---peeling/actions/runs/47122762275), artifact 15729138129, was downloaded and inspected. It confirms PN1=270.549640 V, PN2=276.549742 V, KN1=2.076965 V, KA=2.172413 V and rail D=409.013943 V.
- Central 2N5088 used in both C1 cells is rated VCEO=30 V. C1 standalone tests use a 15 V plate feed and local VCE≈11.5 V. They cannot qualify direct connection to PN1/PN2.
- Preserve the numerical isolated-cell results as characterization evidence only. They are **not production-ready high-voltage load cells** and do not close connected integration.
- Do not connect C1 devices directly to the factory plate nodes. A high-voltage cascode/load-stack must first protect the 2N5088 and pass voltage, SOA, thermal, power and AC impedance checks.
- Diodes DSSHV8560E (600 V NPN, SOT223) is a research candidate only; no accepted SPICE model, linear SOA decision or thermal PCB validation exists yet.
- **Current gate:** isolated low-voltage V1A/V1B characterization PASS; high-voltage applicability BLOCKED; connected physical Normal/Vibrato integration OPEN.
