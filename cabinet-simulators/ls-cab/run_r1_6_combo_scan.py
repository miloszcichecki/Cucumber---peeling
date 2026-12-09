#!/usr/bin/env python3
"""Pair/triple replacement scan; source R1.6 deck is never modified."""
import csv, math, re, subprocess, tempfile, itertools
from pathlib import Path
H=Path(__file__).resolve().parent
BASE=(H/"LS_CAB_TL072_R1.6.cir").read_text()
REF=list(csv.DictReader((H/"LS_CAB_PDF_MESA_LSCAB_R1.6_DIGITIZED_R0.1.csv").open()))
F=[float(x["frequency_hz"]) for x in REF]
G=[float(x["lscab_green_db_rel_1khz"]) for x in REF]
M=[float(x["mesa_white_db_rel_1khz"]) for x in REF]
def rms(a,b,lo,hi):
 q=[(x-y)**2 for f,x,y in zip(F,a,b) if lo<=f<=hi]
 return math.sqrt(sum(q)/len(q))
def run(deck,label):
 with tempfile.TemporaryDirectory() as td:
  p=Path(td); d=p/"x.cir"; out=p/"out.dat"
  d.write_text(deck.replace("LS_CAB_TL072_R1.6_9V_AC.dat",str(out)))
  z=subprocess.run(["ngspice","-b",str(d)],cwd=H,capture_output=True,text=True)
  if z.returncode: raise RuntimeError(label+z.stderr[-1000:])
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
  off=at(1000)
  return [at(x)-off for x in F]
def sub(deck, changes):
 lines=deck.splitlines()
 for ref,value in changes.items():
  hits=0
  for i,line in enumerate(lines):
   p=line.split()
   if p and p[0].upper()==ref.upper():
    lines[i]=" ".join(p[:3]+[f"{value:.12g}"]+p[4:]); hits+=1
  assert hits==1,(ref,hits)
 return "\n".join(lines)+"\n"
base=run(BASE,"base")
baseg=rms(base,G,50,5000); basem=rms(base,M,50,5000)
print(f"BASE lowband green={baseg:.4f} Mesa={basem:.4f}; highband green={rms(base,G,5000,20000):.4f} Mesa={rms(base,M,5000,20000):.4f}")
# Coarse candidates selected from one-part scan, snapped to standard values for practical THT parts.
candidates={
 "R4":[5600,6800,10000,11000],
 "C7":[1.2e-9,1.5e-9,2.2e-9],
 "C8":[1.2e-9,1.5e-9,2.2e-9],
 "R15":[22000,33000,39000,47000],
 "R8":[1800,2200,3300],
 "C29":[100e-12,120e-12,150e-12,220e-12],
}
tests=[]
# Single best choices plus all pairs and selected triples (bounded run count).
for n in (1,2,3):
 for refs in itertools.combinations(candidates,n):
  # Restrict triples to combinations that include R4 or R15, keeping scan size sensible.
  if n==3 and not ({"R4","R15"} & set(refs)): continue
  for vals in itertools.product(*(candidates[x] for x in refs)):
   changes=dict(zip(refs,vals))
   curve=run(sub(BASE,changes),str(changes))
   tests.append({"changes":";".join(f"{k}={v:g}" for k,v in changes.items()),
    "n_parts":n,"green_50_5k":rms(curve,G,50,5000),"mesa_50_5k":rms(curve,M,50,5000),
    "green_5_20k":rms(curve,G,5000,20000),"mesa_5_20k":rms(curve,M,5000,20000),
    "green_50_20k":rms(curve,G,50,20000),"mesa_50_20k":rms(curve,M,50,20000)})
for target,lowbase in (("mesa",basem),("green",baseg)):
 eligible=[x for x in tests if x[f"{target}_50_5k"]<=lowbase+0.5]
 eligible.sort(key=lambda x:(x[f"{target}_5_20k"],x[f"{target}_50_5k"],x["n_parts"]))
 path=H/f"LS_CAB_R1.6_COMBO_SCAN_{target.upper()}.csv"
 with path.open("w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=list(tests[0])); w.writeheader(); w.writerows(eligible)
 print("\nBEST",target.upper(),"combinations preserving 50Hz-5k within +0.5 dB:")
 for x in eligible[:15]: print(x)
