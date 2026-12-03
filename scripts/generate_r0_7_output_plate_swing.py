#!/usr/bin/env python3
"""Measure output-tube plate/screen voltage swing only near the G1 boundary."""
import json, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/output-plate-swing/decks"
if not OUT.is_absolute(): OUT=ROOT/OUT
DATA=OUT.parent/"data"
OUT.mkdir(parents=True,exist_ok=True); DATA.mkdir(parents=True,exist_ok=True)
CASES=((5000,0.020),(5000,0.050),(20000,0.020),(20000,0.050))
source=(ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir").read_text()
manifest=[]
for f,amp in CASES:
    text=source
    stem=f"AB763_R0.7_VIBRATO_PLATE_SWING_{f}HZ_{amp*1000:g}MV_R0.1"
    def once(old,new,label):
        nonlocal_dummy=None
        global text
        n=text.count(old)
        if n!=1: raise ValueError(f"{stem}: {label}: expected 1 occurrence, found {n}")
        text=text.replace(old,new,1)
    once("V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
         f"V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 {amp:.9g} {f})","active input")
    once("V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0.01 1000)",
         "V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0 1000)","inactive input")
    once("V_VIBRATO_PEDAL VIB_PEDAL 0 DC 1","V_VIBRATO_PEDAL VIB_PEDAL 0 DC 0","oscillator disable")
    once("R_VIBRATO_ENABLE_CLOSED TFOOT 0 0.1","R_VIBRATO_ENABLE_OPEN TFOOT 0 1G","oscillator open")
    once("B_LDR INT_WIPER 0 I=V(INT_WIPER)/V(LDR_STATE)",
         "R_LDR_FIXED INT_WIPER 0 3.41737061Meg","freeze LDR")
    if text.count(".control")!=1 or text.count(".endc")!=1: raise ValueError("control block count")
    period=1/f; step=period/100; stop=12*period
    datapath=f"artifacts/output-plate-swing/data/{stem}-tran.dat"
    control=f""".control
set noaskquit
set filetype=ascii
set wr_singlescale
op
tran {step:.12g} {stop:.12g} 0 {step:.12g}
wrdata {datapath} v(P7) v(P9) v(S7) v(S9) v(G7) v(G9) v(OUT_HOT)
quit
.endc"""
    a=text.index(".control"); b=text.index(".endc",a)+len(".endc")
    text=text[:a]+control+text[b:]
    (OUT/(stem+".cir")).write_text("* Focused plate/screen swing diagnostic; not an output-power acceptance test.\n"+text)
    manifest.append({"name":stem,"frequency_hz":f,"period_s":period,"step_s":step,
                     "stop_s":stop,"input_peak_v":amp,"transient_data":datapath})
(OUT.parent/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
print(f"Generated {len(manifest)} focused plate/screen-swing decks.")
