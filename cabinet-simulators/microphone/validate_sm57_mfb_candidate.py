#!/usr/bin/env python3
"""Recalculate the first SM57 MFB E96 candidate and unity dry-plus-BPF summer."""
import math
import csv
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

# Two equal input resistors feed a non-inverting summer with gain 2.
# V+ = (Vdry + Vbpf)/2; Acl = 1 + Rf/Rg = 2 => Vout = Vdry + Vbpf.
rdry = rbpf = rg = rf = 10e3
gdry, gbpf = 1/rdry, 1/rbpf
acl = 1 + rf/rg
dry_coeff = acl*gdry/(gdry+gbpf)
bpf_coeff = acl*gbpf/(gdry+gbpf)
assert abs(dry_coeff-1.0) < 1e-12
assert abs(bpf_coeff-1.0) < 1e-12
print(f"SUMMER: dry coefficient={dry_coeff:.6f}, restored-BPF coefficient={bpf_coeff:.6f} — PASS")

fc_hp = 1/(2*math.pi*(102e3+310)*12e-9)
fc_lp = 1/(2*math.pi*15.8e3*1e-9)
print(f"HP candidate: {fc_hp:.2f} Hz; LP candidate: {fc_lp:.2f} Hz")
print("PASS: E96 component synthesis arithmetic and ideal summer weighting")
