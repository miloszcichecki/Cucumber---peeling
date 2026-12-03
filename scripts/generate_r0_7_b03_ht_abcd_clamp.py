#!/usr/bin/env python3
"""Test whether shared finite-impedance HT nodes A/B/C/D causes B03/load non-factorability."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-b03-ht-abcd-clamp"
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
    s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)","V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","AC-ground upstream guitar source")
    marker="* ------------------------- Input jacks: VIBRATO ------------------------------"
    return once(s,marker,"C_M025_A_AC_CLAMP A 0 1\nC_M025_B_AC_CLAMP B 0 1\nC_M025_C_AC_CLAMP C 0 1\nC_M025_D_AC_CLAMP D 0 1\n\n"+marker,"AC-clamp shared HT nodes A/B/C/D")

def controls(s,body,label):
    s=once(s,"meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",body+"\nmeas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",label)
    for line in ("meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100\n","meas ac OUT_1KHZ FIND vdb(OUT_HOT) AT=1k\n","meas ac OUT_10KHZ FIND vdb(OUT_HOT) AT=10k\n","meas ac PHASE_1KHZ FIND vp(OUT_HOT) AT=1k\n","print OUT_100HZ OUT_1KHZ OUT_10KHZ PHASE_1KHZ\n"):
        s=s.replace(line,"")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)","* Original export omitted in M-025 HT nodes A/B/C/D clamp diagnostic.","remove canonical export")
    return s

def output(name,exprs):
    lines=[]
    for key,expr in exprs:
        lines += [f"let {key}={expr}",f"let {key}R=real({key})",f"let {key}I=imag({key})"]
    vec=[]
    for key,_ in exprs: vec += [f"{key}R",f"{key}I"]
    lines += ["set wr_singlescale","set wr_vecnames",f"wrdata artifacts/r0.7-b03-ht-abcd-clamp/data/{name}.dat "+" ".join(vec)]
    return "\n".join(lines)

def zdeck(ex):
    s=common(BASE)
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1","* B03 fixture: isolate upstream tone-stack source.","disconnect tone-stack feed")
    s=once(s,"C_VIB_DRY PV2 VIB_DRY 0.02u","* B03 fixture: open-circuit V2B output port.","disconnect dry load")
    a,b=(f"{I:g}","0") if ex==1 else ("0",f"{I:g}")
    s=once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------",
           f"I_PORT1 0 GV2 DC 0 AC {a}\nI_PORT2 0 PV2 DC 0 AC {b}\n\n* ------------------------- Input jacks: VIBRATO ------------------------------",
           "insert port current sources")
    name=f"B03_Z_EX{ex}_ABCDCLAMP"
    if ex==1: body=output(name,[("Z11","v(GV2)/1e-9"),("Z21","v(PV2)/1e-9")])
    else: body=output(name,[("Z12","v(GV2)/1e-9"),("Z22","v(PV2)/1e-9")])
    return controls(s,body,name)

def hloaded():
    s=common(BASE)
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1","* B03 direct fixture: isolate upstream tone-stack source.","disconnect tone stack")
    s=once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------",
           "V_B03_IN GV2 0 DC 0 AC 1\n\n* ------------------------- Input jacks: VIBRATO ------------------------------",
           "insert direct B03 source")
    return controls(s,output("B03_H_LOADED_ABCDCLAMP",[("H","v(PV2)/v(GV2)")]),"direct loaded H")

def zload():
    s=common(BASE)
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1","* Load fixture: isolate upstream tone stack.","disconnect tone stack")
    s=once(s,"R_V2B_PLATE D PV2 100k\nX_V2B PV2 GV2 KA 12AX7\nR_V2B_GRID GV2 0 1meg",
           "R_LOAD_DCREF PV2 0 1T\nI_LOAD 0 PV2 DC 0 AC 1n",
           "remove V2B and inject downstream load current")
    return controls(s,output("B03_ZL_ABCDCLAMP",[("ZL","v(PV2)/1e-9")]),"downstream ZL")

decks={
 "AB763_R0.7_B03_Z_EX1_ABCDCLAMP_M025_R0.1.cir":zdeck(1),
 "AB763_R0.7_B03_Z_EX2_ABCDCLAMP_M025_R0.1.cir":zdeck(2),
 "AB763_R0.7_B03_H_LOADED_ABCDCLAMP_M025_R0.1.cir":hloaded(),
 "AB763_R0.7_B03_ZL_ABCDCLAMP_M025_R0.1.cir":zload(),
}
for name,content in decks.items(): (OUT/name).write_text(content)
print(f"Generated {len(decks)} B03 ht-abcd-clamp AC-clamp fixtures; 1 F bypass preserves DC operating point.")
