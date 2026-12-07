#!/usr/bin/env python3
"""Check TI TLE2074 full-cascade transient swing/headroom and small-signal tracking."""
from pathlib import Path
import math,re,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import validate_full_cascade_r07 as v
log=Path(sys.argv[1]).read_text(encoding="utf-8",errors="replace")
amp=float(sys.argv[2]); freq=float(sys.argv[3]); rail_limit=float(sys.argv[4]); gain_tol=float(sys.argv[5])
bad=re.search(r"(?im)(Error:|Fatal error|unknown device|no such vector|singular matrix|Timestep too small)",log)
if bad: raise SystemExit("FAIL: ngspice reported "+bad.group(0))
nodes=("TWBUF","TWHP2","TWSPLIT","TWINV","T1","T2","T3","T4","TWSUM","TWIN",
       "BASSBUF","BASSHP2","BASSOUT","BASSINV","B1","B2","B3","B4","BASSSUM","BASS")
peaks=[]
values={}
for node in nodes:
    pair=[]
    for suffix in ("MAX","MIN"):
        key=f"{node}_{suffix}"
        m=re.search(rf"(?im)^\s*{key}\s*=\s*([0-9.eE+-]+)",log)
        if not m: raise SystemExit(f"FAIL: missing transient measurement {key}")
        value=float(m.group(1))
        if not math.isfinite(value): raise SystemExit(f"FAIL: non-finite transient measurement {key}")
        pair.append(value)
    peak=max(abs(pair[0]),abs(pair[1]))
    peaks.append((peak,node,pair[0],pair[1]))
    values[node]=pair
worst=max(peaks)
print(f"Input {amp:g} Vpk @ {freq:g} Hz: highest internal/output peak={worst[0]:.4f} V at {worst[1]}")
print(f"  worst-node max/min = {worst[2]:+.4f}/{worst[3]:+.4f} V; swing limit={rail_limit:.2f} V")
if worst[0]>=rail_limit: raise SystemExit(f"FAIL: {worst[1]} reaches transient headroom limit")
for label,which,node in (("TWIN","TW","TWIN"),("BASSMAN","BA","BASS")):
    mx,mn=values[node]
    pp=mx-mn
    h=abs(v.twin_lf(freq)*v.upper_circuit(freq,v.TWIN_BRANCHES,(2210.0,2210.0,10e-9,10e-9,10500.0,5110.0),6190.0,10000.0)) if which=="TW" else abs(v.bass_lf(freq)*v.upper_circuit(freq,v.BASS_BRANCHES,(2640.0,2610.0,10e-9,10e-9,10000.0,5110.0),5560.0,10000.0))
    expected_pp=2.0*amp*h*v.OUTPUT_DIVIDER
    error=abs(pp-expected_pp)/expected_pp
    print(f"  {label}: measured Vpp={pp:.5f}; linear prediction={expected_pp:.5f}; deviation={100*error:.3f}%")
    if error>gain_tol: raise SystemExit(f"FAIL: {label} transient amplitude deviates from linear AC prediction")
print("PASS: transient outputs remain inside the specified swing margin and track the linear AC prediction.")
