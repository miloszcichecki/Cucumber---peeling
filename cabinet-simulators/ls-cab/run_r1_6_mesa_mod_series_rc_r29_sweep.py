#!/usr/bin/env python3
"""Screen series-RC branch placed in parallel with R29."""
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
for r in ("1k","2.2k","4.7k","10k","22k","47k","100k","220k"):
    for c in ("22p","47p","100p","150p","220p","330p","470p","680p","1n"):
        name=f"SERIES_RC_R29_{r}_{c}"
        add=f"CADD a32a rcnode {c}\nRADD rcnode a32p {r}"
        cases.append((name,add))
results=[]
for name,add in cases:
    deck=BASE
    if add:
        deck=deck.replace("R29 a32a a32p 20k",f"R29 a32a a32p 20k\n{add}")
    results.append({"case":name,**metrics(run(deck,name))})
results.sort(key=lambda x:x["rms_50_20k"])
with (HERE/"LS_CAB_R1.6_MESA_MOD_SERIES_RC_R29_SWEEP.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=list(results[0]));w.writeheader();w.writerows(results)
with (HERE/"LS_CAB_R1.6_MESA_MOD_SERIES_RC_R29_SUMMARY.txt").open("w") as f:
    f.write("Series RC branch in parallel with R29; 12 V Mesa MOD; digitized white Mesa target.\n")
    f.write("CADD from a32a to rcnode; RADD from rcnode to a32p. No trace cuts.\n\nTop candidates:\n")
    for x in results[:20]:
        f.write(f"{x['case']}: total={x['rms_50_20k']:.3f} dB, low/mid={x['rms_50_5k']:.3f} dB, high={x['rms_5k_20k']:.3f} dB; ")
        f.write(" ".join(f"{freq}Hz {x[f'ls_{freq}']:+.2f}dB" for freq in (5000,7000,10000,15000,20000))+"\n")
    b=next(x for x in results if x["case"]=="BASE")
    f.write(f"\nBaseline total={b['rms_50_20k']:.3f} dB; high={b['rms_5k_20k']:.3f} dB\n")
print((HERE/"LS_CAB_R1.6_MESA_MOD_SERIES_RC_R29_SUMMARY.txt").read_text())
