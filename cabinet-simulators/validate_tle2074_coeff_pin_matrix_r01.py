#!/usr/bin/env python3
"""Report the 2x2 TI legacy Boyle-model ambiguity matrix; no candidate is auto-approved."""
from pathlib import Path
import math, re, sys
s=Path(sys.argv[1]).read_text(errors="replace")
names=("A_E6_NORMAL","B_E6_SWAPPED","C_EM6_NORMAL","D_EM6_SWAPPED")
vals={}
for n in names:
    m=re.search(rf"(?im)^\\s*{n.lower()}\\s*=\\s*([0-9.eE+-]+)",s)
    if not m: raise SystemExit(f"FAIL: missing {n}")
    vals[n]=float(m.group(1))
    if not math.isfinite(vals[n]): raise SystemExit(f"FAIL: non-finite {n}")
    print(f"{n}={vals[n]:.8g}")
rank=sorted(vals.items(),key=lambda kv:abs(kv[1]-1))
print("Closest unity-gain combination:",rank[0][0],rank[0][1])
if not 0.8 <= rank[0][1] <= 1.2:
    raise SystemExit("FAIL: no model coefficient/pin-order combination gives a unity follower; source model transcription still unresolved")
print("PASS: at least one diagnostic combination behaves as a unity follower.")
print("NOTE: this identifies a candidate transcription/pin convention only; it does not validate package crosstalk or the full circuit.")
