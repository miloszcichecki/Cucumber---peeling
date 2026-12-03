#!/usr/bin/env python3
"""Validate B03 forward Z11/Z21 against an independent forward voltage drive."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-b03-forward-port"
if not OUT.is_absolute(): OUT=ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
BASE=(ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir").read_text()
I=1e-9
def once(s,old,new,label):
    n=s.count(old)
    if n!=1: raise ValueError(f"{label}: expected exactly one occurrence, got {n}")
    return s.replace(old,new,1)
BASE=once(BASE,"ac dec 30 10 100k","ac dec 60 1 1Meg","361 point sweep")
def common(s):
    s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)","V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","AC-ground upstream input")
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1","* B03 fixture: isolate upstream tone stack.","disconnect tone stack")
    s=once(s,"C_VIB_DRY PV2 VIB_DRY 0.02u","* B03 fixture: open output port.","disconnect dry load")
    return s
def controls(s,body,label):
    s=once(s,"meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",body+"\nmeas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",label)
    for line in ("meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100\n","meas ac OUT_1KHZ FIND vdb(OUT_HOT) AT=1k\n","meas ac OUT_10KHZ FIND vdb(OUT_HOT) AT=10k\n","meas ac PHASE_1KHZ FIND vp(OUT_HOT) AT=1k\n","print OUT_100HZ OUT_1KHZ OUT_10KHZ PHASE_1KHZ\n"):
        s=s.replace(line,"")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)","* Original export omitted in M-020 forward-port validation.","remove canonical export")
    return s
def output(name,exprs):
    lines=[]
    for k,e in exprs: lines += [f"let {k}={e}",f"let {k}R=real({k})",f"let {k}I=imag({k})"]
    vec=[]
    for k,_ in exprs: vec += [f"{k}R",f"{k}I"]
    lines += ["set wr_singlescale","set wr_vecnames",f"wrdata artifacts/r0.7-b03-forward-port/data/{name}.dat "+" ".join(vec)]
    return "\n".join(lines)
def zex1():
    s=common(BASE)
    s=once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------",
           f"I_PORT1 0 GV2 DC 0 AC {I:g}\nI_PORT2 0 PV2 DC 0 AC 0\n\n* ------------------------- Input jacks: VIBRATO ------------------------------",
           "insert EX1 current sources")
    return controls(s,output("B03_Z_EX1",[("Z11","v(GV2)/1e-9"),("Z21","v(PV2)/1e-9")]),"EX1 Z extraction")
def forward():
    s=common(BASE)
    s=once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------",
           "V_B03_FWD_SRC FWD_SRC 0 DC 0 AC 1\nC_B03_FWD_AC FWD_SRC GV2 1F\n\n* ------------------------- Input jacks: VIBRATO ------------------------------",
           "insert forward AC source with DC isolation")
    return controls(s,output("B03_H_FORWARD",[("HFWD","v(PV2)/v(GV2)"),("I1FWD","-i(V_B03_FWD_SRC)"),("Z11FWD","v(GV2)/(-i(V_B03_FWD_SRC))"),("Z21FWD","v(PV2)/(-i(V_B03_FWD_SRC))")]),"direct forward transfer and Z-column check")
decks={"AB763_R0.7_B03_Z_EX1_M020_R0.1.cir":zex1(),"AB763_R0.7_B03_H_FORWARD_M020_R0.1.cir":forward()}
for n,c in decks.items(): (OUT/n).write_text(c)
print(f"Generated {len(decks)} B03 forward-port validation decks.")
