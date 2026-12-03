#!/usr/bin/env python3
"""Generate full-connected R0.7 VIBRATO input- and output-impedance fixtures (validated frequency-label mapping revision)."""
from pathlib import Path
import re, sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-two-port"
if not OUT.is_absolute(): OUT=ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
src=ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"
base=src.read_text()
SPK=re.compile(r"(?m)^\s*[RLC]_SPK[12]_(?:VOICE|MOT)\s+.*\n")

def once(s,old,new,label):
 n=s.count(old)
 if n!=1: raise ValueError(f"{label}: expected one occurrence, got {n}")
 return s.replace(old,new,1)

def make_input():
 s=base
 s=once(s,"ac dec 30 10 100k","ac dec 60 1 1meg","input sweep")
 anchor="meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
 measures="""let ZIN = -1/i(V_VIB_IN)
let ZIN_MAG = mag(ZIN)
let ZIN_REAL = real(ZIN)
let ZIN_IMAG = imag(ZIN)
let ZIN_PHASE = vp(ZIN)
meas ac ZIN_MAG_100HZ FIND ZIN_MAG AT=100
meas ac ZIN_MAG_1KHZ FIND ZIN_MAG AT=1k
meas ac ZIN_MAG_10KHZ FIND ZIN_MAG AT=10k
meas ac ZIN_PHASE_100HZ FIND ZIN_PHASE AT=100
meas ac ZIN_PHASE_1KHZ FIND ZIN_PHASE AT=1k
meas ac ZIN_PHASE_10KHZ FIND ZIN_PHASE AT=10k
"""
 s=once(s,anchor,measures+anchor,"input impedance measurements")
 s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
        "wrdata artifacts/r0.7-two-port/data/AB763_R0.7_VIBRATO_ZIN.dat ZIN_REAL ZIN_IMAG ZIN_MAG ZIN_PHASE","input raw export")
 return s

def make_output():
 s=base
 s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)","V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","disable input AC")
 s,n=SPK.subn("",s)
 if n!=10: raise ValueError(f"Expected 10 speaker network elements, removed {n}")
 s=once(s,"R_NFB_100 NFB 0 100","R_NFB_100 NFB 0 100\nV_ZOUT_TEST OUT_HOT OUT_RETURN DC 0 AC 1","output injection")
 s=once(s,"ac dec 30 10 100k","ac dec 60 1 1meg","output sweep")
 anchor="meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100"
 measures="""let ZOUT = -1/i(V_ZOUT_TEST)
let ZOUT_MAG = mag(ZOUT)
let ZOUT_REAL = real(ZOUT)
let ZOUT_IMAG = imag(ZOUT)
let ZOUT_PHASE = vp(ZOUT)
meas ac ZOUT_MAG_100HZ FIND ZOUT_MAG AT=100
meas ac ZOUT_MAG_1KHZ FIND ZOUT_MAG AT=1k
meas ac ZOUT_MAG_10KHZ FIND ZOUT_MAG AT=10k
meas ac ZOUT_PHASE_100HZ FIND ZOUT_PHASE AT=100
meas ac ZOUT_PHASE_1KHZ FIND ZOUT_PHASE AT=1k
meas ac ZOUT_PHASE_10KHZ FIND ZOUT_PHASE AT=10k
"""
 s=once(s,anchor,measures+anchor,"output impedance measurements")
 s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)",
        "wrdata artifacts/r0.7-two-port/data/AB763_R0.7_VIBRATO_ZOUT.dat ZOUT_REAL ZOUT_IMAG ZOUT_MAG ZOUT_PHASE","output raw export")
 return s

for name,fn in (("AB763_R0.7_VIBRATO_ZIN_R0.1.cir",make_input),
                ("AB763_R0.7_VIBRATO_ZOUT_R0.1.cir",make_output)):
 p=OUT/name
 p.write_text("* Diagnostic derivative; canonical R0.7 and R0.2 fixtures remain unchanged.\n"+fn())
 print(p)
