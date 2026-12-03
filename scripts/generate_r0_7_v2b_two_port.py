#!/usr/bin/env python3
"""Generate paired full-connected R0.7 VIBRATO V2B stage port fixtures."""
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-v2b-two-port"
if not OUT.is_absolute(): OUT=ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
src=ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"
base=src.read_text()

def once(s,old,new,label):
    n=s.count(old)
    if n!=1: raise ValueError(f"{label}: expected exactly one occurrence, got {n}")
    return s.replace(old,new,1)

def measures(kind,node):
    z=f"Z_{kind}"
    lines=[
        f"let {z} = v({node})",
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
              f"wrdata artifacts/r0.7-v2b-two-port/data/AB763_R0.7_V2B_{kind}.dat {z}_REAL {z}_IMAG {z}_MAG {z}_PHASE"]
    return "\n".join(lines)

def make_zin():
    s=base
    s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
           "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","zero guitar stimulus")
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1",
           "* ZIN fixture: disconnect the upstream tone-stack source at the V2B grid port.\nI_ZIN 0 GV2 DC 0 AC 1",
           "disconnect upstream source and inject Zin test")
    s=once(s,"ac dec 30 10 100k","ac dec 60 1 1meg","V2B ZIN sweep")
    anchor="meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
    s=once(s,anchor,measures("ZIN","GV2")+"\n"+anchor,"V2B ZIN measurements")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
           "* Original full-path export omitted in the V2B ZIN port fixture.","V2B ZIN export")
    return s

def make_zout():
    s=base
    s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
           "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","zero guitar stimulus")
    s=once(s,"C_VIB_DRY PV2 VIB_DRY 0.02u",
           "* ZOUT fixture: disconnect downstream dry/reverb loading at the V2B plate port.\nI_ZOUT 0 PV2 DC 0 AC 1",
           "disconnect downstream load and inject Zout test")
    s=once(s,"ac dec 30 10 100k","ac dec 60 1 1meg","V2B ZOUT sweep")
    anchor="meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
    s=once(s,anchor,measures("ZOUT","PV2")+"\n"+anchor,"V2B ZOUT measurements")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
           "* Original full-path export omitted in the V2B ZOUT port fixture.","V2B ZOUT export")
    return s

def make_h():
    s=base
    s=once(s,"ac dec 30 10 100k","ac dec 60 1 1meg","V2B loaded H sweep")
    lines=[
        "let H_V2B = v(PV2)/v(GV2)",
        "let H_V2B_REAL = real(H_V2B)",
        "let H_V2B_IMAG = imag(H_V2B)",
        "let H_V2B_MAG = mag(H_V2B)",
        "let H_V2B_PHASE = vp(H_V2B)",
        "set wr_singlescale","set wr_vecnames",
        "wrdata artifacts/r0.7-v2b-two-port/data/AB763_R0.7_V2B_H.dat H_V2B_REAL H_V2B_IMAG H_V2B_MAG H_V2B_PHASE"
    ]
    anchor="meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
    s=once(s,anchor,"\n".join(lines)+"\n"+anchor,"V2B loaded H measurements")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
           "* Original full-path export omitted; V2B loaded H exported separately.","V2B loaded H export")
    return s

for name,fn in (("AB763_R0.7_V2B_ZIN_R0.1.cir",make_zin),
                ("AB763_R0.7_V2B_ZOUT_R0.1.cir",make_zout),
                ("AB763_R0.7_V2B_H_R0.1.cir",make_h)):
    p=OUT/name
    p.write_text("* Paired V2B diagnostic derivative; canonical R0.7 source is unchanged.\n"+fn())
    print(p)
