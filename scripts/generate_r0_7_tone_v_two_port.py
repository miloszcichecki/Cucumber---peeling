#!/usr/bin/env python3
"""Generate paired full-connected R0.7 VIBRATO tone-stack two-port fixtures.
Canonical circuits and prior AC fixtures are never modified.
"""
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-tone-v-two-port"
if not OUT.is_absolute(): OUT=ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
src=ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"
base=src.read_text()

def once(s,old,new,label):
    n=s.count(old)
    if n!=1: raise ValueError(f"{label}: expected exactly one occurrence, got {n}")
    return s.replace(old,new,1)

def measurements(kind,node,source):
    z=f"Z_{kind}"
    lines=[
        f"let {z} = v({node})",  # 1 A normalized current source: V/I = V/1 A
        f"let {z}_REAL = real({z})",
        f"let {z}_IMAG = imag({z})",
        f"let {z}_MAG = mag({z})",
        f"let {z}_PHASE = vp({z})",
    ]
    for freq,label in ((100,"100HZ"),(1000,"1KHZ"),(10000,"10KHZ")):
        lines += [
            f"meas ac {z}_REAL_{label} FIND {z}_REAL AT={freq}",
            f"meas ac {z}_IMAG_{label} FIND {z}_IMAG AT={freq}",
            f"meas ac {z}_MAG_{label} FIND {z}_MAG AT={freq}",
            f"meas ac {z}_PHASE_{label} FIND {z}_PHASE AT={freq}",
        ]
    lines += ["set wr_singlescale","set wr_vecnames",
              f"wrdata artifacts/r0.7-tone-v-two-port/data/AB763_R0.7_TONE_V_{kind}.dat {z}_REAL {z}_IMAG {z}_MAG {z}_PHASE"]
    return "\n".join(lines)

def make_zin(source=base):
    s=source
    s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
           "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","zero normal stimulus")
    s=once(s,"R_V2A_PLATE D PV1 100k\nX_V2A PV1 GV1 KV1 12AX7",
           "* ZIN fixture: disconnect V2A from the tone-stack input port; bias is not needed through the coupling capacitor.",
           "disconnect V2A")
    s=once(s,"C_VIB_TONE_IN PV1 VTONE_IN 0.047u",
           "C_VIB_TONE_IN PV1 VTONE_IN 0.047u\nR_ZIN_DCREF PV1 0 1G\nI_ZIN 0 PV1 DC 0 AC 1",
           "inject input test current")
    s=once(s,"ac dec 30 10 100k","ac dec 60 1 1meg","ZIN sweep")
    anchor="meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
    s=once(s,anchor,measurements("ZIN","PV1","I_ZIN")+"\n"+anchor,"ZIN measurements")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
           "* Original full-path export omitted in the ZIN port fixture.","ZIN export")
    return s

def make_zout(source=base):
    s=source
    s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
           "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","zero normal stimulus")
    s=once(s,"X_V2B PV2 GV2 KA 12AX7\nR_V2B_GRID GV2 0 1meg",
           "* ZOUT fixture: disconnect V2B input loading from the tone-stack output port.",
           "disconnect V2B load")
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1",
           "R_VIB_VOL_TO_GRID VVOLW GV2 1\nR_ZOUT_DCREF GV2 0 1G\nI_ZOUT 0 GV2 DC 0 AC 1",
           "inject output test current")
    s=once(s,"ac dec 30 10 100k","ac dec 60 1 1meg","ZOUT sweep")
    anchor="meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
    s=once(s,anchor,measurements("ZOUT","GV2","I_ZOUT")+"\n"+anchor,"ZOUT measurements")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
           "* Original full-path export omitted in the ZOUT port fixture.","ZOUT export")
    return s

def make_h(source=base):
    s=source
    s=once(s,"ac dec 30 10 100k","ac dec 60 1 1meg","loaded H sweep")
    lines=[
        "let H_TONE_V = v(GV2)/v(PV1)",
        "let H_TONE_V_REAL = real(H_TONE_V)",
        "let H_TONE_V_IMAG = imag(H_TONE_V)",
        "let H_TONE_V_MAG = mag(H_TONE_V)",
        "let H_TONE_V_PHASE = vp(H_TONE_V)",
        "set wr_singlescale","set wr_vecnames",
        "wrdata artifacts/r0.7-tone-v-two-port/data/AB763_R0.7_TONE_V_H.dat H_TONE_V_REAL H_TONE_V_IMAG H_TONE_V_MAG H_TONE_V_PHASE"
    ]
    anchor="meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
    s=once(s,anchor,"\n".join(lines)+"\n"+anchor,"loaded H measurements")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
           "* Original full-path export omitted; loaded tone-stack H exported separately.","loaded H export")
    return s

# The canonical AC fixture has Bright ON: its contact is represented by 0.1 ohm.
# Bright OFF is the same circuit and every same control setting, with only this
# mechanical contact opened to 1 Gohm. Do not alter the 120 pF capacitor.
bright_off_base=once(base,
    "R_VIB_BRIGHT_CLOSED VBRIGHT VVOLW 0.1",
    "R_VIB_BRIGHT_CLOSED VBRIGHT VVOLW 1G",
    "Bright OFF contact")
def make_off(fn, kind):
    deck=fn(bright_off_base)
    return deck.replace(
        f"AB763_R0.7_TONE_V_{kind}.dat",
        f"AB763_R0.7_TONE_V_{kind}_BRIGHT_OFF.dat")
    
for name,fn in (
    ("AB763_R0.7_TONE_V_ZIN_R0.1.cir",make_zin),
    ("AB763_R0.7_TONE_V_ZOUT_R0.1.cir",make_zout),
    ("AB763_R0.7_TONE_V_H_R0.1.cir",make_h),
    ("AB763_R0.7_TONE_V_ZIN_BRIGHT_OFF_R0.1.cir",lambda:make_off(make_zin,"ZIN")),
    ("AB763_R0.7_TONE_V_ZOUT_BRIGHT_OFF_R0.1.cir",lambda:make_off(make_zout,"ZOUT")),
    ("AB763_R0.7_TONE_V_H_BRIGHT_OFF_R0.1.cir",lambda:make_off(make_h,"H")),
):
    p=OUT/name
    p.write_text("* Paired diagnostic derivative; canonical R0.7 source is unchanged.\n"+fn())
    print(p)
