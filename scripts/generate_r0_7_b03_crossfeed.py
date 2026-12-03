#!/usr/bin/env python3
"""Generate B03 local-transfer and shared-neighbour crossfeed diagnostics."""
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-b03-crossfeed"
if not OUT.is_absolute():
    OUT=ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
BASE=(ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir").read_text()

def once(s,old,new,label):
    n=s.count(old)
    if n!=1:
        raise ValueError(f"{label}: expected exactly one occurrence, got {n}")
    return s.replace(old,new,1)

BASE=once(BASE,"ac dec 30 10 100k","ac dec 60 1 1Meg","set M-015 361-point 1 Hz–1 MHz sweep")

def controls(s,body,label):
    s=once(s,"meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",
           body+"\nmeas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",label+" AC body")
    for line in (
        "meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100\n",
        "meas ac OUT_1KHZ FIND vdb(OUT_HOT) AT=1k\n",
        "meas ac OUT_10KHZ FIND vdb(OUT_HOT) AT=10k\n",
        "meas ac PHASE_1KHZ FIND vp(OUT_HOT) AT=1k\n",
        "print OUT_100HZ OUT_1KHZ OUT_10KHZ PHASE_1KHZ\n",
    ):
        s=s.replace(line,"")
    s=once(s,
        "wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
        "* Original full-output export omitted in B03 crossfeed diagnostic.",
        "output export")
    return s

def export_pair(name,expressions):
    lines=[]
    for key,expr in expressions:
        lines += [f"let {key}={expr}",f"let {key}R=real({key})",f"let {key}I=imag({key})"]
    vectors=[]
    for key,_ in expressions:
        vectors += [f"{key}R",f"{key}I"]
    lines += ["set wr_singlescale","set wr_vecnames",
              f"wrdata artifacts/r0.7-b03-crossfeed/data/{name}.dat "+" ".join(vectors)]
    return "\n".join(lines)

def local_h():
    s=BASE
    s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
           "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)",
           "zero upstream Vibrato input")
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1",
           "* B03 local-transfer fixture: isolate the V2B grid from the upstream tone stack.",
           "disconnect upstream tone stack")
    marker="* ------------------------- Input jacks: VIBRATO ------------------------------"
    s=once(s,marker,"V_B03_IN GV2 0 DC 0 AC 1\n\n"+marker,"insert independent B03 input source")
    body=export_pair("B03_LOCAL_H",[("H_LOCAL","v(PV2)/v(GV2)")])
    return controls(s,body,"B03 local H")

def crossfeed():
    s=BASE
    marker="* ------------------------- Input jacks: VIBRATO ------------------------------"
    s=once(s,marker,"V_B03_CLAMP GV2 0 DC 0 AC 0\n\n"+marker,"insert B03 AC-ground clamp")
    body=export_pair("B03_CROSSFEED",[("H_XFEED","v(PV2)/v(JV1)")])
    return controls(s,body,"B03 crossfeed")

def full_h():
    body=export_pair("B03_FULL",[("H_FULL","v(PV2)/v(JV1)"),("H_INPUT","v(GV2)/v(JV1)")])
    return controls(BASE,body,"full connected H and B03 input")

for name,fn in (
    ("AB763_R0.7_B03_LOCAL_H_R0.1.cir",local_h),
    ("AB763_R0.7_B03_CROSSFEED_R0.1.cir",crossfeed),
    ("AB763_R0.7_B03_FULL_H_R0.1.cir",full_h),
):
    p=OUT/name
    p.write_text(fn())
    print(p)
