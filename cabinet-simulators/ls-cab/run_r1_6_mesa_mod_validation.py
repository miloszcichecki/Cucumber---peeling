#!/usr/bin/env python3
"""Independent 12 V Mesa-MOD Monte Carlo and large-signal validation."""
import csv, math, random, re, subprocess, tempfile
from pathlib import Path

HERE=Path(__file__).resolve().parent
BASE=(HERE/"LS_CAB_TL072_R1.6_MESA_MOD_12V.cir").read_text()
RLINE=re.compile(r"^(R[0-9]+[A-Z]?)\s+(\S+)\s+(\S+)\s+([^\s;]+)(.*)$",re.I)
CLINE=re.compile(r"^(C[0-9]+)\s+(\S+)\s+(\S+)\s+([^\s;]+)(.*)$",re.I)
def val(s):
    m=re.fullmatch(r"([+-]?(?:\d+(?:\.\d*)?|\.\d+))([a-zA-Z]*)",s)
    if not m: raise ValueError(s)
    scale={"":1,"meg":1e6,"k":1e3,"m":1e-3,"u":1e-6,"n":1e-9,"p":1e-12}
    return float(m.group(1))*scale[m.group(2).lower()]
def spice(x): return f"{x:.12g}"
def run(deck_text, expected, label):
    with tempfile.TemporaryDirectory() as td:
        td=Path(td); deck=td/"case.cir"; dat=td/"case.dat"
        deck_text=deck_text.replace(expected,str(dat))
        deck.write_text(deck_text)
        p=subprocess.run(["ngspice","-b",str(deck)],capture_output=True,text=True,cwd=HERE)
        if p.returncode: raise RuntimeError(f"{label}: {(p.stdout+p.stderr)[-1800:]}")
        if not dat.exists(): raise RuntimeError(f"{label}: no data file\n{p.stdout[-1200:]}")
        rows=[]
        for line in dat.read_text().splitlines():
            a=line.split()
            try:
                nums=[float(x) for x in a]
                rows.append(nums)
            except ValueError: pass
        return rows,p.stdout+p.stderr

# Parse only actual fixed resistors/capacitors in the MOD deck; preserve trim pot.
rnames=[]; cnames=[]
for line in BASE.splitlines():
    m=RLINE.match(line)
    if m and m.group(1).upper() not in ("R2A","R2B","RLOAD"):
        rnames.append(m.group(1).upper())
    m=CLINE.match(line)
    if m: cnames.append((m.group(1).upper(),val(m.group(4))))
assert len(rnames)==30, f"Expected 30 fixed resistors, got {len(rnames)}"
assert len(cnames)==27, f"Expected 27 capacitors, got {len(cnames)}"
assert ".param VSUP=12" in BASE and "C7 n1 nb 1.5n" in BASE
assert "R8 nb 0 1.8k" in BASE and "R15 p2 0 39k" in BASE

def perturb_deck(rf,cf):
    lines=[]
    for line in BASE.splitlines():
        m=RLINE.match(line)
        if m and m.group(1).upper() in rf:
            line=f"{m.group(1)} {m.group(2)} {m.group(3)} {spice(val(m.group(4))*rf[m.group(1).upper()])}{m.group(5)}"
        m=CLINE.match(line)
        if m and m.group(1).upper() in cf:
            line=f"{m.group(1)} {m.group(2)} {m.group(3)} {spice(val(m.group(4))*cf[m.group(1).upper()])}{m.group(5)}"
        lines.append(line)
    return "\n".join(lines)+"\n"

def ac_metrics(rows):
    # ngspice wrdata: frequency, real(vout), imag(vout)
    rows=[x for x in rows if len(x)>=3 and x[0]>0]
    if len(rows)<350: raise RuntimeError(f"Only {len(rows)} AC rows")
    def at(f):
        x=min(rows,key=lambda z:abs(math.log(z[0]/f)))
        return 20*math.log10(max(1e-30,math.hypot(x[1],x[2])))
    ref=at(1000)
    return {f"g{f}":at(f)-ref for f in (50,100,150,200,500,1000,2000,3000,5000,7000,10000,15000,20000)}

rng=random.Random(20261209)
records=[]
for n in range(120):
    rf={name:rng.uniform(.99,1.01) for name in rnames}
    cf={}
    for name,c in cnames:
        # Explicit procurement assumptions: 100u electrolytics ±20%;
        # 470p/100n ceramics ±10%; remaining film caps ±5%.
        tol=.20 if abs(c-100e-6)<1e-10 else (.10 if c in (470e-12,100e-9) else .05)
        cf[name]=rng.uniform(1-tol,1+tol)
    rows,_=run(perturb_deck(rf,cf),"LS_CAB_TL072_R1.6_MESA_MOD_12V_AC.dat",f"MC-{n+1}")
    m=ac_metrics(rows)
    records.append({"sample":n+1,**m})
fields=["sample"]+[f"g{f}" for f in (50,100,150,200,500,1000,2000,3000,5000,7000,10000,15000,20000)]
with (HERE/"LS_CAB_R1.6_MESA_MOD_MC.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(records)

# Transient: 1 kHz sine, amplitude sweep. Analyze steady-state last 5 ms.
trans=[]
for amp in (.01,.1,.5,1.0,2.0,4.0,8.0,12.0,16.0,24.0,32.0,40.0,48.0,56.0,64.0):
    t=BASE.replace("VIN in 0 AC 1",f"VIN in 0 SIN(0 {amp} 1000)")
    t=t.replace("ac dec 133 20 20k", "tran 2u 100m 0 2u")
    t=t.replace("wrdata LS_CAB_TL072_R1.6_MESA_MOD_12V_AC.dat v(out)",
      "wrdata LS_CAB_TL072_R1.6_MESA_MOD_12V_AC.dat time v(out) v(o1) v(o2) v(o3) v(a31o) v(a32o)")
    rows,log=run(t,"LS_CAB_TL072_R1.6_MESA_MOD_12V_AC.dat",f"TRAN-{amp}")
    rows=[x for x in rows if len(x)>=8 and x[0]>=.090]
    if len(rows)<100: raise RuntimeError(f"Transient {amp} V: insufficient points ({len(rows)})")
    # Estimate fundamental and harmonics by least-squares sine/cosine projection.
    dt=[x[0] for x in rows]
    def thd(col):
        y=[x[col]-sum(x[col] for x in rows)/len(rows) for x in rows]
        def mag(h):
            w=2*math.pi*1000*h
            a=sum(v*math.cos(w*t) for v,t in zip(y,dt))*2/len(y)
            b=sum(v*math.sin(w*t) for v,t in zip(y,dt))*2/len(y)
            return math.hypot(a,b)
        fundamental=mag(1)
        return math.sqrt(sum(mag(h)**2 for h in range(2,11)))/max(fundamental,1e-15)*100
    outvals=[x[2] for x in rows]
    stages=[[x[i] for x in rows] for i in range(3,8)]
    trans.append({"input_peak_V":amp,"output_min_V":min(outvals),"output_max_V":max(outvals),
      "output_pp_V":max(outvals)-min(outvals),"output_THD_percent":thd(2),
      "max_internal_node_min_V":min(min(s) for s in stages),
      "max_internal_node_max_V":max(max(s) for s in stages),
      "max_internal_node_THD_percent":max(thd(i) for i in range(3,8))})
with (HERE/"LS_CAB_R1.6_MESA_MOD_TRANSIENT.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(trans[0])); w.writeheader(); w.writerows(trans)

# Output-load and capacitive-load checks at 12 V.
load_records=[]
for load in ("10k","47k","100k","470k","1Meg","10Meg"):
    t=BASE.replace("RLOAD out 0 1Meg",f"RLOAD out 0 {load}")
    rows,_=run(t,"LS_CAB_TL072_R1.6_MESA_MOD_12V_AC.dat",f"LOAD-{load}")
    m=ac_metrics(rows)
    load_records.append({"load":load,**m})
for cap in ("100p","1n","10n"):
    t=BASE.replace("RLOAD out 0 1Meg","RLOAD out 0 1Meg\nCLOAD out 0 "+cap)
    rows,_=run(t,"LS_CAB_TL072_R1.6_MESA_MOD_12V_AC.dat",f"CLOAD-{cap}")
    m=ac_metrics(rows)
    load_records.append({"load":"1Meg+C"+cap,**m})
with (HERE/"LS_CAB_R1.6_MESA_MOD_LOADS.csv").open("w",newline="") as f:
    fields=["load"]+[f"g{x}" for x in (50,100,150,200,500,1000,2000,3000,5000,7000,10000,15000,20000)]
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(load_records)

with (HERE/"LS_CAB_R1.6_MESA_MOD_VALIDATION_SUMMARY.txt").open("w") as f:
    f.write("LS-Cab Mesa MOD 12 V independent validation\n")
    f.write("Circuit values: C7=1.5nF, R8=1.8k, R15=39k; C29=470pF unchanged.\n")
    f.write("Model: TI SLOJ067 TL072; ngspice 45.2 expected.\n")
    f.write("Monte Carlo: 120 seeded trials; resistors ±1%, film caps ±5%, ceramics ±10%, 100u electrolytics ±20% (procurement assumptions, not source-specified).\n")
    for key in fields[1:]:
        v=sorted(x[key] for x in records)
        f.write(f"{key}: min={v[0]:.3f} dB, median={v[len(v)//2]:.3f} dB, max={v[-1]:.3f} dB, span={v[-1]-v[0]:.3f} dB\n")
    f.write("\nTransient 1 kHz input amplitude sweep (amplitude is sine peak):\n")
    for x in trans:
        f.write(f"{x['input_peak_V']:.3f} Vpk: output {x['output_pp_V']:.4f} Vpp, output THD={x['output_THD_percent']:.3f}%, internal-node THD max={x['max_internal_node_THD_percent']:.3f}%, internal node range={x['max_internal_node_min_V']:.3f}..{x['max_internal_node_max_V']:.3f} V\n")
    f.write("\nOutput load checks (normalized to 1 kHz):\n")
    for x in load_records:
        f.write(f"{x['load']}: 50Hz={x['g50']:.2f}dB, 5kHz={x['g5000']:.2f}dB, 10kHz={x['g10000']:.2f}dB, 20kHz={x['g20000']:.2f}dB\n")
print((HERE/"LS_CAB_R1.6_MESA_MOD_VALIDATION_SUMMARY.txt").read_text())
