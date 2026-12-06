#!/usr/bin/env python3
"""One-at-a-time passive sensitivity ranking for the two cabinet PEQ networks."""
from pathlib import Path
import math, re, subprocess, tempfile

ROOT=Path.cwd()
SOURCE=ROOT/"cabinet-simulators/CAB_FENDER_PEQ_FINITE_GBW_TEST_R0.1.cir"
TIGHT_CAPS={"C_B1_1","C_B1_2","C_B1_3","C_B2_1","C_B2_2","C_B2_3","C_B_LP2","C_B3_INV","C_TW_HP2_1","C_TW_HP2_2","C_TW_DIPOLE","C_TW_LP2"}
MEDIUM_CAPS={"C_B1_OUT","C_B2_INV","C_B2_OUT","C_B3_OUT","C_B4_OUT"}
POINTS=[40,70,100,150,200,500,1000,1500,2000,3000,4000,6000,8000,10000]
def run(deck,label):
    with tempfile.NamedTemporaryFile("w",suffix=".cir",dir=ROOT,delete=False) as f:
        f.write(deck); path=Path(f.name)
    try:
        p=subprocess.run(["ngspice","-b",str(path)],cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if p.returncode or re.search(r"(?i)(Error:|Fatal error|unknown device|no such vector|singular matrix|Timestep too small)",p.stdout):
            raise RuntimeError(f"{label}: ngspice failed\n{p.stdout[-3000:]}")
        out={}
        for cab in ("twin","bass"):
            for hz in POINTS:
                name=f"{cab}_{hz}hz"
                m=re.search(rf"(?im)^\s*{name}\s*=\s*([0-9.eE+-]+)",p.stdout)
                if not m: raise RuntimeError(f"{label}: missing {name}")
                value=float(m.group(1))
                if not math.isfinite(value) or value<=0: raise RuntimeError(f"{label}: invalid {name}")
                out[(cab,hz)]=value
        return out
    finally:
        path.unlink(missing_ok=True)

lines=SOURCE.read_text().splitlines()
elements=[]
for i,line in enumerate(lines):
    s=line.strip()
    if not s or s.startswith("*"): continue
    m=re.match(r"^([RC][A-Za-z0-9_]+)\s+[^\s]+\s+[^\s]+\s+([^\s]+)",s,re.I)
    if not m: continue
    vm=re.fullmatch(r"([0-9.]+)(meg|[tgkmunpf]?)",m.group(2),re.I)
    if not vm: continue
    scale={"":1.0,"t":1e12,"g":1e9,"meg":1e6,"k":1e3,"m":1e-3,"u":1e-6,"n":1e-9,"p":1e-12,"f":1e-15}[vm.group(2).lower()]
    elements.append((i,m.group(1),float(vm.group(1))*scale,1e-2 if m.group(1).upper().startswith("R") else (1e-2 if m.group(1) in TIGHT_CAPS else (2.5e-2 if m.group(1) in MEDIUM_CAPS else 5e-2))))
if len(elements)<50: raise SystemExit(f"FAIL: only {len(elements)} passive components found")
base=run(SOURCE.read_text(),"nominal")
scores={"twin":[],"bass":[]}
for index,name,value,tol in elements:
    deltas={}
    for sign in (-1,1):
        changed=lines.copy()
        line=changed[index]
        m=re.match(r"^([RC][A-Za-z0-9_]+)(\s+[^\s]+\s+[^\s]+\s+)([^\s]+)(.*)$",line,re.I)
        if not m or m.group(1)!=name: raise SystemExit(f"FAIL: cannot mutate {name}")
        changed[index]=f"{m.group(1)}{m.group(2)}{value*(1+sign*tol):.12g}{m.group(4)}"
        result=run("\n".join(changed)+"\n",f"{name} {sign:+d}")
        for cab in ("twin","bass"):
            for hz in POINTS:
                db=20*math.log10(result[(cab,hz)]/base[(cab,hz)])
                deltas[(cab,hz,sign)]=db
    for cab in ("twin","bass"):
        worst=max(((abs(deltas[(cab,hz,sgn)]),hz,sgn,deltas[(cab,hz,sgn)]) for hz in POINTS for sgn in (-1,1)),key=lambda x:x[0])
        gain=max(abs(deltas[(cab,1000,sgn)]) for sgn in (-1,1))
        scores[cab].append((worst[0],name,worst[1],worst[3],gain,tol))
print(f"PASS: one-at-a-time sensitivity completed for {len(elements)} passive components ({2*len(elements)} ngspice perturbation runs plus nominal).")
print(f"Tolerance map: R ±1%; general C ±5%; selected capacitors {sorted(TIGHT_CAPS)} at ±1%; WIMA FKP2 candidate {sorted(MEDIUM_CAPS)} at ±2.5%.")
for cab in ("twin","bass"):
    print(f"TOP {cab.upper()} components by maximum sampled response sensitivity:")
    for worst,name,hz,signed,gain,tol in sorted(scores[cab],reverse=True)[:12]:
        print(f"  {name}: max |delta|={worst:.4f} dB at {hz} Hz (signed {signed:+.4f} dB); |delta@1k|={gain:.4f} dB; tolerance=±{tol*100:.1f}%")
for cab in ("twin","bass"):
    print(f"TOP {cab.upper()} components by absolute 1 kHz gain sensitivity:")
    for worst,name,hz,signed,gain,tol in sorted(scores[cab],key=lambda x:x[4],reverse=True)[:20]:
        print(f"  {name}: |delta@1k|={gain:.4f} dB; max |delta|={worst:.4f} dB at {hz} Hz; tolerance=±{tol*100:.1f}%")
print("LIMIT: R1.0 candidate tolerance map; independent one-at-a-time sensitivity about nominal; no interaction/corner proof; generic finite-GBW amplifier model only.")
