# CAB FENDER — restore point R0.2

**Checkpoint date:** 2026-12-06  
**Branch:** `cab-fender-twin-bassman`  
**Latest confirmed project commit at checkpoint creation:** `83853b4ca19889fb22b0b687f8f424b8caa03fe0` (shared-power architecture update)  
**Scope lock:** exactly two cabinet paths in current development: Fender Twin Reverb 2×12 and Tweed Bassman 5F6-A 4×10. Do not start Marshall, SWR, microphone simulation, or Master circuitry in this workstream. Future microphone and Master cards are included only in the common power-system load budget and connector reservation.

## 1. User decisions that must survive chat restoration

1. Deliver two complete, independently working cabinet simulators: Twin Reverb 2×12 and Tweed Bassman 4×10.
2. Both channels may share the chassis supply and 0 V, but their audio signal paths remain independent.
3. The final device has **one central power supply for all cards**, not one PSU per card. It will power the two current cabinet cards plus future speaker-emulator cards, microphone-simulation cards and the Master card.
4. Provisional common analogue rails: +12 V / 0 V / −12 V. This is not a released PSU design. Size it for simultaneous worst-case load of all cards plus margin.
5. Every card receives local decoupling/filtering as needed; local decoupling is not a separate PSU.
6. Bench testing may use the user's 12 V plug-pack, but its DC/AC type, polarity and current rating are not yet confirmed. Do not assume one 12 V DC adapter creates ±12 V.
7. Do not claim a circuit or PCB is complete based only on ideal-op-amp transfer simulations.
8. User expects repository restore points and concrete engineering outputs, not repeated plans or progress narration.

## 2. Current repository artefacts

- `ACOUSTIC_MODEL_BASIS_R0.1.md`: currently labelled R0.3 in its body; provisional acoustic targets and model caveats.
- `DRIVER_ARRAY_MODELS_R0.1.md`: C12N 2× parallel and P10R 4× parallel electrical models.
- `DRIVER_ARRAY_IMPEDANCE_VALIDATION_R0.2.md`: driver-array impedance validation.
- `CAB_FENDER_DRIVER_ARRAYS_R0.1.cir`, `R0.2.cir`: array models/test decks.
- `CAB_FENDER_LOW_FREQUENCY_FILTERS_R0.4.cir`: current low-frequency network prototype.
- `LOW_FREQUENCY_FILTER_DESIGN_R0.1.md`: low-frequency topology, nominal values and ngspice validation record.
- `POWER_ARCHITECTURE_DECISION_R0.1.md`: updated to state one shared central PSU and common card distribution.
- `.github/workflows/cab-fender-ngspice.yml`: ngspice CI validation for driver arrays and low-frequency filters.

## 3. Verified versus provisional

### Verified within the stated model boundary
- Driver-array impedance deck and analytic spot checks were previously recorded as passing in GitHub Actions.
- Low-frequency filter deck R0.4 was previously recorded as passing the CI checks against its selected target checkpoints.
- These tests use idealized voltage-controlled op-amp sources; they validate only the linear component-network transfer functions at the measured frequencies.

### Still provisional / open
- Jensen response chart fits are hand-fitted source targets (about ±2 dB); not direct measurements.
- Twin open-back path length is generic (0.50 m), not measured from the exact cabinet.
- Bassman net volume 75.4 L, Fb 80 Hz, QL 7 and slot-port geometry are provisional; do not freeze cabinet/port construction dimensions.
- Full midrange/presence/breakup shaping and high-frequency roll-off are not designed or validated.
- Full-band response of either complete channel is not yet demonstrated.
- Real op-amp macromodel, ±12 V operating point, common-mode range, output swing, noise, distortion, finite-GBW, stability and capacitive-load checks are open.
- Full tolerance/corner verification is open; do not present the earlier reported Monte Carlo screening as a final worst-case proof.
- No released full schematic, complete BOM, verified PCB layout, or fabrication package exists yet.
- Common PSU current budget, connector/backplane pinout, copper/return design and PSU circuit are open pending full card inventory and current estimates.

## 4. Exact low-frequency starting point (do not restart or silently alter)

### Twin Reverb 2×12
- HP1: R = 31.0 kΩ, C = 47 nF (nominal 109.23 Hz).
- Unity buffer between HP1 and HP2.
- HP2 Sallen-Key high-pass: R1 = R2 = 63.4 kΩ; C1 = C2 = 22 nF; Rf = 102 kΩ; Rg = 100 kΩ; nominal Q ≈ 1.0204, fc ≈ 114.11 Hz.
- Level trim prototype: series 9.09 kΩ, shunt 10 kΩ, 100 kΩ load.
- Intended low-frequency model: generic open-back dipole envelope plus C12N free-air resonance.

### Tweed Bassman 4×10
- Two MFB high-pass sections, inverting twice:
  - A: C1=C2=C3=56 nF; R1=5.70 kΩ; R2=640 kΩ; nominal fc≈47.055 Hz, Q≈3.532.
  - B: C1=C2=C3=33 nF; R1=3.43 kΩ; R2=249 kΩ; nominal fc≈165.029 Hz, Q≈2.840.
- Intended low-frequency model: Small fourth-order vented-box response. Do not cascade a separate free-air P10R resonance on top of it.

## 5. Immediate continuation point

Continue from the existing R0.4 low-frequency deck. Do not redo driver-array calculations or the already completed low-frequency spot-checks unless a new change invalidates them.

Next engineering tasks, in order:
1. Reconcile the exact acoustic target table with the low-frequency deck target vectors and document the normalization/reference convention. The current report's acoustic table and low-frequency comparison table differ at several checkpoints; do not hide the discrepancy.
2. Derive and implement the remaining midrange/presence/breakup and high-frequency roll-off networks separately for Twin and Bassman. Use the existing source-backed chart-fit features as provisional targets; do not import microphone, room, axis or placement effects.
3. Combine each complete channel with its R0.4 low-frequency block and run dense full-band ngspice AC sweeps (20 Hz–20 kHz), compare against target curves, report peak errors and 1 kHz level.
4. Replace ideal op-amp elements with real candidate manufacturer macromodels; validate operation on the shared ±12 V rails and check common-mode, swing, stability, noise and distortion.
5. Run realistic tolerance/corner and transient/level tests; preserve separate per-channel gain calibration so 1 kHz matching does not flatten the cabinet voicing.
6. Only after both full signal paths pass, produce complete schematic, THT-oriented BOM, board connector/power pinout, 60 × 90 mm PCB placement/routing and manufacturing outputs.
7. In parallel, maintain a single shared PSU architecture document and reserve card-distribution capacity for the future microphone and Master cards; do not design separate PSUs.

## 6. Restore instruction

On a new conversation, first read this file and the listed current artefacts from branch `cab-fender-twin-bassman`. Confirm the actual branch HEAD before writing. Continue at section 5, not from project start. Preserve all prior files and commits. Record a new restore point whenever a major design gate is passed or a material architectural decision is made. Do not call either cabinet complete until its full-band circuit, real-device tests, tolerances, output interface and build package are all closed.
