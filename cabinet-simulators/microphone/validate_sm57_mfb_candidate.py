#!/usr/bin/env python3
"""Recalculate the first SM57 MFB E96 candidate and unity dry-plus-BPF summer."""
import math
import csv
import itertools
from pathlib import Path

HERE = Path(__file__).resolve().parent
POINTS = HERE / "SM57_ON_AXIS_DIGITIZED_APPROX_R0.1.csv"

C = 1e-9
SECTIONS = [
    {"name":"Peak 1","target_f":5360.0,"target_q":1.3335,"target_gain":1.3355,
     "r1":29.4e3,"r2":78.7e3,"r3":17.8e3},
    {"name":"Peak 2","target_f":10513.0,"target_q":3.7553,"target_gain":0.6032,
     "r1":93.1e3,"r2":113e3,"r3":2.05e3},
]

for s in SECTIONS:
    f0 = math.sqrt((s["r1"]+s["r3"])/(s["r1"]*s["r2"]*s["r3"]))/(2*math.pi*C)
    q = math.pi*f0*s["r2"]*C
    gain = s["r2"]/(2*s["r1"])
    ef = 100*(f0/s["target_f"]-1)
    eq = 100*(q/s["target_q"]-1)
    eg = 100*(gain/s["target_gain"]-1)
    assert abs(ef) < 1.0, (s["name"],"f0 error",ef)
    assert abs(eq) < 1.0, (s["name"],"Q error",eq)
    assert abs(eg) < 2.0, (s["name"],"gain error",eg)
    print(f'{s["name"]}: f0={f0:.2f} Hz ({ef:+.3f}%), Q={q:.5f} ({eq:+.3f}%), |Am|={gain:.6f} ({eg:+.3f}%)')

# Matched unity-difference summer:
# V+ = Vdry/2; with Rfb/Rmfb=1, Vout = 2*V+ - Vmfb = Vdry - Vmfb.
# Since the MFB stage is inverting, this is the required positive dry + BPF sum.
rdry = rgnd = rmfb = rfb = 10e3
vplus_coeff = rgnd/(rdry+rgnd)
dry_coeff = 2*vplus_coeff
mfb_coeff = -rfb/rmfb
assert abs(dry_coeff-1.0) < 1e-12
assert abs(mfb_coeff+1.0) < 1e-12
print(f"DIFFERENCE SUMMER: dry coefficient={dry_coeff:.6f}, MFB-output coefficient={mfb_coeff:.6f} — PASS")

# Critical MFB networks use 0.1% THT resistors and matched 1% capacitor pairs.
# Enumerate all resistor/capacitor tolerance corners with C1=C2 tracking.
for s in SECTIONS:
    corners=[]
    for a,b,d,cap in itertools.product((-1,1), repeat=4):
        r1=s["r1"]*(1+0.001*a)
        r2=s["r2"]*(1+0.001*b)
        r3=s["r3"]*(1+0.001*d)
        c=1e-9*(1+0.01*cap)
        f0=math.sqrt((r1+r3)/(r1*r2*r3*c*c))/(2*math.pi)
        q=math.pi*f0*r2*c
        gain=r2/(2*r1)
        corners.append((f0,q,gain))
    fvals=[x[0] for x in corners]; qvals=[x[1] for x in corners]; gvals=[x[2] for x in corners]
    ef=max(abs(100*(min(fvals)/s["target_f"]-1)),abs(100*(max(fvals)/s["target_f"]-1)))
    eq=max(abs(100*(min(qvals)/s["target_q"]-1)),abs(100*(max(qvals)/s["target_q"]-1)))
    eg=max(abs(100*(min(gvals)/s["target_gain"]-1)),abs(100*(max(gvals)/s["target_gain"]-1)))
    assert ef < 1.7, (s["name"],"corner f0 error",ef)
    assert eq < 0.25, (s["name"],"corner Q error",eq)
    assert eg < 1.0, (s["name"],"corner gain error",eg)
    print(f'{s["name"]} corners: f0={min(fvals):.1f}..{max(fvals):.1f} Hz; Q={min(qvals):.5f}..{max(qvals):.5f}; |Am|={min(gvals):.5f}..{max(gvals):.5f} — PASS')

fc_hp = 1/(2*math.pi*(102e3+310)*12e-9)
fc_lp = 1/(2*math.pi*15.8e3*1e-9)
print(f"HP candidate: {fc_hp:.2f} Hz; LP candidate: {fc_lp:.2f} Hz")
print("PASS: E96 component synthesis, matched-difference summer and 0.1%/1% MFB corner arithmetic")
