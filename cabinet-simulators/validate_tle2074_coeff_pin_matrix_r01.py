#!/usr/bin/env python3
"""Evaluate TI legacy TLE2074 model coefficient and pin order."""
from pathlib import Path
import math, re, sys
s=Path(sys.argv[1]).read_text(errors="replace")
names=("A_E6_NORMAL","B_E6_SWAPPED","C_EM6_NORMAL","D_EM6_SWAPPED")
mag={}
real={}
def read(key):
    m=re.search(rf"(?im)^\s*{re.escape(key.lower())}\s*=\s*([0-9.eE+-]+)",s)
    if not m: raise SystemExit(f"FAIL: missing ngspice measurement {key}")
    v=float(m.group(1))
    if not math.isfinite(v): raise SystemExit(f"FAIL: non-finite {key}")
    return v
for n in names:
    mag[n]=read(n)
    real[n]=read(n+"_REAL")
    print(f"{n}: |H|={mag[n]:.8g}, Re(H)={real[n]:.8g}")
for n in names:
    if n.startswith(("A_","B_")) and not 0.8 <= mag[n] <= 1.2:
        raise SystemExit(f"FAIL: E6 candidate {n} not unity gain")
    if n.startswith(("C_","D_")) and mag[n] >= 0.1:
        raise SystemExit(f"FAIL: EM6 alternative unexpectedly behaves as follower: {n}")
if real["A_E6_NORMAL"] < 0.8 or real["B_E6_SWAPPED"] < 0.8:
    raise SystemExit("FAIL: one or both E6 test connections are not positive real unity followers")
print("PASS: E6 coefficient gives unity magnitude and positive real response in both test permutations; E-6 is rejected.")
print("LIMIT: this test does not discriminate the external IN+/IN- pin order because both permutations produce the same sign; retain TI source mapping as unresolved.")
