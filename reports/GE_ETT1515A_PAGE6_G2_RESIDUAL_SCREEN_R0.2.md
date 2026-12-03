# GE ET-T1515A page-6 G2 residual screening with Va placement uncertainty — R0.2

Date: 2026-12-03  
Branch: main  
Source: General Electric 6L6-GC, ET-T1515A, 3-59, page 6, lower graph **AVERAGE SCREEN CHARACTERISTICS**, drawing K-55611-TD58-7  
Source PDF: https://frank.pocnet.net/sheets/093/6/6L6GC.pdf  
Input data: `sources/AB763_6L6GC_GE_ETT1515A_PAGE6_G2_DIGITIZATION_R0.1.csv`  
Validator: `scripts/validate_6l6gc_ge_page6_digitization.py`  
Canonical baseline: `models/6l6gc.inc` — unchanged

## Scope

This is a numerical residual screen for the existing 48 provisional manual graph reads. It adds first-order propagation of the stated horizontal placement uncertainty (±5 V) through the local slope of each digitized curve. It is not a new digitization, not a statistical confidence interval, and not a physical-model acceptance test.

The source PDF was inspected at page 6 and the corresponding comparison graphs on pages 4 and 7. Those two pages provide potential same-manufacturer cross-checks at Ec2=250 V and Ec2=400 V, respectively. Their curves have **not** yet been independently digitized point-by-point; no cross-page numeric agreement is claimed in this report.

## Method

For each Ec2 curve, estimate dIg2/dVa from the six-point grid using one-sided endpoint and centered interior finite differences. Combine the stated vertical graph-reading uncertainty and propagated horizontal placement uncertainty as a screening scale:

`u_eff = sqrt(u_I^2 + ((dI/dVa) u_Va)^2)`

For each point, residual is canonical-model prediction minus provisional GE graph read. Compute:
- unweighted mean and RMS residual;
- inverse-variance weighted mean and RMS using `u_eff`;
- largest absolute normalized residual `|r|/u_eff`.

The inverse-variance figures are descriptive weighting only. The source bounds are not documented as Gaussian 1-sigma errors, and the digitization uncertainty is provisional.

## Results

Using all 48 points:
- Mean signed residual: **−2.308 mA**.
- Unweighted RMS residual: **3.731 mA**.
- First-order propagated screening scale: **0.750–0.843 mA**.
- Screening-weighted mean residual: **−2.209 mA**.
- Screening-weighted RMS residual: **3.561 mA**.
- Largest `|r|/u_eff`: **16.04**, at **Va=100 V, Ec2=400 V**.
- At that point: model **24.674 mA**, provisional graph read **38.2 mA**, residual **−13.526 mA** and `u_eff` **0.843 mA**.

The result reinforces a structural mismatch: the canonical Bg2 equation is independent of plate voltage, whereas the GE page-6 screen-current curves decrease with increasing Va. The large residual is not explained by the currently stated graph-reading and Va-placement bounds, but the manual point reads still require independent raster review.

## Disposition

- 48-point grid, duplicate and monotonicity checks: **PASS** (data integrity only).
- Va-placement uncertainty propagation: **IMPLEMENTED** (first-order screening approximation).
- Numerical residual screen: **COMPLETE**.
- Physical 6L6GC G2 equation validation: **OPEN**.
- High-resolution point-coordinate re-digitization of page 6: **OPEN**.
- Page-4 Ec2=250 V cross-check: **OPEN**.
- Page-7 Ec2=400 V cross-check: **OPEN**.
- Formal uncertainty model / confidence statement: **OPEN**.
- Independent non-GE manufacturer validation: **OPEN**.
- Canonical `models/6l6gc.inc`, `KG2`, and all canonical R0.7/R0.8 data: **UNCHANGED**.
- No fit, no Va term, and no experimental model promotion performed.

## Next work

1. Re-digitize page-6 points from a retained high-resolution raster, storing raw pixel coordinates and calibration landmarks per point.
2. Independently digitize the Ec2=250 V page-4 screen-current curve and Ec2=400 V page-7 screen-current curve using separate page-specific calibrations.
3. Compare only the overlapping curves and quantify source-internal consistency before revising any uncertainty bounds.
4. Only after point-level review, create a separate experimental coupled-current branch and test it against all available fixed-Va transfer and multi-Va curves. Do not edit the canonical model or tune `KG2` from the provisional extraction.
