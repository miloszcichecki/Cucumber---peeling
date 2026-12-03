#!/usr/bin/env python3
"""Independently verify downstream reverb ZL at VIB_DRY using two excitation methods."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-b03-zl-crosscheck"
if not OUT.is_absolute(): OUT=ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
BASE=(ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir").read_text()
def once(s,old,new,label):
    n=s.count(old)
    if n!=1: raise ValueError(f"{label}: expected exactly one occurrence, got {n}")
    return s.replace(old,new,1)
BASE=once(BASE,"ac dec 30 10 100k","ac dec 60 1 1Meg","361 point sweep")
def common():
    s=once(BASE,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)","V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","AC-ground upstream guitar input")
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1","* M-025: isolate upstream tone stack feed.","disconnect upstream tone stack")
    s=once(s,"C_VIB_DRY PV2 VIB_DRY 0.02u","* M-025: isolate VIB_DRY from PV2 while preserving V2B DC bias.","open C_VIB_DRY signal boundary")
    s=once(s,"C_M025_B_AC_CLAMP B 0 0.1\nC_M025_C_AC_CLAMP C 0 0.1\nC_M025_D_AC_CLAMP D 0 0.1","* clamps absent","placeholder")
    return s
def controls(s,body,label):
    s=once(s,"meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",body+"\nmeas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",label)
    for line in ("meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100\n","meas ac OUT_1KHZ FIND vdb(OUT_HOT) AT=1k\n","meas ac OUT_10KHZ FIND vdb(OUT_HOT) AT=10k\n","meas ac PHASE_1KHZ FIND vp(OUT_HOT) AT=1k\n","print OUT_100HZ OUT_1KHZ OUT_10KHZ PHASE_1KHZ\n"):
        s=s.replace(line,"")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)","* Original export omitted in M-025 ZL cross-check.","remove canonical export")
    return s
def out(name,exprs):
    lines=[]
    for k,e in exprs: lines += [f"let {k}={e}",f"let {k}R=real({k})",f"let {k}I=imag({k})"]
    vec=[]
    for k,_ in exprs: vec += [f"{k}R",f"{k}I"]
    lines += ["set wr_singlescale","set wr_vecnames",f"wrdata artifacts/r0.7-b03-zl-crosscheck/data/{name}.dat "+" ".join(vec)]
    return "\n".join(lines)
def current():
    s=common()
    s=once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------","C_M025_B_AC_CLAMP B 0 0.1\nC_M025_C_AC_CLAMP C 0 0.1\nC_M025_D_AC_CLAMP D 0 0.1\nI_ZL_TEST 0 VIB_DRY DC 0 AC 1n\n\n* ------------------------- Input jacks: VIBRATO ------------------------------","inject 1 nA at VIB_DRY with shared HT rails AC-clamped")
    return controls(s,out("ZL_CURRENT",[("ZL_I","v(VIB_DRY)/1e-9")]),"ZL by current injection")
def voltage():
    s=common()
    s=once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------","C_M025_B_AC_CLAMP B 0 0.1\nC_M025_C_AC_CLAMP C 0 0.1\nC_M025_D_AC_CLAMP D 0 0.1\nV_ZL_SRC ZL_SRC 0 DC 0 AC 1\nC_ZL_AC ZL_SRC VIB_DRY 0.0001\n\n* ------------------------- Input jacks: VIBRATO ------------------------------","reverse-drive VIB_DRY through 100 uF DC-blocking capacitor")
    return controls(s,out("ZL_VOLTAGE",[("ZL_V","v(VIB_DRY)/(-i(V_ZL_SRC))")]),"ZL by reverse voltage drive")
decks={"AB763_R0.7_B03_ZL_CURRENT_M025_R0.1.cir":current(),"AB763_R0.7_B03_ZL_VOLTAGE_M025_R0.1.cir":voltage()}
for n,c in decks.items(): (OUT/n).write_text(c)
print(f"Generated {len(decks)} independent VIB_DRY load-impedance fixtures.")
