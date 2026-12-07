#!/usr/bin/env python3
"""Screen the complete R0.5 cascades using 20 TI SLOJ114 Level-2 TLE2074 channels."""
from pathlib import Path
import math,re,sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import validate_full_cascade_r06 as v
log=Path(sys.argv[1]).read_text(encoding="utf-8",errors="replace")
bad=re.search(r"(?im)(Error:|Fatal error|unknown device|no such vector|singular matrix|Timestep too small)",log)
if bad: raise SystemExit("FAIL: ngspice reported "+bad.group(0))
freqs=(20,40,50,70,80,97,100,150,200,500,1000,1500,2000,3000,4000,6000,8000,10000)
cases=(
 ("TWIN","twin",v.twin_lf,v.TWIN_BRANCHES,(2210.0,2210.0,10e-9,10e-9,10500.0,5110.0),6190.0,10000.0),
 ("BASSMAN","bass",v.bass_lf,v.BASS_BRANCHES,(2640.0,2610.0,10e-9,10e-9,10000.0,5110.0),5560.0,10000.0),
)
errors=[]
for label,prefix,lf,branches,lp,rfb,rdry in cases:
 worst=(0.0,None,None,None)
 for f in freqs:
  key=f"{prefix}_{f}hz"
  if f==1000: key=f"{prefix}_1k"
  m=re.search(rf"(?im)^\s*{key}\s*=\s*([0-9.eE+-]+)",log)
  if not m: raise SystemExit(f"FAIL: missing TI-model measurement {key}")
  actual=float(m.group(1)); expected=abs(lf(f)*v.upper_circuit(f,branches,lp,rfb,rdry))*v.OUTPUT_DIVIDER
  if not math.isfinite(actual) or actual<=0: raise SystemExit(f"FAIL: invalid {label} output at {f} Hz")
  e=20*math.log10(actual/expected); errors.append(abs(e))
  if abs(e)>worst[0]: worst=(abs(e),f,actual,expected)
 print(f"{label}: max |TI model vs ideal|={worst[0]:.4f} dB at {worst[1]} Hz")
 if worst[0]>1.0: raise SystemExit(f"FAIL: {label} exceeds 1 dB TI model screening gate")
if "No. of Data Rows : 301" not in log: raise SystemExit("FAIL: expected 301-point AC sweep")
print(f"PASS: 20 TI Level-2 channels at +/-12 V; maximum deviation={max(errors):.4f} dB.")
print("LIMIT: small-signal AC only; package crosstalk, phase margin, transient, noise, distortion and hardware remain separate.")
