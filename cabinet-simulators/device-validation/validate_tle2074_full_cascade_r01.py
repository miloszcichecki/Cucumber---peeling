#!/usr/bin/env python3
"""Diagnostic full-cascade AC check using TI SLOJ114 Level-2 TLE2074 channels."""
from pathlib import Path
import math, re, sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import validate_full_cascade_r04 as ideal

log=Path(sys.argv[1]).read_text(encoding="utf-8",errors="replace")
bad=re.search(r"(?im)(Error:|Fatal error|unknown device|no such vector|singular matrix|Timestep too small)",log)
if bad:
    raise SystemExit("FAIL: ngspice reported "+bad.group(0))
freqs=(20,40,50,70,80,97,100,150,200,500,1000,1500,2000,3000,4000,6000,8000,10000)
cases=(
 ("TWIN","twin",ideal.twin_lf,ideal.TWIN_BRANCHES,(2210.0,10e-9,10000.0,5360.0),5982.0,10000.0),
 ("BASSMAN","bass",ideal.bass_lf,ideal.BASS_BRANCHES,(2610.0,10e-9,10000.0,5110.0),5620.0,10000.0),
)
all_errors=[]
for label,prefix,lf,branches,lp,rfb,rdry in cases:
    worst=(0.0,None,None,None)
    for f in freqs:
        key=f"{prefix}_{f}hz"
        if f==1000: key=f"{prefix}_1k"
        m=re.search(rf"(?im)^\s*{key}\s*=\s*([0-9.eE+-]+)",log)
        if not m:
            raise SystemExit(f"FAIL: missing device-model measurement {key}")
        actual=float(m.group(1))
        expected=abs(lf(f)*ideal.upper_circuit(f,branches,lp,rfb,rdry))
        if not math.isfinite(actual) or actual<=0:
            raise SystemExit(f"FAIL: invalid {label} output at {f} Hz: {actual}")
        error_db=20.0*math.log10(actual/expected)
        all_errors.append(abs(error_db))
        if abs(error_db)>worst[0]:
            worst=(abs(error_db),f,actual,expected)
    print(f"{label}: max |TI-model vs ideal|={worst[0]:.4f} dB at {worst[1]} Hz; measured={worst[2]:.6g} V/V; ideal={worst[3]:.6g} V/V")
    if worst[0]>1.0:
        raise SystemExit(f"FAIL: {label} device-model deviation exceeds 1.0 dB screening limit")
if "No. of Data Rows : 301" not in log:
    raise SystemExit("FAIL: expected 301-point 20 Hz..20 kHz AC sweep")
print(f"PASS: 20 one-channel TI SLOJ114 Level-2 instances execute at +/-12 V; maximum measured deviation={max(all_errors):.4f} dB.")
print("LIMIT: this is small-signal AC screening only; no package crosstalk, phase-margin, nonlinear, noise, thermal or hardware release is implied.")
