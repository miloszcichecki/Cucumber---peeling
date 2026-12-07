#!/usr/bin/env python3
"""Extract phase/gain margins from complex loop-gain vectors exported by ngspice."""
from pathlib import Path
import math,sys
import numpy as np

def load(path):
    rows=[]
    for line in Path(path).read_text(encoding="utf-8",errors="replace").splitlines():
        p=line.split()
        if len(p)<3:
            continue
        try:
            rows.append((float(p[0]),float(p[1]),float(p[2])))
        except ValueError:
            continue
    if len(rows)<100:
        raise SystemExit(f"FAIL: insufficient loop-gain data in {path}")
    a=np.asarray(rows,float)
    if np.any(~np.isfinite(a)) or np.any(a[:,0]<=0):
        raise SystemExit(f"FAIL: invalid loop-gain data in {path}")
    f=a[:,0]; z=a[:,1]+1j*a[:,2]
    mag=np.abs(z); db=20*np.log10(np.maximum(mag,1e-300))
    phase=np.unwrap(np.angle(z))*180/np.pi
    return f,db,phase

def crossings(x,y,target):
    out=[]
    d=y-target
    for i in range(len(d)-1):
        if d[i]==0:
            out.append((x[i],i,0.0))
        elif d[i]*d[i+1]<0:
            frac=(target-y[i])/(y[i+1]-y[i])
            lx=np.log10(x[i])+frac*(np.log10(x[i+1])-np.log10(x[i]))
            out.append((10**lx,i,frac))
    return out

path=sys.argv[1]
f,db,phase=load(path)
ugfs=crossings(f,db,0.0)
if not ugfs:
    raise SystemExit(f"FAIL: no 0 dB loop-gain crossing in {path}")
pms=[]
for fu,i,t in ugfs:
    ph=phase[i]+t*(phase[i+1]-phase[i])
    pms.append(180.0+ph)
pm=min(pms)
gm_cross=crossings(f,phase,-180.0)
if gm_cross:
    gms=[]
    for fg,i,t in gm_cross:
        gdb=db[i]+t*(db[i+1]-db[i])
        gms.append(-gdb)
    gm=min(gms)
else:
    gm=float("inf")
if math.isfinite(gm):
    gm_text=f"{gm:.2f} dB"
else:
    gm_text="no -180 deg crossing in 1 Hz–100 MHz sweep"
print(f"{Path(path).stem}: UGF={min(x[0] for x in ugfs):.3g} Hz; PM_min={pm:.2f} deg; GM={gm_text}")
if pm<45.0:
    raise SystemExit(f"FAIL: phase margin {pm:.2f} deg < 45 deg")
if gm<6.0:
    raise SystemExit(f"FAIL: gain margin {gm:.2f} dB < 6 dB")
print("PASS: loop-gain phase/gain margin gates met.")
