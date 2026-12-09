#!/usr/bin/env python3
"""Exploratory one-part-at-a-time LS-Cab R1.6 mod scan; never edits the reference deck."""
import csv, math, re, subprocess, tempfile
from pathlib import Path

HERE=Path(__file__).resolve().parent
BASE=(HERE/"LS_CAB_TL072_R1.6.cir").read_text()
REF=list(csv.DictReader((HERE/"LS_CAB_PDF_MESA_LSCAB_R1.6_DIGITIZED_R0.1.csv").open()))
FREQ=[float(x["frequency_hz"]) for x in REF]
GREEN=[float(x["lscab_green_db_rel_1khz"]) for x in REF]
MESA=[float(x["mesa_white_db_rel_1khz"]) for x in REF]
RLINE=re.compile(r"^(R[0-9]+[A-Z]?)\s+(\S+)\s+(\S+)\s+([^\s;]+)(.*)$",re.I)
CLINE=re.compile(r"^(C[0-9]+)\s+(\S+)\s+(\S+)\s+([^\s;]+)(.*)$",re.I)
SCALES={"":1.0,"meg":1e6,"k":1e3,"m":1e-3,"u":1e-6,"n":1e-9,"p":1e-12}

def val(s):
 m=re.fullmatch(r"([0-9.]+)([a-zA-Z]*)",s); assert m,s
 return float(m.group(1))*SCALES[m.group(2).lower()]

def interp_log(x, xs, ys):
 if x<=xs[0]: return ys[0]
 if x>=xs[-1]: return ys[-1]
 for i in range(1,len(xs)):
  if x<=xs[i]:
   a=math.log10(xs[i-1]); b=math.log10(xs[i]); t=(math.log10(x)-a)/(b-a)
   return ys[i-1]+t*(ys[i]-ys[i-1])

def rms(a,b,lo,hi):
 e=[(x-y)**2 for f,x,y in zip(FREQ,a,b) if lo<=f<=hi]
 return math.sqrt(sum(e)/len(e))

def run(text,label):
 with tempfile.TemporaryDirectory() as td:
  p=Path(td); deck=p/"x.cir"; dat=p/"out.dat"
  text=text.replace("LS_CAB_TL072_R1.6_9V_AC.dat",str(dat))
  deck.write_text(text)
  q=subprocess.run(["ngspice","-b",str(deck)],capture_output=True,text=True,cwd=HERE)
  if q.returncode: raise RuntimeError(label+" "+q.stderr[-800:])
  rows=[]
  for line in dat.read_text().splitlines():
   z=line.split()
   if len(z)>=3:
    try:
     f,re_,im_=map(float,z[:3])
     if f>0: rows.append((f,20*math.log10(math.hypot(re_,im_))))
    except ValueError: pass
  assert len(rows)>=400,(label,len(rows))
  # Normalize both candidate and targets to 1 kHz, matching source graph methodology.
  def at(f): return min(rows,key=lambda x:abs(math.log(x[0]/f)))[1]
  offset=at(1000)
  return [at(f)-offset for f in FREQ]

def baseline():
 return run(BASE,"baseline")

base=baseline()
base_g5=rms(base,GREEN,50,5000)
base_m5=rms(base,MESA,50,5000)
base_g_hi=rms(base,GREEN,5000,20000)
base_m_hi=rms(base,MESA,5000,20000)
print(f"BASELINE green 50-5k={base_g5:.3f} dB; Mesa 50-5k={base_m5:.3f} dB; green 5-20k={base_g_hi:.3f} dB; Mesa 5-20k={base_m_hi:.3f} dB")
parts=[]
for line in BASE.splitlines():
 m=RLINE.match(line)
 if m and m.group(1).upper() not in ("R2A","R2B"): parts.append((m.group(1),val(m.group(4)),"R",m.group(5)))
 m=CLINE.match(line)
 if m: parts.append((m.group(1),val(m.group(4)),"C",m.group(5)))
# Values are deliberately broad exploratory substitutions, not tolerances or approved mods.
multipliers=[0.25,0.5,0.7071,1.4142,2.0,4.0]
results=[]
for name,nom,kind,tail in parts:
 for mult in multipliers:
  new=nom*mult
  suffix="".join(c for c in ("meg","k","m","u","n","p") if False)
  # Emit scientific notation accepted by ngspice.
  pattern=re.compile(r"^("+re.escape(name)+r"\s+\S+\s+\S+\s+)[^\s;]+(.*)$",re.I)
  lines=[]
  for line in BASE.splitlines():
   if line.lower().startswith(name.lower()+" "):
    mm=pattern.match(line); line=mm.group(1)+f"{new:.12g}"+mm.group(2)
   lines.append(line)
  curve=run("\n".join(lines)+"\n",f"{name}x{mult}")
  results.append({"refdes":name,"kind":kind,"nominal":nom,"multiplier":mult,"candidate_value":new,
   "green_50_5k":rms(curve,GREEN,50,5000),"mesa_50_5k":rms(curve,MESA,50,5000),
   "green_5_20k":rms(curve,GREEN,5000,20000),"mesa_5_20k":rms(curve,MESA,5000,20000),
   "green_50_20k":rms(curve,GREEN,50,20000),"mesa_50_20k":rms(curve,MESA,50,20000)})
# Candidate must improve high band and not damage the main guitar band by more than 0.5 dB RMS.
for target in ("green","mesa"):
 results.sort(key=lambda x:(x[f"{target}_5_20k"],x[f"{target}_50_5k"]))
 with (HERE/f"LS_CAB_R1.6_MOD_SCAN_{target.upper()}.csv").open("w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=list(results[0])); w.writeheader(); w.writerows(results)
 eligible=[x for x in results if x[f"{target}_50_5k"]<= (base_g5 if target=="green" else base_m5)+0.5]
 eligible.sort(key=lambda x:x[f"{target}_5_20k"])
 print(f"\nTOP {target.upper()} single-part swaps (must preserve 50Hz-5k within +0.5dB):")
 for x in eligible[:12]:
  print(f"{x['refdes']} {x['nominal']:.6g} -> {x['candidate_value']:.6g} ({x['multiplier']}x): low={x[f'{target}_50_5k']:.2f} dB high={x[f'{target}_5_20k']:.2f} dB")
 print("No part is changed in the reference netlist; this is a ranked experiment only.")
