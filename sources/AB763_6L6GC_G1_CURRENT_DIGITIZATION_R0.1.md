# 6L6GC forward G1-current curve digitization — R0.1

**Date:** 2026-12-03  
**Repository/branch:** `miloszcichecki/Cucumber---peeling` / `main`  
**Primary source:** Tung-Sol Electric Inc., 6L6GC TENTATIVE DATA, 1960-04-01, plate #5819, page 9, upper graph.  
**Source scan:** https://frank.pocnet.net/sheets/127/6/6L6GC.pdf#page=9  
**Graph conditions:** heater 6.3 V; screen grid Ec2 = 400 V; G1 curves Ec1 = +4, +8, +12, +16, +20 V; axes 0–1000 V plate and 0–30 mA G1 current.

## Digitized operating-point slice

The CSV records a manual visual digitization at **Vp = 459 V**, selected because the integrated R0.7 VIBRATO model's output-tube plate/screen averages are approximately 459 V. The graph's screen condition remains **400 V**; this is not a 459 V screen-current curve.

| G1 voltage | Digitized G1 current | Estimated reading uncertainty |
|---:|---:|---:|
| +4 V | 6.0 mA | ±0.7 mA |
| +8 V | 10.1 mA | ±0.7 mA |
| +12 V | 15.5 mA | ±0.7 mA |
| +16 V | 20.6 mA | ±0.7 mA |
| +20 V | 26.2 mA | ±0.7 mA |

The uncertainty is an engineering estimate covering scan line thickness, graph-grid calibration and visual line-centre selection. These are **digitized graph readings**, not manufacturer tabulated values or direct measurements on a physical tube.

## Engineering disposition

- **PASS — source identity and operating conditions:** correct 6L6GC forward G1-current graph found.
- **PROVISIONAL — one-point plate-voltage slice:** the five positive-G1 readings above are suitable as an initial calibration anchor at Vp ≈ 459 V, Ec2 = 400 V.
- **OPEN — full two-dimensional curve digitization:** the complete five curves versus plate voltage must be digitized over the actual output-stage plate swing before a general G1 branch can be fitted.
- **OPEN — screen-voltage transfer:** the integrated R0.7 screen condition is ≈459 V, while the source graph is Ec2=400 V. Do not scale linearly or extrapolate to 459 V without an independent source or validation.
- **OPEN — model validation:** no G1 branch has been added to `models/6l6gc.inc`; canonical R0.7 circuits remain unchanged.
- Do not infer G1 current at non-positive G1 voltage from this graph. Do not extrapolate beyond +20 V. Keep G2 screen current as a separate branch.

## Next necessary measurement

Digitize the same five curves at plate-voltage slices spanning the actual R0.7 plate swing (not another full-amplifier sweep), preserving per-point reading uncertainty. Only then fit and validate a provisional G1-current branch at Ec2=400 V. The 459 V screen applicability check remains a separate acceptance item.
