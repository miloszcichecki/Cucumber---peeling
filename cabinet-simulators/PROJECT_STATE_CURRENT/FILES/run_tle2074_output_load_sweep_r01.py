#!/usr/bin/env python3
"""Output-load sensitivity sweep for both complete cabinet networks with archival TLE2074."""
from pathlib import Path
import math,re,subprocess,tempfile
ROOT=Path.cwd()
SOURCE=ROOT/"cabinet-simulators/CAB_FENDER_PEQ_TLE2074_PARTS403_TEST_R0.1.cir"
POINTS=[40,70,100,150,200,500,1000,1500,2000,3000,4000,6000,8000,10000]
def run(deck,label):
 with tempfile.NamedTemporaryFile("w",suffix=".cir",dir=ROOT,delete=False) as f:
  f.write(deck); p=Path(f.name)
 try:
  r=subprocess.run(["ngspice","-b",str(p)],cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  if r.returncode or re.search(r"(?i)(Error:|Fatal error|unknown device|no such vector|singular matrix|Timestep too small)",r.stdout):
   raise SystemExit(f"FAIL {label}: ngspice error\n{r.stdout[-2000:]}")
  out={}
  for cab in ("TWIN","BASS"):
   for hz in POINTS:
    k=f"{cab}_{hz}HZ"
    m=re.search(rf"(?im)^\s*{k}\s*=\s*([0-9.eE+-]+)",r.stdout)
    if not m: raise SystemExit(f"FAIL {label}: missing {k}")
    x=float(m.group(1))
    if not math.isfinite(x) or x<=0: raise SystemExit(f"FAIL {label}: invalid {k}")
    out[(cab,hz)]=x
  return out
 finally: p.unlink(missing_ok=True)
base=SOURCE.read_text()
loads=[100000,10000,2000,1000]
ref=None
for load in loads:
 d=base.replace("R_TW_FINAL_LOAD TW_FINAL 0 100k",f"R_TW_FINAL_LOAD TW_FINAL 0 {load}")
 d=d.replace("R_B_FINAL_LOAD BASS_FINAL 0 100k",f"R_B_FINAL_LOAD BASS_FINAL 0 {load}")
 got=run(d,f"load={load}")
 if ref is None: ref=got
 else:
  for cab in ("TWIN","BASS"):
   errs=[abs(20*math.log10(got[(cab,hz)]/ref[(cab,hz)])) for hz in POINTS]
   print(f"{cab} load {load} ohm vs 100k: max |delta|={max(errs):.4f} dB at {POINTS[errs.index(max(errs))]} Hz")
 print(f"PASS: both cabinets simulated at {load} ohm output load.")
print("LIMIT: archival single-channel PARTS 4.03 model only; no quad crosstalk or hardware validation.")
