#!/usr/bin/env python3
"""Repeat B03 loaded transfer with DC-preserving AC drive at GV2."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-b03-bias-preserving-zl"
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
    return once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------","C_M024_B_AC_CLAMP B 0 0.1\nC_M024_C_AC_CLAMP C 0 0.1\nC_M024_D_AC_CLAMP D 0 0.1\n\n* ------------------------- Input jacks: VIBRATO ------------------------------","AC-clamp shared HT nodes B/C/D")
def source(s):
    return once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------",
                "V_B03_IN_SRC B03_IN_SRC 0 DC 0 AC 1\nC_B03_IN_AC B03_IN_SRC GV2 0.0001\n\n* ------------------------- Input jacks: VIBRATO ------------------------------",
                "insert DC-preserving AC drive")
def controls(s,body,label):
    s=once(s,"meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",body+"\nmeas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",label)
    for line in ("meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100\n","meas ac OUT_1KHZ FIND vdb(OUT_HOT) AT=1k\n","meas ac OUT_10KHZ FIND vdb(OUT_HOT) AT=10k\n","meas ac PHASE_1KHZ FIND vp(OUT_HOT) AT=1k\n","print OUT_100HZ OUT_1KHZ OUT_10KHZ PHASE_1KHZ\n"):
        s=s.replace(line,"")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)","* Original export omitted in M-021 DC-preserving test.","remove canonical export")
    return s
def output(name,exprs):
    lines=[]
    for k,e in exprs: lines += [f"let {k}={e}",f"let {k}R=real({k})",f"let {k}I=imag({k})"]
    vec=[]
    for k,_ in exprs: vec += [f"{k}R",f"{k}I"]
    lines += ["set wr_singlescale","set wr_vecnames",f"wrdata artifacts/r0.7-b03-bias-preserving-zl/data/{name}.dat "+" ".join(vec)]
    return "\n".join(lines)
def zdeck(ex):
    s=common(BASE)
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1","* B03 fixture: isolate upstream tone stack.","disconnect tone stack")
    s=once(s,"C_VIB_DRY PV2 VIB_DRY 0.02u","* B03 fixture: open output port for Z extraction.","disconnect dry load")
    a,b=(f"{I:g}","0") if ex==1 else ("0",f"{I:g}")
    s=once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------",
           f"I_PORT1 0 GV2 DC 0 AC {a}\nI_PORT2 0 PV2 DC 0 AC {b}\n\n* ------------------------- Input jacks: VIBRATO ------------------------------",
           "insert port current sources")
    if ex==1: body=output("B03_Z_EX1",[("Z11","v(GV2)/1e-9"),("Z21","v(PV2)/1e-9")])
    else: body=output("B03_Z_EX2",[("Z12","v(GV2)/1e-9"),("Z22","v(PV2)/1e-9")])
    return controls(s,body,f"Z excitation {ex}")
def hdeck(name,load_type):
    s=common(BASE)
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1","* B03 direct fixture: isolate upstream tone stack.","disconnect tone stack")
    if load_type=="1M":
        s=once(s,"C_VIB_DRY PV2 VIB_DRY 0.02u","R_TEST_LOAD PV2 0 1Meg","replace reverb load with 1 MOhm resistor")
    return controls(source(s),output(name,[("H","v(PV2)/v(GV2)")]),name)
def zload(name,load_type):
    s=common(BASE)
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1","* Load fixture: isolate upstream tone stack.","disconnect upstream tone stack")
    s=once(s,"C_VIB_DRY PV2 VIB_DRY 0.02u","* M-024: open only the AC signal boundary; retain V2B and its DC operating point.","disconnect coupling capacitor without removing V2B")
    s=once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------",
           "I_LOAD 0 VIB_DRY DC 0 AC 1n\n\n* ------------------------- Input jacks: VIBRATO ------------------------------",
           "inject downstream load current at VIB_DRY")
    return controls(s,output(name,[("ZL_DRY","v(VIB_DRY)/1e-9")]),name)
decks={
 "AB763_R0.7_B03_Z_EX1_BIAS_PRESERVE_M024_R0.1.cir":zdeck(1),
 "AB763_R0.7_B03_Z_EX2_BIAS_PRESERVE_M024_R0.1.cir":zdeck(2),
 "AB763_R0.7_B03_H_REVERB_BIAS_PRESERVE_M024_R0.1.cir":hdeck("B03_H_REVERB_ACCOUPLED","reverb"),
 "AB763_R0.7_B03_ZL_REVERB_BIAS_PRESERVE_M024_R0.1.cir":zload("B03_ZL_REVERB","reverb"),
}
for n,c in decks.items(): (OUT/n).write_text(c)
print(f"Generated {len(decks)} B03 fixtures; V2B remains present in ZL fixture to preserve the DC operating point.")
