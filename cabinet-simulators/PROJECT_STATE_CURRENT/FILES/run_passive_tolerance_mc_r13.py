#!/usr/bin/env python3
"""Deterministic passive-tolerance Monte Carlo for both cabinet PEQ networks.

Candidate R1.1: selected summer/inverter resistors +/-0.1%, selected Bassman and Twin capacitors +/-1%, general R +/-1%, general C +/-5%.
Uses the generic finite-GBW amplifier deck; does not model correlated lots,
temperature coefficients, electrolytic ageing, op-amp nonlinearities or speaker spread.
"""
from pathlib import Path
import math, random, re, subprocess, tempfile, sys

ROOT = Path.cwd()
SOURCE = ROOT / "cabinet-simulators/CAB_FENDER_PEQ_FINITE_GBW_TEST_R0.1.cir"
SAMPLES = 512
SEED = 20261206
R_TOL = 0.01
TIGHT_RESISTORS = {"R_TW_SUM_FB","R_TW_DRY","R_TW_INV_IN","R_TW_INV_FB","R_TW_GND","R_TW_FB","R_B_SUM_FB","R_B_DRY","R_B_INV_IN","R_B_INV_FB"}
TIGHT_R_TOL = 0.001
C_TOL = 0.05
TIGHT_CAPS = {"C_B1_1","C_B1_2","C_B1_3","C_B2_1","C_B2_2","C_B2_3","C_B_LP2","C_B3_INV","C_B1_INV","C_TW_HP2_1","C_TW_HP2_2","C_TW_DIPOLE","C_TW_LP2"}
TIGHT_C_TOL = 0.01
MEDIUM_CAPS = {"C_B1_OUT","C_B2_INV","C_B2_OUT","C_B3_OUT","C_B4_OUT"}
MEDIUM_C_TOL = 0.025
POINTS = [40,70,100,150,200,500,1000,1500,2000,3000,4000,6000,8000,10000]
NAMES = [f"{p}HZ" for p in POINTS]
def key(prefix, p):
    return f"{prefix.lower()}_{p}hz"

def run(deck_text, label):
    with tempfile.NamedTemporaryFile("w", suffix=".cir", dir=ROOT, delete=False) as f:
        f.write(deck_text); path=Path(f.name)
    try:
        p=subprocess.run(["ngspice","-b",str(path)],cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        if p.returncode:
            raise RuntimeError(f"{label}: ngspice exit {p.returncode}\n{p.stdout[-5000:]}")
        if re.search(r"(?i)(Error:|Fatal error|unknown device|no such vector|singular matrix|Timestep too small)",p.stdout):
            raise RuntimeError(f"{label}: ngspice diagnostic\n{p.stdout[-5000:]}")
        values={}
        for cab in ("TWIN","BASS"):
            for pnt in POINTS:
                k=key(cab,pnt)
                m=re.search(rf"(?im)^\s*{k}\s*=\s*([0-9.eE+-]+)",p.stdout)
                if not m: raise RuntimeError(f"{label}: missing {k}\n{p.stdout[-2000:]}")
                v=float(m.group(1))
                if not math.isfinite(v) or v<=0: raise RuntimeError(f"{label}: invalid {k}={v}")
                values[(cab,pnt)]=v
        return values
    finally:
        path.unlink(missing_ok=True)

source=SOURCE.read_text()
# Confirm the exact passive inventory before running; only physical R/C elements are varied.
lines=source.splitlines()
inventory=[]
for i,line in enumerate(lines):
    s=line.strip()
    if not s or s.startswith("*"): continue
    m=re.match(r"^([RC][A-Za-z0-9_]+)\s+(?:[^\s]+\s+){1,2}([^\s]+)(?:\s|$)",s,re.I)
    if m: inventory.append((i,m.group(1),m.group(2)))
if len(inventory)<50: raise SystemExit(f"FAIL: passive inventory unexpectedly small: {len(inventory)}")
rng=random.Random(SEED)
nominal=run(source,"nominal")
rows=[]
for sample in range(SAMPLES):
    factors={}
    for _,name,value in inventory:
        tol=(TIGHT_R_TOL if name in TIGHT_RESISTORS else R_TOL) if name.upper().startswith("R") else (TIGHT_C_TOL if name in TIGHT_CAPS else (MEDIUM_C_TOL if name in MEDIUM_CAPS else C_TOL))
        factors[name]=1.0+rng.uniform(-tol,tol)
    varied=[]
    for i,line in enumerate(lines):
        s=line.strip()
        if not s or s.startswith("*"): varied.append(line); continue
        m=re.match(r"^([RC][A-Za-z0-9_]+)(\s+[^\s]+\s+[^\s]+\s+)([^\s]+)(.*)$",line,re.I)
        if m and m.group(1) in factors:
            vm=re.fullmatch(r"([0-9.]+)(meg|[tgkmunpf]?)",m.group(3),re.I)
            if not vm: varied.append(line); continue
            scale={"":1.0,"t":1e12,"g":1e9,"meg":1e6,"k":1e3,"m":1e-3,"u":1e-6,"n":1e-9,"p":1e-12,"f":1e-15}[vm.group(2).lower()]
            val=float(vm.group(1))*scale
            varied.append(f"{m.group(1)}{m.group(2)}{val*factors[m.group(1)]:.12g}{m.group(4)}")
        else: varied.append(line)
    got=run("\n".join(varied)+"\n",f"sample-{sample+1}")
    for cab in ("TWIN","BASS"):
        for pnt in POINTS:
            db=20*math.log10(got[(cab,pnt)]/nominal[(cab,pnt)])
            rows.append((sample+1,cab,pnt,db))
print(f"PASS: {SAMPLES} deterministic Monte Carlo samples; {len(inventory)} passive elements perturbed (general R ±{R_TOL*100:.0f}%, targeted {sorted(TIGHT_RESISTORS)} at ±{TIGHT_R_TOL*100:.1f}%; general C ±{C_TOL*100:.0f}%, targeted {sorted(TIGHT_CAPS)} at ±{TIGHT_C_TOL*100:.0f}%; WIMA FKP2 candidate {sorted(MEDIUM_CAPS)} at ±{MEDIUM_C_TOL*100:.1f}%).")
print(f"Seed: {SEED}; measured points per cabinet: {len(POINTS)}; total sample checkpoints: {len(rows)}.")
for cab in ("TWIN","BASS"):
    subset=[r for r in rows if r[1]==cab]
    worst=max(subset,key=lambda r:abs(r[3]))
    lo=min(subset,key=lambda r:r[3]); hi=max(subset,key=lambda r:r[3])
    print(f"{cab}: worst deviation {worst[3]:+.3f} dB at {worst[2]} Hz (sample {worst[0]}); envelope {lo[3]:+.3f} to {hi[3]:+.3f} dB.")
    gains=[r[3] for r in subset if r[2]==1000]
    print(f"{cab}: 1 kHz gain deviation range {min(gains):+.3f} to {max(gains):+.3f} dB.")
print("LIMIT: random independent tolerance sample using candidate R1.1 precision map; not exhaustive all-component worst-case proof; finite-GBW generic op-amp model only.")
