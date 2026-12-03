#!/usr/bin/env python3
"""Generate a full-connected R0.7 dynamic tremolo diagnostic deck."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"artifacts/dynamic-tremolo"
OUT.mkdir(parents=True,exist_ok=True)
text=(ROOT/"circuits/AB763_FACTORY_REFERENCE_FULL_R0.7_VIBRATO.cir").read_text()
def once(old,new,label):
    global text
    n=text.count(old)
    if n!=1: raise ValueError(f"{label}: expected exactly one occurrence, found {n}")
    text=text.replace(old,new,1)
once("V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0 1000)","V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0.01 1000)","NORMAL test input")
once("tran 10u 3000m 0 10u uic","tran 20u 8000m 0 20u uic","transient duration")
old="wrdata artifacts/AB763_FULL_REFERENCE_R0.7_VIBRATO.dat time v(OUT_HOT) v(A) v(B) v(C) v(D) v(NBIAS) v(PPI_HOT) v(PPI_COLD) v(G7) v(G9)"
new="""set wr_singlescale
wrdata artifacts/dynamic-tremolo/dynamic-tremolo.dat v(TOSC1) v(TOSC3) v(V5AP) v(V5BP) v(LAMP_STATE) v(LDR_TARGET) v(LDR_STATE) v(INT_WIPER) v(NORM_DRY) v(VIB_DRY) v(MIX)"""
once(old,new,"transient data export")
measurements="""* Dynamic tremolo characterization window: 2 s to 8 s.
meas tran DYN_TOSC1_MIN MIN v(TOSC1) from=2 to=8
meas tran DYN_TOSC1_MAX MAX v(TOSC1) from=2 to=8
meas tran DYN_LAMP_MIN MIN v(LAMP_STATE) from=2 to=8
meas tran DYN_LAMP_MAX MAX v(LAMP_STATE) from=2 to=8
meas tran DYN_LDR_MIN MIN v(LDR_STATE) from=2 to=8
meas tran DYN_LDR_MAX MAX v(LDR_STATE) from=2 to=8
meas tran DYN_LDR_TARGET_MIN MIN v(LDR_TARGET) from=2 to=8
meas tran DYN_LDR_TARGET_MAX MAX v(LDR_TARGET) from=2 to=8
meas tran DYN_INT_WIPER_MIN MIN v(INT_WIPER) from=2 to=8
meas tran DYN_INT_WIPER_MAX MAX v(INT_WIPER) from=2 to=8
"""
once("quit\n.endc",measurements+"quit\n.endc","dynamic measurements")
header="""* AB763 R0.7 full-connected dynamic tremolo diagnostic R0.1.
* Both channels receive 10 mVpk / 1 kHz; Normal is the unmodulated control.
* Vibrato footswitch remains enabled; nonlinear V5A/V5B/lamp/LDR path retained.
* Diagnostic characterizes the behavioral roach surrogate only; no hardware PASS.
"""
out=OUT/"AB763_FULL_R0.7_VIBRATO_DYNAMIC_TREMOLO_R0.1.cir"
out.write_text(header+text)
print(out)
