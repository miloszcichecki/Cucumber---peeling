# CAB FENDER — restore point R0.8 — 2026-12-06

**Branch:** `cab-fender-twin-bassman`  
**Parent HEAD before this restore commit:** `ae3be26a682f49db5d30ba24083c016d3bb4a8fc`  
**Previous restore:** `RESTORE_POINT_R0.7_2026-12-06.md`

## 1. Scope

Exactly two independent cabinet-simulator paths:
- Fender Twin Reverb 2×12, Jensen C12N, open-back LF dipole reference.
- Tweed Bassman 5F6-A 4×10, Jensen P10R, provisional vented-box LF reference.

One central shared ±12 V / 0 V PSU/backplane. No microphone, room, axis, position, Marshall or other cabinet family.

## 2. Preserved work

- R0.4 low-frequency networks remain unchanged.
- R0.6 remains the previous accepted restore point and source of the LF reference and provisional acoustic data.
- R0.7 records the corrected normalized PEQ fit, the parallel MFB topology, rounded component candidates and analytical ideal-network results.
- New files from R0.7:
  - `CAB_FENDER_PEQ_PARALLEL_SYNTHESIS_R0.1.md`
  - `CAB_FENDER_PEQ_PARALLEL_AC_TEST_R0.1.cir`
  - `validate_peq_parallel_r01.py`

## 3. Reproducible validation workflow added

New file:
- `.github/workflows/cab-fender-peq-r01.yml`

The workflow is configured for pushes to `cab-fender-twin-bassman` affecting the R0.1 synthesis/deck/checker and for manual dispatch. It installs ngspice, runs the standard-library analytical checker, runs the combined AC deck and uploads logs/raw data.

**Execution status:** no GitHub Actions run was returned for the workflow commit at the time this restore point was created. Therefore the workflow and ngspice deck are present, but their remote execution is NOT VERIFIED. Do not mark the SPICE gate PASS.

## 4. Validation status

- **PASS — analytical ideal-network:** corrected PEQ fit and rounded MFB/summer/LP2 equations at 2,001 points, 20 Hz–20 kHz.
- **NOT RUN / NOT VERIFIED:** ngspice execution of the new combined deck.
- **NOT RUN:** real op-amp macromodels, ±12 V rail limits, headroom, GBW, noise, THD, stability, transients, tolerances and cross-branch coupling.
- **OPEN:** source/load contract and maximum signal level.
- **OPEN:** Bassman ported enclosure volume, port/end correction, port velocity and excursion.
- **NOT DONE:** final schematic, full BOM, 60 × 90 mm PCB, DRC, fabrication and prototype measurements.

## 5. Next work

1. Obtain a real ngspice run of `CAB_FENDER_PEQ_PARALLEL_AC_TEST_R0.1.cir` and reconcile it with the analytical checker.
2. Resolve any deck/topology discrepancy before selecting an op amp.
3. Select and validate a quad op amp against actual ±12 V common-mode, output swing, GBW/noise gain, load and stability requirements.
4. Run 1% resistor / 5% capacitor corners and full connected-path AC/phase/transient/headroom checks.
5. Freeze source/load and maximum signal-level contracts.
6. Only after these gates pass, complete the two-path schematic, THT BOM and 60 × 90 mm PCB.

**Release truth:** neither cabinet simulator is complete or fabrication-ready. No final BOM, schematic, PCB or manufacturing release exists at R0.8.
