#!/usr/bin/env python3
"""Compare ideal VCVS and generic finite-GBW cabinet PEQ networks."""
from pathlib import Path
import math, re, sys
ideal=Path(sys.argv[1]).read_text(errors="replace")
finite=Path(sys.argv[2]).read_text(errors="replace")
names=[
"TWIN_40HZ","TWIN_70HZ","TWIN_100HZ","TWIN_150HZ","TWIN_200HZ",
"TWIN_500HZ","TWIN_1000HZ","TWIN_1500HZ","TWIN_2000HZ","TWIN_3000HZ",
"TWIN_4000HZ","TWIN_6000HZ","TWIN_8000HZ","TWIN_10000HZ",
"BASS_40HZ","BASS_70HZ","BASS_100HZ","BASS_150HZ","BASS_200HZ",
"BASS_500HZ","BASS_1000HZ","BASS_1500HZ","BASS_2000HZ","BASS_3000HZ",
"BASS_4000HZ","BASS_6000HZ","BASS_8000HZ","BASS_10000HZ"]
def read(s,k):
    m=re.search(rf"(?im)^\s*{re.escape(k)}\s*=\s*([0-9.eE+-]+)",s)
    if not m: raise SystemExit(f"FAIL: missing {k}")
    x=float(m.group(1))
    if not math.isfinite(x) or x<=0: raise SystemExit(f"FAIL: invalid {k}={x}")
    return x
errors=[]
for k in names:
    a,b=read(ideal,k),read(finite,k)
    db=20*math.log10(b/a)
    errors.append(abs(db))
    print(f"{k}: ideal={a:.7g}, finiteGBW={b:.7g}, delta={db:+.4f} dB")
worst=max(errors)
print(f"Maximum absolute ideal-to-finite-GBW deviation: {worst:.4f} dB")
if worst>0.75: raise SystemExit("FAIL: finite-GBW deviation exceeds 0.75 dB")
print("PASS: exploratory finite-GBW network remains within 0.75 dB of ideal reference at all checkpoints.")
print("LIMIT: generic linear macro-model sensitivity test only; not TLE2074 validation.")
