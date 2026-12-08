#!/usr/bin/env python3
"""Compare archival TLE2074 PARTS 4.03 complete network against ideal reference."""
from pathlib import Path
import math,re,sys
ideal=Path(sys.argv[1]).read_text(errors="replace")
legacy=Path(sys.argv[2]).read_text(errors="replace")
names=[f"{cab}_{hz}HZ" for cab in ("TWIN","BASS") for hz in (40,70,100,150,200,500,1000,1500,2000,3000,4000,6000,8000,10000)]
def get(s,k):
 m=re.search(rf"(?im)^\s*{re.escape(k)}\s*=\s*([0-9.eE+-]+)",s)
 if not m: raise SystemExit(f"FAIL: missing {k}")
 x=float(m.group(1))
 if not math.isfinite(x) or x<=0: raise SystemExit(f"FAIL: invalid {k}={x}")
 return x
errors=[]
for k in names:
 a,b=get(ideal,k),get(legacy,k)
 db=20*math.log10(b/a); errors.append(abs(db))
 print(f"{k}: ideal={a:.7g}, PARTS403={b:.7g}, delta={db:+.4f} dB")
print(f"Maximum absolute ideal-to-archival-model deviation: {max(errors):.4f} dB")
print("PASS: all 28 full-network measurements are finite and positive.")
print("LIMIT: archival single-channel 1994 macro-model only; not verified against TI SLOJ114.ZIP, no quad crosstalk or hardware validation.")
