#!/usr/bin/env python3
"""Exhaustive targeted component-swap scan for the previously named LS-Cab candidates.
No PCB/netlist topology changes: only values of existing refdes are replaced.
The untouched R1.6 deck is the baseline. This scan is exploratory.
"""
import csv, math, subprocess, tempfile, itertools
from pathlib import Path
H=Path(__file__).resolve().parent
BASE=(H/"LS_CAB_TL072_R1.6.cir").read_text()
REF=list(csv.DictReader((H/"LS_CAB_PDF_MESA_LSCAB_R1.6_DIGITIZED_R0.1.csv").open()))
F=[float(x["frequency_hz"]) for x in REF]
G=[float(x["lscab_green_db_rel_1khz"]) for x in REF]
M=[float(x["mesa_white_db_rel_1khz"]) for x in REF]
# Core Mesa candidate found in previous scan; optional candidates from the prior report.
CORE={"C7":1.5e-9,"R15":39e3,"R8":1.8e3}
OPTIONS={
 "C8":[1.2e-9,1.5e-9],
 "C29":[100e-12,120e-12,150e-12,220e-12],
 "C5":[560e-12,680e-12],
 "C16":[560e-12,680e-12],
 "R14":[4.7e3],
 "C9":[120e-12],
}
# Evaluate original core alone, each optional change, and every optional subset.
def rms(a,b,lo,hi):
 q=[(x-y)**2 for f,x,y in zip(F,a,b) if lo<=f<=hi]
 return math.sqrt(sum(q)/len(q))
def replace(deck,changes):
 lines=deck.splitlines()
 for ref,value in changes.items():
  hits=0
  for i,line in enumerate(lines):
   p=line.split()
   if p and p[0].upper()==ref.upper():
    lines[i]=" ".join(p[:3]+[f"{value:.12g}"]+p[4:]); hits+=1
  assert hits==1,(ref,hits)
 return "\n".join(lines)+"\n"
def simulate(deck,label):
 with tempfile.TemporaryDirectory() as td:
  p=Path(td); cir=p/"scan.cir"; out=p/"ac.dat"
  cir.write_text(deck.replace("LS_CAB_TL072_R1.6_9V_AC.dat",str(out)))
  z=subprocess.run(["ngspice","-b",str(cir)],cwd=H,capture_output=True,text=True)
  if z.returncode: raise RuntimeError(f"{label}: {z.stderr[-1200:]}")
  rows=[]
  for line in out.read_text().splitlines():
   a=line.split()
   if len(a)>=3:
    try:
     f,re_,im_=map(float,a[:3])
     if f>0: rows.append((f,20*math.log10(math.hypot(re_,im_))))
    except ValueError: pass
  assert len(rows)>=400,(label,len(rows))
  def at(x): return min(rows,key=lambda y:abs(math.log(y[0]/x)))[1]
  offset=at(1000)
  return [at(x)-offset for x in F]
base=simulate(BASE,"baseline")
base_mesa_low=rms(base,M,50,5000); base_green_low=rms(base,G,50,5000)
print(f"BASELINE Mesa low={base_mesa_low:.4f}, high={rms(base,M,5000,20000):.4f}; Green low={base_green_low:.4f}, high={rms(base,G,5000,20000):.4f}")
tests=[]
for use_core in (False,True):
 for names_count in range(0,len(OPTIONS)+1):
  for names in itertools.combinations(OPTIONS,names_count):
   value_sets=[OPTIONS[n] for n in names]
   for vals in itertools.product(*value_sets) if value_sets else [()]:
    ch=dict(zip(names,vals))
    if use_core: ch={**CORE,**ch}
    if not ch: continue
    curve=simulate(replace(BASE,ch),str(ch))
    tests.append({
      "core_3part":use_core,"changed_parts":len(ch),
      "changes":";".join(f"{k}={v:g}" for k,v in sorted(ch.items())),
      "mesa_50_5k":rms(curve,M,50,5000),"mesa_5_20k":rms(curve,M,5000,20000),
      "mesa_50_20k":rms(curve,M,50,20000),
      "green_50_5k":rms(curve,G,50,5000),"green_5_20k":rms(curve,G,5000,20000),
      "green_50_20k":rms(curve,G,50,20000)})
# Save every run; shortlist constrained not to degrade the low band by >0.5 dB.
fields=list(tests[0])
for target,base_low in (("mesa",base_mesa_low),("green",base_green_low)):
 ranked=sorted(tests,key=lambda x:(x[f"{target}_5_20k"],x[f"{target}_50_5k"],x["changed_parts"]))
 with (H/f"LS_CAB_R1.6_EXHAUSTIVE_{target.upper()}_ALL.csv").open("w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(ranked)
 eligible=[x for x in ranked if x[f"{target}_50_5k"]<=base_low+0.5]
 with (H/f"LS_CAB_R1.6_EXHAUSTIVE_{target.upper()}_SHORTLIST.csv").open("w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(eligible)
 print("\nTOP",target.upper(),"low band guard <= baseline +0.5 dB")
 for x in eligible[:12]: print(x)
print(f"TOTAL_RUNS={len(tests)}")
