#!/usr/bin/env python3
"""Measure the original reverb load without removing V2B or changing its DC operating point."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-b03-op-preserved-reverb-load"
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
    return once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)","V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","AC-ground upstream guitar source")
def source(s):
    return once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------",
                "V_B03_IN_SRC B03_IN_SRC 0 DC 0 AC 1\nC_B03_IN_AC B03_IN_SRC GV2 1\n\n* ------------------------- Input jacks: VIBRATO ------------------------------",
                "insert DC-preserving 1 F AC input")
def output(name,exprs):
    lines=[]
    for k,e in exprs: lines += [f"let {k}={e}",f"let {k}R=real({k})",f"let {k}I=imag({k})"]
    vec=[]
    for k,_ in exprs: vec += [f"{k}R",f"{k}I"]
    lines += ["set wr_singlescale","set wr_vecnames",f"wrdata artifacts/r0.7-b03-op-preserved-reverb-load/data/{name}.dat "+" ".join(vec)]
    return "\n".join(lines)
def controls(s,body,label):
    s=once(s,"meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",body+"\nmeas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",label)
    for line in ("meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100\n","meas ac OUT_1KHZ FIND vdb(OUT_HOT) AT=1k\n","meas ac OUT_10KHZ FIND vdb(OUT_HOT) AT=10k\n","meas ac PHASE_1KHZ FIND vp(OUT_HOT) AT=1k\n","print OUT_100HZ OUT_1KHZ OUT_10KHZ PHASE_1KHZ\n"):
        s=s.replace(line,"")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)","* Original export omitted in M-026 DC-preserving load test.","remove canonical export")
    return s
def zdeck(ex):
    s=common(BASE)
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1","* B03 fixture: isolate upstream tone stack.","disconnect upstream tone stack")
    s=once(s,"C_VIB_DRY PV2 VIB_DRY 0.02u","* B03 fixture: open port at PV2; DC operating point unchanged.","open B03 output port")
    a,b=(f"{I:g}","0") if ex==1 else ("0",f"{I:g}")
    s=once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------",
           f"I_PORT1 0 GV2 DC 0 AC {a}\nI_PORT2 0 PV2 DC 0 AC {b}\n\n* ------------------------- Input jacks: VIBRATO ------------------------------",
           "insert B03 port current sources")
    if ex==1: body=output("B03_Z_EX1",[("Z11","v(GV2)/1e-9"),("Z21","v(PV2)/1e-9")])
    else: body=output("B03_Z_EX2",[("Z12","v(GV2)/1e-9"),("Z22","v(PV2)/1e-9")])
    return controls(s,body,f"Z excitation {ex}")
def direct():
    s=common(BASE)
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1","* B03 direct fixture: isolate upstream tone stack.","disconnect upstream tone stack")
    return controls(source(s),output("B03_H_REVERB",[("H","v(PV2)/v(GV2)")]),"direct H with original reverb load")
def zload():
    s=common(BASE)
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1","* Load fixture: isolate upstream tone stack; retain V2B and all DC loading.","disconnect upstream tone stack")
    s=once(s,"C_VIB_DRY PV2 VIB_DRY 0.02u","I_LOAD 0 VIB_DRY DC 0 AC 1n","open only C_VIB_DRY and inject current at downstream side")
    return controls(s,output("B03_ZDOWN_REVERB",[("ZDOWN","v(VIB_DRY)/1e-9")]),"downstream reverb impedance with V2B DC preserved")
decks={
 "AB763_R0.7_B03_Z_EX1_M026_R0.1.cir":zdeck(1),
 "AB763_R0.7_B03_Z_EX2_M026_R0.1.cir":zdeck(2),
 "AB763_R0.7_B03_H_REVERB_M026_R0.1.cir":direct(),
 "AB763_R0.7_B03_ZDOWN_REVERB_M026_R0.1.cir":zload(),
}
for n,c in decks.items(): (OUT/n).write_text(c)
print(f"Generated {len(decks)} B03 fixtures; downstream load extraction preserves V2B, HT loading and the original DC operating point.")
