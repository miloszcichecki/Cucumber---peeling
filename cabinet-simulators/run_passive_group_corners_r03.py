#!/usr/bin/env python3
"""Deterministic simultaneous tolerance corners with 0.1% precision summer/inverter resistors and 1% Bassman LF coupling capacitor."""
from pathlib import Path
import itertools, math, re, subprocess, tempfile

ROOT=Path.cwd()
SOURCE=ROOT/"cabinet-simulators/CAB_FENDER_PEQ_FINITE_GBW_TEST_R0.1.cir"
POINTS=[40,70,100,150,200,500,1000,1500,2000,3000,4000,6000,8000,10000]
GROUPS={
 "TWIN_SUMMER_INVERTER": {
  "cab":"twin",
  "parts":{"R_TW_SUM_FB":.001,"R_TW_DRY":.001,"R_TW_INV_IN":.001,"R_TW_INV_FB":.001,"R_TW_GND":.001,"R_TW_FB":.001}},
 "BASSMAN_LF_CAPS": {
  "cab":"bass",
  "parts":{"C_B2_3":.01,"C_B1_3":.01,"C_B1_1":.01,"C_B2_1":.01,"C_B1_INV":.01}},
 "BASSMAN_SUMMER_INVERTER": {
  "cab":"bass",
  "parts":{"R_B_SUM_FB":.001,"R_B_DRY":.001,"R_B_INV_IN":.001,"R_B_INV_FB":.001}},
 "BASSMAN_COMBINED": {
  "cab":"bass",
  "parts":{"C_B2_3":.01,"C_B1_3":.01,"C_B1_1":.01,"C_B2_1":.01,"C_B1_INV":.01,
           "R_B_SUM_FB":.001,"R_B_DRY":.001,"R_B_INV_IN":.001,"R_B_INV_FB":.001}}
}
def parse_components(lines):
 out={}
 for i,line in enumerate(lines):
  m=re.match(r"^\s*([RC][A-Za-z0-9_]+)(\s+[^\s]+\s+[^\s]+\s+)([^\s]+)(.*)$",line,re.I)
  if not m: continue
  v=re.fullmatch(r"([0-9.]+)(meg|[tgkmunpf]?)",m.group(3),re.I)
  if not v: continue
  scale={"":1.,"t":1e12,"g":1e9,"meg":1e6,"k":1e3,"m":1e-3,"u":1e-6,"n":1e-9,"p":1e-12,"f":1e-15}[v.group(2).lower()]
  out[m.group(1)]=(i,m.group(2),float(v.group(1))*scale,line,m.group(4),m.group(1),m.group(2))
 return out
def run(deck,label):
 with tempfile.NamedTemporaryFile("w",suffix=".cir",dir=ROOT,delete=False) as f:
  f.write(deck); pth=Path(f.name)
 try:
  p=subprocess.run(["ngspice","-b",str(pth)],cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  if p.returncode or re.search(r"(?i)(Error:|Fatal error|unknown device|no such vector|singular matrix|Timestep too small)",p.stdout):
   raise RuntimeError(f"{label}: ngspice failed\n{p.stdout[-2500:]}")
  vals={}
  for cab in ("twin","bass"):
   for hz in POINTS:
    key=f"{cab}_{hz}hz"
    m=re.search(rf"(?im)^\s*{key}\s*=\s*([0-9.eE+-]+)",p.stdout)
    if not m: raise RuntimeError(f"{label}: missing {key}; tail:\n{p.stdout[-1500:]}")
    val=float(m.group(1))
    if not math.isfinite(val) or val<=0: raise RuntimeError(f"{label}: invalid {key}")
    vals[(cab,hz)]=val
  return vals
 finally: pth.unlink(missing_ok=True)
lines=SOURCE.read_text().splitlines()
components=parse_components(lines)
base=run("\n".join(lines)+"\n","nominal")
print("Nominal baseline loaded.")
for gname,g in GROUPS.items():
 names=list(g["parts"])
 for n in names:
  if n not in components: raise SystemExit(f"FAIL: component missing from deck: {n}")
 worst=(0,None,None,None)
 gain_worst=(0,None,None)
 count=0
 for signs in itertools.product((-1,1),repeat=len(names)):
  changed=lines.copy()
  for name,sgn in zip(names,signs):
   idx,unit,value,old,suffix,_,_=components[name]
   m=re.match(r"^(\s*[RC][A-Za-z0-9_]+\s+[^\s]+\s+[^\s]+\s+)([^\s]+)(.*)$",old,re.I)
   changed[idx]=f"{m.group(1)}{value*(1+sgn*g['parts'][name]):.12g}{m.group(3)}"
  got=run("\n".join(changed)+"\n",f"{gname} {signs}")
  count+=1
  for hz in POINTS:
   db=20*math.log10(got[(g["cab"],hz)]/base[(g["cab"],hz)])
   if abs(db)>worst[0]: worst=(abs(db),hz,signs,db)
  db1=20*math.log10(got[(g["cab"],1000)]/base[(g["cab"],1000)])
  if abs(db1)>gain_worst[0]: gain_worst=(abs(db1),signs,db1)
 print(f"PASS {gname}: {count} simultaneous corners; max |delta|={worst[0]:.4f} dB at {worst[1]} Hz (signed {worst[3]:+.4f} dB); |delta@1k|={gain_worst[0]:.4f} dB (signed {gain_worst[2]:+.4f} dB).")
 print("  Worst-envelope corner signs: "+", ".join(f"{n}={'HIGH' if s>0 else 'LOW'}" for n,s in zip(names,worst[2])))
 print("  Worst-1k corner signs: "+", ".join(f"{n}={'HIGH' if s>0 else 'LOW'}" for n,s in zip(names,gain_worst[1])))
print("LIMIT: selected summer/inverter resistors tested at ±0.1%; Bassman C_B1_INV tested at ±1%; other listed tolerances unchanged; all unlisted passives held nominal; generic finite-GBW op-amp approximation; no device/physical sign-off.")
