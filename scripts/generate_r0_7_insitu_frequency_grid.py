#!/usr/bin/env python3
"""Generate full-connected VIBRATO AC-vs-transient linearity checks at new frequencies.

Uses the same R0.2 fixed-switch fixture, freezes LDR at 3.41737061 Mohm,
disables the oscillator, and drives only the VIBRATO input. Frequencies already
measured at 100 Hz, 1 kHz and 10 kHz are intentionally excluded.
"""
import json, math, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/insitu-frequency-grid/decks"
if not OUT.is_absolute(): OUT=ROOT/OUT
DATA=OUT.parent/"data"
OUT.mkdir(parents=True,exist_ok=True)
DATA.mkdir(parents=True,exist_ok=True)

FREQUENCIES=(20,50,200,500,2000,5000,20000)
AMPLITUDE=0.0005
manifest=[]

source=(ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir").read_text()
for f in FREQUENCIES:
    period=1.0/f
    step=period/100.0
    stop=12.0*period
    stem=f"AB763_R0.7_VIBRATO_INSITU_{f}HZ_R0.1"
    text=source
    def once(old,new,label):
        nonlocal_dummy=None
        global text
        n=text.count(old)
        if n!=1: raise ValueError(f"{stem}: {label}: expected 1 occurrence, found {n}")
        text=text.replace(old,new,1)
    once("V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",
         f"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 {AMPLITUDE:.9g} {f})","active input")
    once("V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0.01 1000)",
         "V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0 1000)","inactive input")
    once("V_VIBRATO_PEDAL VIB_PEDAL 0 DC 1","V_VIBRATO_PEDAL VIB_PEDAL 0 DC 0","oscillator disable")
    once("R_VIBRATO_ENABLE_CLOSED TFOOT 0 0.1","R_VIBRATO_ENABLE_OPEN TFOOT 0 1G","oscillator open")
    once("B_LDR INT_WIPER 0 I=V(INT_WIPER)/V(LDR_STATE)",
         "R_LDR_FIXED INT_WIPER 0 3.41737061Meg","freeze LDR")
    if text.count(".control")!=1 or text.count(".endc")!=1:
        raise ValueError(f"{stem}: expected one control block")
    acpath=f"artifacts/insitu-frequency-grid/data/{stem}-ac.dat"
    tranpath=f"artifacts/insitu-frequency-grid/data/{stem}-tran.dat"
    control=f""".control
set noaskquit
set filetype=ascii
set wr_singlescale
op
ac lin 1 {f} {f}
wrdata {acpath} vdb(OUT_HOT) vp(OUT_HOT)
tran {step:.12g} {stop:.12g} 0 {step:.12g}
wrdata {tranpath} v(OUT_HOT) v(JV1)
quit
.endc"""
    a=text.index(".control")
    b=text.index(".endc",a)+len(".endc")
    text=text[:a]+control+text[b:]
    path=OUT/(stem+".cir")
    path.write_text("* Diagnostic derivative; no acceptance threshold encoded.\n"+text)
    manifest.append({"name":stem,"frequency_hz":f,"period_s":period,
                     "step_s":step,"stop_s":stop,"input_peak_v":AMPLITUDE,
                     "ac_data":acpath,"transient_data":tranpath})
(OUT.parent/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
print(f"Generated {len(manifest)} VIBRATO full-connected frequency-grid decks.")
