#!/usr/bin/env python3
"""Compare ngspice R0.4 full-cascade AC measurements with independent equations."""
import math, re, sys
import validate_full_cascade_r04 as v
log=open(sys.argv[1],encoding="utf-8",errors="replace").read()
bad=re.search(r"(?im)(Error:|Fatal error|unknown device|no such vector|singular matrix|Timestep too small)",log)
if bad:
    raise SystemExit("FAIL: ngspice reported "+bad.group(0))
freqs=(20,40,50,70,80,97,100,150,200,500,1000,1500,2000,3000,4000,6000,8000,10000,20000)
cases=(
 ("TWIN","twin",v.twin_lf,v.TWIN_BRANCHES,(2210.0,10e-9,10000.0,5360.0),5982.0,10000.0),
 ("BASSMAN","bass",v.bass_lf,v.BASS_BRANCHES,(2610.0,10e-9,10000.0,5110.0),5620.0,10000.0),
)
for label,prefix,lf,branches,lp,rfb,rdry in cases:
    worst=(0.0,None,None,None)
    for f in freqs:
        key=f"{prefix}_{f}hz"
        if f==1000: key=f"{prefix}_1k"
        m=re.search(rf"(?im)^\\s*{key}\\s*=\\s*([0-9.eE+-]+)",log)
        if not m:
            raise SystemExit(f"FAIL: missing ngspice measurement {key}")
        actual=float(m.group(1))
        expected=abs(lf(f)*v.upper_circuit(f,branches,lp,rfb,rdry))
        err=abs(actual-expected)/max(expected,1e-30)
        if err>worst[0]: worst=(err,f,actual,expected)
    print(f"{label}: max SPICE-vs-equation magnitude deviation {100*worst[0]:.4f}% at {worst[1]} Hz")
    if not math.isfinite(worst[0]) or worst[0] > 0.005:
        raise SystemExit(f"FAIL: {label} SPICE/analytic mismatch exceeds 0.5%")
if "No. of Data Rows : 301" not in log:
    raise SystemExit("FAIL: expected 301-point 20 Hz..20 kHz AC sweep")
print("PASS: both complete R0.4 cascades agree with independent equations at all 19 measured frequencies.")
