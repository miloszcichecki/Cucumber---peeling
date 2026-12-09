#!/usr/bin/env python3
"""Screen reversible series-RC shunt add-ons at output of 12 V Mesa MOD."""
import csv, math, subprocess, tempfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
BASE=(HERE/"LS_CAB_TL072_R1.6_MESA_MOD_12V.cir").read_text()
REF=HERE/"LS_CAB_PDF_MESA_LSCAB_R1.6_DIGITIZED_R0.1.csv"
FREQS=[50,100,150,200,500,1000,2000,3000,5000,7000,10000,15000,20000]
with REF.open() as f:
    target={int(float(r["frequency_hz"])):float(r["mesa_white_db_rel_1khz"]) for r in csv.DictReader(f)}
def run(deck,label):
    with tempfile.TemporaryDirectory() as td:
        td=Path(td); dat=td/"ac.dat"; cir=td/"case.cir"
        cir.write_text(deck.replace("LS_CAB_TL072_R1.6_MESA_MOD_12V_AC.dat",str(dat)))
        p=subprocess.run(["ngspice","-b",str(cir)],capture_output=True,text=True,cwd=HERE)
        if p.returncode or not dat.exists(): raise RuntimeError(f"{label}: {(p.stdout+p.stderr)[-1800:]}")
        rows=[]
        for line in dat.read_text().splitlines():
            a=line.split()
            try:
                z=[float(v) for v in a]
                if len(z)>=3 and z[0]>0: rows.append(z[:3])
            except ValueError: pass
        if len(rows)<350: raise RuntimeError(f"{label}: only {len(rows)} rows")
        return rows
def dbat(rows,f):
    p=[(math.log(x[0]),20*math.log10(max(1e-30,math.hypot(x[1],x[2])))) for x in rows]
    x=math.log(f)
    for i in range(1,len(p)):
        if p[i-1][0]<=x<=p[i][0]:
            a,b=p[i-1],p[i]
            return a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])
    return min(p,key=lambda q:abs(q[0]-x))[1]
def metrics(rows):
    v={f:dbat(rows,f) for f in FREQS}; ref=v[1000]
    e={f:v[f]-ref-target[f] for f in FREQS}
    rms=lambda fs:math.sqrt(sum(e[f]**2 for f in fs)/len(fs))
    return {"rms_50_5k":rms([f for f in FREQS if f<=5000]),"rms_5k_20k":rms([f for f in FREQS if f>=5000]),"rms_50_20k":rms(FREQS),
            **{f"ls_{f}":round(v[f]-ref,4) for f in FREQS},**{f"err_{f}":round(e[f],4) for f in FREQS}}
cases=[("BASE","")]
for r in ("100","150","220","330","470","680","1k","1.5k","2.2k","3.3k","4.7k"):
    for c in ("470p","1n","2.2n","4.7n","10n"):
        name=f"OUT_RC_{r}_{c}"
        add=f"RADD out rcnode {r}\nCADD rcnode 0 {c}"
        cases.append((name,add))
results=[]
for name,add in cases:
    deck=BASE
    if add:
        deck=deck.replace("RLOAD out 0 1Meg",add+"\nRLOAD out 0 1Meg")
    results.append({"case":name,**metrics(run(deck,name))})
results.sort(key=lambda x:x["rms_50_20k"])
with (HERE/"LS_CAB_R1.6_MESA_MOD_OUTPUT_RC_SWEEP.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(results[0]));w.writeheader();w.writerows(results)
with (HERE/"LS_CAB_R1.6_MESA_MOD_OUTPUT_RC_SUMMARY.txt").open("w") as f:
    f.write("Output series-RC shunt add-on sweep; all elements added at output connector to ground.\n")
    f.write("No PCB cuts; model-only screening against digitized white Mesa trace.\n\nTop candidates:\n")
    for x in results[:15]:
        f.write(f"{x['case']}: total={x['rms_50_20k']:.3f} dB, low/mid={x['rms_50_5k']:.3f} dB, high={x['rms_5k_20k']:.3f} dB; ")
        f.write(" ".join(f"{freq}Hz {x[f'ls_{freq}']:+.2f}dB" for freq in (5000,7000,10000,15000,20000))+"\n")
    b=next(x for x in results if x["case"]=="BASE")
    f.write(f"\nBaseline total={b['rms_50_20k']:.3f} dB; high={b['rms_5k_20k']:.3f} dB\n")
print((HERE/"LS_CAB_R1.6_MESA_MOD_OUTPUT_RC_SUMMARY.txt").read_text())
