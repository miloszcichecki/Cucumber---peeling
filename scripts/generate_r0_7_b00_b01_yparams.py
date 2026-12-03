#!/usr/bin/env python3
"""Generate independent two-port Y-parameter fixtures for R0.7 B00 and B01."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-b00-b01-yparams"
if not OUT.is_absolute(): OUT=ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
BASE=(ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir").read_text()
def once(s,old,new,label):
    n=s.count(old)
    if n!=1: raise ValueError(f"{label}: expected exactly one occurrence, got {n}")
    return s.replace(old,new,1)

# The source diagnostic fixture is a 121-point 10 Hz–100 kHz sweep.
# M-012 requires a common 361-point 1 Hz–1 MHz grid for all six datasets.
BASE=once(BASE, ".ac dec 30 10 100k", ".ac dec 60 1 1Meg", "set M-012 361-point 1 Hz–1 MHz sweep")

def controls(s, body, label):
    s=once(s,"meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",body+"\nmeas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100",label+" AC body")
    for line in ("meas ac OUT_100HZ FIND vdb(OUT_HOT) AT=100\n","meas ac OUT_1KHZ FIND vdb(OUT_HOT) AT=1k\n","meas ac OUT_10KHZ FIND vdb(OUT_HOT) AT=10k\n","meas ac PHASE_1KHZ FIND vp(OUT_HOT) AT=1k\n","print OUT_100HZ OUT_1KHZ OUT_10KHZ PHASE_1KHZ\n"):
        s=s.replace(line,"")
    s=once(s,"wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)","* Full-output export omitted in isolated two-port fixture.","output export")
    return s
def ydeck(block, excite):
    s=BASE
    s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)","* Original guitar source removed; ideal port sources define the Y test.","remove guitar source")
    if block=="B00":
        s=once(s,"X_V2A PV1 GV1 KV1 12AX7","* B00 Y fixture: isolate the input network from V2A.\nR_B00_PORT2_DCREF GV1 0 1G","isolate B01")
        p1,p2,dc1,dc2="JV1","GV1","0","0"
    else:
        s=once(s,"R_VIB_68K_1 JV1 GV1 68k","* B01 Y fixture: remove upstream B00 input network.","remove B00 branch 1")
        s=once(s,"R_VIB_68K_2 JV2 GV1 68k","* B01 Y fixture: remove upstream B00 input network.","remove B00 branch 2")
        s=once(s,"R_VIB_1M JV1 0 1meg","R_B01_PORT1_DCREF GV1 0 1G","replace jack leak")
        s=once(s,"C_VIB_TONE_IN PV1 VTONE_IN 0.047u","* B01 Y fixture: isolate V2A output from downstream load.","isolate output load")
        p1,p2,dc1,dc2="GV1","PV1","0","270.550"
    ac1,ac2=("1","0") if excite==1 else ("0","1")
    sources=f"VPORT1 {p1} 0 DC {dc1} AC {ac1}\nVPORT2 {p2} 0 DC {dc2} AC {ac2}"
    s=once(s,"* ------------------------- Input jacks: VIBRATO ------------------------------",sources+"\n\n* ------------------------- Input jacks: VIBRATO ------------------------------","insert port sources")
    if excite==1:
        body="let Y11=-i(VPORT1)\nlet Y21=-i(VPORT2)\nlet Y11R=real(Y11)\nlet Y11I=imag(Y11)\nlet Y21R=real(Y21)\nlet Y21I=imag(Y21)\nset wr_singlescale\nset wr_vecnames\nwrdata artifacts/r0.7-b00-b01-yparams/data/"+block+"_EX1.dat Y11R Y11I Y21R Y21I"
    else:
        body="let Y12=-i(VPORT1)\nlet Y22=-i(VPORT2)\nlet Y12R=real(Y12)\nlet Y12I=imag(Y12)\nlet Y22R=real(Y22)\nlet Y22I=imag(Y22)\nset wr_singlescale\nset wr_vecnames\nwrdata artifacts/r0.7-b00-b01-yparams/data/"+block+"_EX2.dat Y12R Y12I Y22R Y22I"
    return controls(s,body,f"{block} excitation {excite}")
def load_deck():
    s=BASE
    s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)","* Guitar source removed for downstream-load measurement.","remove source")
    s=once(s,"R_V2A_PLATE D PV1 100k","* V2A plate resistor removed; measuring only the downstream load.","remove plate resistor")
    s=once(s,"X_V2A PV1 GV1 KV1 12AX7","* V2A removed for downstream load measurement.\nR_LOAD_DCREF PV1 0 1G\nI_LOAD 0 PV1 DC 0 AC 1","remove V2A and inject")
    body="let ZLOAD=v(PV1)\nlet ZLOADR=real(ZLOAD)\nlet ZLOADI=imag(ZLOAD)\nset wr_singlescale\nset wr_vecnames\nwrdata artifacts/r0.7-b00-b01-yparams/data/DOWNSTREAM_ZL.dat ZLOADR ZLOADI"
    return controls(s,body,"downstream load")
def direct_deck():
    body="let HD=v(PV1)/v(JV1)\nlet HDR=real(HD)\nlet HDI=imag(HD)\nset wr_singlescale\nset wr_vecnames\nwrdata artifacts/r0.7-b00-b01-yparams/data/H_DIRECT.dat HDR HDI"
    return controls(BASE,body,"direct connected transfer")
for block in ("B00","B01"):
    for ex in (1,2):
        (OUT/f"AB763_R0.7_{block}_Y_EX{ex}_R0.1.cir").write_text(ydeck(block,ex))
(OUT/"AB763_R0.7_DOWNSTREAM_ZL_R0.1.cir").write_text(load_deck())
(OUT/"AB763_R0.7_B00_B01_DIRECT_H_R0.1.cir").write_text(direct_deck())
print(f"Generated 6 independent AC decks in {OUT}")

# Trigger revision: independent Y-matrix workflow validation.
