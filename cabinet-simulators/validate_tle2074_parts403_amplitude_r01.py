#!/usr/bin/env python3
"""Summarize TLE2074 archival-model transient amplitude and load sweep."""
from pathlib import Path
import math,re,sys
s=Path(sys.argv[1]).read_text(errors="replace")
if re.search(r"(?i)(Error:|Fatal error|unknown device|no such vector|singular matrix|Timestep too small)",s):
 raise SystemExit("FAIL: ngspice error in TLE2074 amplitude/load sweep")
def v(k):
 m=re.search(rf"(?im)^\s*{k}\s*=\s*([0-9.eE+-]+)",s)
 if not m: raise SystemExit(f"FAIL: missing {k}")
 x=float(m.group(1))
 if not math.isfinite(x): raise SystemExit(f"FAIL: non-finite {k}")
 return x
amps=[0.1,0.5,1,2,4,6,8,10,10.5]
for i,a in enumerate(amps,1):
 n=f"{i:02d}"; hi=v(f"A{n}_MAX"); lo=v(f"A{n}_MIN"); gain=(hi-lo)/(2*a)
 print(f"INPUT={a:.3f} Vpk OUT={hi:+.4f}/{lo:+.4f} Vpk-equivalent GAIN={gain:.5f}")
for n in ("L100K","L10K","L2K","L1K"):
 hi=v(f"{n}_MAX"); lo=v(f"{n}_MIN"); gain=(hi-lo)/2
 print(f"LOAD={n[1:]} ohm OUT={hi:+.4f}/{lo:+.4f} V GAIN={gain:.5f}")
if "No. of Data Rows :" not in s: raise SystemExit("FAIL: no completed transient data")
print("PASS: transient amplitude and output-load sweep completed; inspect headroom and load droop above.")
print("LIMIT: archival single-channel model only; no modern production spread, quad crosstalk or hardware validation.")
