#!/usr/bin/env python3
"""Check the TI SLOJ114 Level-2 one-channel macro-model smoke test."""
import math, re, sys
s=open(sys.argv[1], encoding="utf-8", errors="replace").read()
bad=re.search(r"(?im)(Error:|Fatal error|unknown device|singular matrix|Timestep too small)",s)
if bad:
    raise SystemExit("FAIL: ngspice reported an error: "+bad.group(0))
for name in ("GAIN_1K","GAIN_10K","GAIN_100K"):
    m=re.search(rf"(?im)^\\s*{name}\\s*=\\s*([0-9.eE+-]+)",s)
    if not m:
        raise SystemExit(f"FAIL: missing {name} measurement")
    value=float(m.group(1))
    print(f"{name}: {value:.6g} V/V")
    if not math.isfinite(value) or not 0.90 <= value <= 1.10:
        raise SystemExit(f"FAIL: {name} outside 0.90..1.10 V/V")
if "No. of Data Rows : 501" not in s:
    raise SystemExit("FAIL: expected 501-point AC sweep")
print("PASS: TI SLOJ114 Level-2 macro-model parses and closes a unity-gain inverting loop at +/-12 V.")
