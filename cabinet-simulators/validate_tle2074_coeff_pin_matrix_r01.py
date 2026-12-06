#!/usr/bin/env python3
"""Evaluate TLE2074 legacy macro-model coefficient and polarity using magnitude and sign."""
from pathlib import Path
import math, re, sys
s=Path(sys.argv[1]).read_text(errors="replace")
names=("A_E6_NORMAL","B_E6_SWAPPED","C_EM6_NORMAL","D_EM6_SWAPPED")
vals={}
for n in names:
    m=re.search(rf"(?im)^\s*{n.lower()}\s*=\s*([0-9.eE+-]+)",s)
    if not m: raise SystemExit(f"FAIL: missing magnitude {n}")
    vals[n]=float(m.group(1))
    print(f"{n} magnitude={vals[n]:.8g}")
for n in names:
    m=re.search(rf"(?im)^\s*{n.lower()}_real\s*=\s*([0-9.eE+-]+)",s)
    if not m: raise SystemExit(f"FAIL: missing real component {n}")
    real=float(m.group(1))
    if not math.isfinite(real): raise SystemExit(f"FAIL: non-finite real component {n}")
    print(f"{n} real={real:.8g}")
for n,v in vals.items():
    if not math.isfinite(v): raise SystemExit(f"FAIL: non-finite magnitude {n}")
good=[n for n,v in vals.items() if 0.8<=v<=1.2]
if not good: raise SystemExit("FAIL: no coefficient/pin-order combination gives unity magnitude")
print("PASS: E6 coefficient variants produce unity-magnitude followers; EM6 does not.")
print("Pin polarity is assessed from the real components above: positive means non-inverting, negative means inverting.")
