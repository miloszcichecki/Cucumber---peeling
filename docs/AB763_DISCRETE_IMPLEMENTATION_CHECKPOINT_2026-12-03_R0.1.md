# AB763 discrete implementation checkpoint — 2026-12-03 R0.1

**Repository:** `miloszcichecki/Cucumber---peeling`  
**Branch:** `main`  
**Checkpoint commit before this file:** `66f3921f1659870772c37446bc3c8617f1b4e24e`  
**Purpose:** restore the exact current state without repeating closed tube-reference measurements.

## 1. Binding user requirements

- Reproduce the original Fender passive tone-stack topology. It is not a tube stage. Do not redesign or simplify it.
- Bass, Treble, Mid and Volume controls must be actual three-terminal physical potentiometers with the selected resistance/taper/wiper model. Never replace a pot with fixed resistors or a frozen divider.
- The product has two physical guitar inputs labelled **NORMAL** and **HIGH**. Preserve their original input/jack differences; do not collapse them into one input.
- The discrete implementation and every load equivalent intended to remain in the product must contain only real physical PCB components. No ideal buffers, dummy devices, ideal current sources, controlled sources, artificial loads or placeholder models may appear in a claimed production circuit.
- Test sources, current-injection elements and other instruments are allowed only in separate measurement fixtures and must be clearly separated from the production netlist.
- The Normal channel signal path and spring-reverb wet transfer may be omitted, but their electrical loading on retained Vibrato stages/shared nodes must be preserved by **physical transistor/resistor/capacitor networks**, not by the ideal behavioural equivalents currently used in reference-only M-030/M-033 fixtures.
- Preserve the original Vibrato dry path and all relevant loading. The V2B output boundary is PV2 → factory 20 nF C_VIB_DRY → connected Vibrato dry/reverb network. It is not a 100 nF / 220 kΩ phase-inverter interface.
- Shared cathode node KA retains the factory 820 Ω / 25 µF network and the omitted Normal V1B loading must be physically represented.
- The user's second private GitHub repository is optional and has not been consulted; do not guess its name.

## 2. Accepted original-reference work — reuse, do not repeat

- M-030: Normal-channel load-only equivalent accepted at reference level. It uses ideal current sinks and AC conductances for analysis, not a physical PCB implementation. Targets:
  - V1A: 1.384643 mA DC, 56.958 kΩ incremental plate/cathode resistance.
  - V1B: 1.324642 mA DC, 58.194 kΩ incremental plate/cathode resistance.
  - Retain model interelectrode capacitances and the 47 nF / 220 kΩ MIX branch.
  - Shared KA: 820 Ω / 25 µF.
- M-033: reverb load-only equivalent accepted at reference level, with V3 parallel 12AT7 current 3.962871 mA, rp 16.066 kΩ parallel, gm 2.406133 mS total; V4A current1.324642 mA, rp58.194k, gm1.684227mS. This uses behavioural sources in the analysis fixture and is not a PCB implementation.
- M-034: combined Normal/reverb reference-equivalent integration PASS. Max DC node difference1 µV, max magnitude0.0002204 dB, max phase0.0000132°. This closes reference analysis, not the physical load-equivalent design.
- M-035: tremolo Speed/Intensity nominal range tests complete; optical neon/LDR model remains behavioural and is not a physical component validation.
- M-036: V2A large-signal reference sweep completed with the corrected deck; use the accepted 100/250 mV data. Do not rerun without a specific decision need.
- V2A and V2B original two-port reports already exist. Reuse their AC gain, Zin and Zout targets; do not repeat original tube sweeps.

## 3. V2A discrete candidate status

### C1 — direct gain replacement rejected

Report: [AB763_V2A_DISCRETE_C1_RESULTS_R0.1.md](../reports/AB763_V2A_DISCRETE_C1_RESULTS_R0.1.md)

- Physical candidate used TI OPA1655ID and official Central 2N5088 model, actual physical passive tone stack and physical CTS pot models.
- Small-signal 1 kHz gain and impedance magnitudes were close to the tube reference.
- It failed large-signal fidelity: THD 4.44% at100 mVpk versus0.425% tube reference; 26.84% at250 mVpk versus1.068%, with severe compression.
- **Do not use C1 as a direct V2A replacement.**

### C2 — promising lower-gain pre-TMB candidate, local result only

Design basis: [AB763_V2A_DISCRETE_CANDIDATE_C2_R0.1.md](AB763_V2A_DISCRETE_CANDIDATE_C2_R0.1.md)  
Results: [AB763_V2A_DISCRETE_C2_RESULTS_R0.1.md](../reports/AB763_V2A_DISCRETE_C2_RESULTS_R0.1.md)

- Uses TI OPA1655ID + official Central 2N5088, physical components and original passive Fender TMB/Volume topology.
- C2 gain approximately10.007 V/V; input impedance1.9746 MΩ; output impedance26.913 kΩ at1 kHz.
- THD0.2237% at100 mVpk and0.6166% at250 mVpk, with no severe compression.
- Physical 1 MΩ +105 pF C0G V2B input load was included. With this load, the TMB/Volume transfer at1 kHz agrees with the tube reference to about0.2%.
- C2 deliberately reduces V2A gain by about13.2 dB. The following physical V2B stage must recover the missing gain; target approximately271.9 V/V loaded at1 kHz.
- C2 results are a **local port-boundary candidate result**, not a full-connected PASS. Physical Normal/reverb loading and the complete dry path still need integration.

## 4. V2B candidate correction

- The first standalone V2B C1 deck/workflow was invalidated. It used the wrong 100 nF /220 kΩ PI output interface, omitted shared cathode node KA, and omitted the full connected dry/reverb downstream load. Workflow run success did not validate the circuit.
- Invalidation: [AB763_V2B_DISCRETE_C1_FIXTURE_INVALIDATION_R0.1.md](../reports/AB763_V2B_DISCRETE_C1_FIXTURE_INVALIDATION_R0.1.md)
- Old C1 design doc is explicitly marked superseded.
- Correct design basis: [AB763_V2B_DISCRETE_CANDIDATE_C2_R0.1.md](AB763_V2B_DISCRETE_CANDIDATE_C2_R0.1.md)
- Factory boundary: GV2/PV2, 20 nF C_VIB_DRY, complete connected Vibrato dry/reverb load for H(f); for Zout disconnect C_VIB_DRY/downstream load; preserve KA 820 Ω/25 µF and Normal V1B loading.
- Original V2B two-port targets at1 kHz: H59.810 V/V; Zin824.629 kΩ∠−32.94°; Zout36.622 kΩ∠−3.54°. At10 kHz H58.064 V/V, Zin150.026 kΩ∠−70.74°, Zout28.967 kΩ∠−18.05°.
- **No V2B discrete candidate result is accepted yet.**

## 5. Immediate next work

1. Design the omitted Normal V1A/V1B loading as a physical transistor/resistor/capacitor circuit using M-030 targets. No ideal current sources or controlled sources in the PCB netlist.
2. Design a physical reverb load equivalent from M-033 targets (V3/V4A) that preserves the dry path loading with the wet tank transfer omitted. Do not copy ideal behavioural gm/current sources into the PCB.
3. Preserve physical KA 820 Ω /25 µF shared network and connect the physical Normal load equivalent at the correct shared nodes.
4. Only then build the V2B discrete candidate into the accepted full-connected R0.8 Vibrato fixture with factory 20 nF C_VIB_DRY and the physical downstream dry/reverb load.
5. Reuse existing tube two-port and M-036 data. Run only the minimum candidate DC, AC/Zin/Zout, and 100/250 mV large-signal tests needed for the design decision.
6. Keep the passive tone stack and its real pots unchanged.

## 6. Important invalid-result warning

The standalone V2B C1 workflow run is an invalid fixture. Do not quote its gain, THD, impedance or headroom numbers as V2B candidate performance. The corrected physical V2B candidate must be built against the factory PV2/C_VIB_DRY/shared-KA boundary.


## 7. Physical Normal V1B load-cell test — corrected execution pending

Design basis: [AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_R0.1.md](AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_R0.1.md)  
Execution note: [AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_EXECUTION_STATUS_R0.1.md](../reports/AB763_NORMAL_V1B_PHYSICAL_LOAD_CELL_C1_EXECUTION_STATUS_R0.1.md)

- Current physical candidate: Central 2N5088, 247 kΩ / 100 kΩ base divider, 10 kΩ base resistor, 1 kΩ emitter resistor, physical 100 µF series capacitor + 62 kΩ AC shunt, and physical shared KA 820 Ω / 25 µF.
- The earlier successful runs 47143207993 / 47143217080 are stale for the corrected topology: their artifact includes 0.1959 mA DC through the old DC-connected 62 kΩ shunt. Do not use those values for acceptance.
- Corrected SPICE deck fixed the escaped newline and workflow checks are strict. Commits: `e62bac93788f23872ecad57b157866bb5f25f277` / `a1a573d8ed297375f27b066e522cd83ffc15594d`.
- No corrected-deck Actions run is available yet. **V1B physical load cell remains OPEN.** Do not build another V1B candidate until the corrected run is inspected.
- External DC current sources and 1 A AC injection are measurement-fixture instruments only, never production PCB components.
