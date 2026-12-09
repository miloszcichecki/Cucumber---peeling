#!/usr/bin/env python3
"""Evaluate reversible underside add-ons around R29 on the 12 V Mesa MOD."""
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
        deck=deck.replace("LS_CAB_TL072_R1.6_MESA_MOD_12V_AC.dat",str(dat))
        cir.write_text(deck)
        p=subprocess.run(["ngspice","-b",str(cir)],capture_output=True,text=True,cwd=HERE)
        if p.returncode or not dat.exists():
            raise RuntimeError(f"{label}: {(p.stdout+p.stderr)[-2500:]}")
        rows=[]
        for line in dat.read_text().splitlines():
            a=line.split()
            try:
                z=[float(v) for v in a]
                if len(z)>=3 and z[0]>0: rows.append(z[:3])
            except ValueError: pass
        if len(rows)<350: raise RuntimeError(f"{label}: {len(rows)} AC rows")
        return rows
def db_at(rows,f):
    # Interpolate dB magnitude on log-frequency axis.
    pts=[(math.log(x[0]),20*math.log10(max(1e-30,math.hypot(x[1],x[2])))) for x in rows]
    x=math.log(f)
    for i in range(1,len(pts)):
        if pts[i-1][0]<=x<=pts[i][0]:
            a,b=pts[i-1],pts[i]
            return a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])
    return min(pts,key=lambda p:abs(p[0]-x))[1]
def metrics(rows):
    vals={f:db_at(rows,f) for f in FREQS}
    ref=vals[1000]
    err={f:vals[f]-ref-target[f] for f in FREQS}
    rms=lambda fs:math.sqrt(sum(err[f]**2 for f in fs)/len(fs))
    return {"rms_50_5k":rms([f for f in FREQS if f<=5000]),
            "rms_5k_20k":rms([f for f in FREQS if f>=5000]),
            "rms_50_20k":rms(FREQS),
            **{f"ls_{f}":round(vals[f]-ref,4) for f in FREQS},
            **{f"err_{f}":round(err[f],4) for f in FREQS}}
cases=[("BASE","none")]
for c in ("22p","33p","47p","68p","100p","150p","220p","330p","470p","680p","1n","1.5n","2.2n"):
    cases.append((f"C_R29_{c}",f"CADD a32a a32p {c}"))
for r in ("100k","220k","330k","470k","1Meg"):
    cases.append((f"R_R29_{r}",f"RADD a32a a32p {r}"))
for c in ("47p","100p","220p","330p","470p"):
    for r in ("100k","220k"):
        cases.append((f"CR_R29_{c}_{r}",f"CADD a32a a32p {c}\nRADD a32a a32p {r}"))
results=[]
for name,element in cases:
    deck=BASE
    if element!="none":
        deck=deck.replace("R29 a32a a32p 20k",f"R29 a32a a32p 20k\n{element}")
    m=metrics(run(deck,name))
    results.append({"case":name,**m})
results.sort(key=lambda x:x["rms_50_20k"])
fields=list(results[0].keys())
with (HERE/"LS_CAB_R1.6_MESA_MOD_R29_ADDON_SWEEP.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(results)
with (HERE/"LS_CAB_R1.6_MESA_MOD_R29_ADDON_SUMMARY.txt").open("w") as f:
    f.write("R29 underside add-on sweep; 12 V Mesa MOD; target white Mesa trace.\n")
    f.write("Add-on C is in parallel with R29 (a32a to a32p); add-on R is in parallel with R29.\n")
    f.write("No PCB trace cuts or topology replacement; model-only screening.\n\n")
    f.write("Best candidates by 50 Hz–20 kHz RMS:\n")
    for x in results[:12]:
        f.write(f"{x['case']}: total={x['rms_50_20k']:.3f} dB, low/mid={x['rms_50_5k']:.3f} dB, high={x['rms_5k_20k']:.3f} dB; ")
        f.write(" ".join(f"{freq}Hz {x[f'ls_{freq}']:+.2f}dB" for freq in (5000,7000,10000,15000,20000))+"\n")
    base=next(x for x in results if x["case"]=="BASE")
    f.write(f"\nBaseline: total={base['rms_50_20k']:.3f} dB, low/mid={base['rms_50_5k']:.3f} dB, high={base['rms_5k_20k']:.3f} dB\n")
print((HERE/"LS_CAB_R1.6_MESA_MOD_R29_ADDON_SUMMARY.txt").read_text())
