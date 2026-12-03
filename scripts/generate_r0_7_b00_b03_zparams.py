#!/usr/bin/env python3
"""Generate full four-block B00-B03 independent Z-parameter fixtures for R0.7."""
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/r0.7-b00-b03-zparams"
if not OUT.is_absolute():
    OUT=ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
BASE=(ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir").read_text()
I_TEST=1e-9

def once(s,old,new,label):
    n=s.count(old)
    if n!=1:
        raise ValueError(f"{label}: expected exactly one occurrence, got {n}")
    return s.replace(old,new,1)

BASE=once(BASE,"ac dec 30 10 100k","ac dec 60 1 1Meg","set M-014 361-point 1 Hz–1 MHz sweep")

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
        "* Original full-output export omitted in isolated two-port fixture.",
        "output export")
    return s

def zdeck(block,excite):
    s=BASE
    if block=="B00":
        s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
               "* Original guitar source removed; ideal port current sources define the B00 Z test.",
               "remove guitar source at B00 input port")
    else:
        s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
               "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)",
               "terminate upstream Vibrato source at AC ground")
    if block=="B00":
        s=once(s,"X_V2A PV1 GV1 KV1 12AX7",
               "* B00 Z fixture: isolate the input network from V2A.\nR_B00_PORT2_DCREF GV1 0 1G",
               "isolate B01")
        p1,p2="JV1","GV1"
    elif block=="B01":
        s=once(s,"R_VIB_68K_1 JV1 GV1 68k","* B01 Z fixture: remove upstream B00 input network.","remove B00 branch 1")
        s=once(s,"R_VIB_68K_2 JV2 GV1 68k","* B01 Z fixture: remove upstream B00 input network.","remove B00 branch 2")
        s=once(s,"R_VIB_1M JV1 0 1meg","R_B01_PORT1_DCREF GV1 0 1G","replace jack leak with port DC reference")
        s=once(s,"C_VIB_TONE_IN PV1 VTONE_IN 0.047u","* B01 Z fixture: isolate V2A output from downstream load.","isolate output load")
        p1,p2="GV1","PV1"
    elif block=="B02":
        s=once(s,"R_V2A_PLATE D PV1 100k\nX_V2A PV1 GV1 KV1 12AX7",
               "* B02 Z fixture: disconnect the V2A source at the tone-stack input.\nR_B02_PORT1_DCREF PV1 0 1G\nR_B02_UNUSED_PV2_DCREF PV2 0 1G",
               "isolate V2A from B02")
        s=once(s,"R_V2B_PLATE D PV2 100k\nX_V2B PV2 GV2 KA 12AX7\nR_V2B_GRID GV2 0 1meg",
               "* B02 Z fixture: disconnect V2B and its 1 MOhm grid load from the tone-stack output.",
               "isolate V2B from B02")
        p1,p2="PV1","GV2"
    elif block=="B03":
        s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1",
               "* B03 Z fixture: disconnect the upstream tone-stack source at the V2B grid port.",
               "isolate B02 from B03")
        s=once(s,"C_VIB_DRY PV2 VIB_DRY 0.02u",
               "* B03 Z fixture: disconnect downstream dry/reverb loading at the V2B plate port.",
               "isolate downstream load from B03")
        p1,p2="GV2","PV2"
    else:
        raise ValueError(block)
    a1,a2=(f"{I_TEST:g}","0") if excite==1 else ("0",f"{I_TEST:g}")
    sources=f"I_PORT1 0 {p1} DC 0 AC {a1}\nI_PORT2 0 {p2} DC 0 AC {a2}"
    marker="* ------------------------- Input jacks: VIBRATO ------------------------------"
    s=once(s,marker,sources+"\n\n"+marker,"insert port current sources")
    if excite==1:
        body=(f"let Z11=v({p1})/{I_TEST:g}\nlet Z21=v({p2})/{I_TEST:g}\n"
              "let Z11R=real(Z11)\nlet Z11I=imag(Z11)\nlet Z21R=real(Z21)\nlet Z21I=imag(Z21)\n"
              "set wr_singlescale\nset wr_vecnames\n"
              f"wrdata artifacts/r0.7-b00-b03-zparams/data/{block}_EX1.dat Z11R Z11I Z21R Z21I")
    else:
        body=(f"let Z12=v({p1})/{I_TEST:g}\nlet Z22=v({p2})/{I_TEST:g}\n"
              "let Z12R=real(Z12)\nlet Z12I=imag(Z12)\nlet Z22R=real(Z22)\nlet Z22I=imag(Z22)\n"
              "set wr_singlescale\nset wr_vecnames\n"
              f"wrdata artifacts/r0.7-b00-b03-zparams/data/{block}_EX2.dat Z12R Z12I Z22R Z22I")
    return controls(s,body,f"{block} excitation {excite}")

def load_deck():
    s=BASE
    s=once(s,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
           "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","zero guitar source")
    s=once(s,"R_VIB_VOL_TO_GRID VVOLW GV2 1",
           "* Final load fixture: isolate tone-stack output from the PV2 downstream load.",
           "remove tone-stack feed")
    s=once(s,"R_V2B_PLATE D PV2 100k\nX_V2B PV2 GV2 KA 12AX7\nR_V2B_GRID GV2 0 1meg",
           "* Final load fixture: remove V2B and its plate/grid termination.\nR_LOAD_DCREF PV2 0 1G\nI_LOAD 0 PV2 DC 0 AC 1n",
           "remove V2B and inject downstream load current")
    body=("let ZLOAD=v(PV2)/1e-9\nlet ZLOADR=real(ZLOAD)\nlet ZLOADI=imag(ZLOAD)\n"
          "set wr_singlescale\nset wr_vecnames\n"
          "wrdata artifacts/r0.7-b00-b03-zparams/data/DOWNSTREAM_ZL.dat ZLOADR ZLOADI")
    return controls(s,body,"final downstream load")

def direct_deck():
    body=("let HD=v(PV2)/v(JV1)\nlet HDR=real(HD)\nlet HDI=imag(HD)\n"
          "set wr_singlescale\nset wr_vecnames\n"
          "wrdata artifacts/r0.7-b00-b03-zparams/data/H_DIRECT.dat HDR HDI")
    return controls(BASE,body,"full connected B00-B03 transfer")

for block in ("B00","B01","B02","B03"):
    for ex in (1,2):
        (OUT/f"AB763_R0.7_{block}_Z_EX{ex}_R0.1.cir").write_text(zdeck(block,ex))
(OUT/"AB763_R0.7_DOWNSTREAM_ZL_R0.1.cir").write_text(load_deck())
(OUT/"AB763_R0.7_B00_B03_DIRECT_H_R0.1.cir").write_text(direct_deck())
print(f"Generated 10 independent Z-parameter AC decks for B00-B03 in {OUT}")
