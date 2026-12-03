#!/usr/bin/env python3
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"artifacts/tremolo-crosstalk"
OUT.mkdir(parents=True,exist_ok=True)
base=(ROOT/"circuits/AB763_FACTORY_REFERENCE_FULL_R0.7_VIBRATO.cir").read_text()
old_export="wrdata artifacts/AB763_FULL_REFERENCE_R0.7_VIBRATO.dat time v(OUT_HOT) v(A) v(B) v(C) v(D) v(NBIAS) v(PPI_HOT) v(PPI_COLD) v(G7) v(G9)"
new_export="""set wr_singlescale
wrdata artifacts/tremolo-crosstalk/{mode}.dat v(TOSC1) v(LAMP_STATE) v(LDR_STATE) v(B) v(C) v(D) v(PN1) v(PN2) v(PV1) v(PV2) v(NORM_DRY) v(VIB_DRY) v(INT_WIPER) v(MIX) v(OUT_HOT)"""
for mode in ("active","disabled"):
    text=base
    for old,new,label in [
      ("V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0 1000)","V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0.01 1000)","normal input"),
      ("tran 10u 3000m 0 10u uic","tran 20u 8000m 0 20u uic","transient"),
      (old_export,new_export.format(mode=mode),"export")]:
        if text.count(old)!=1: raise ValueError(f"{label}: expected one occurrence, got {text.count(old)}")
        text=text.replace(old,new,1)
    if mode=="disabled":
        old="V_VIBRATO_PEDAL VIB_PEDAL 0 DC 1"
        if text.count(old)!=1: raise ValueError("pedal control not unique")
        text=text.replace(old,"V_VIBRATO_PEDAL VIB_PEDAL 0 DC 0",1)
    text=text.replace("quit\n.endc","quit\n.endc",1)
    header=f"""* AB763 R0.7 tremolo/supply crosstalk diagnostic: {mode.upper()}.
* NORMAL and VIBRATO inputs: 10 mVpk / 1 kHz.
* {('Vibrato oscillator enabled; dynamic lamp/LDR active.' if mode=='active' else 'Vibrato pedal open; oscillator stopped; dark LDR reference.')}
* Exports B/C/D rails, preamp plates, channel branches and speaker output.
* Diagnostic only; not a factory-accuracy or hardware acceptance test.
"""
    (OUT/f"AB763_R0.7_TREMOLO_CROSSTALK_{mode.upper()}.cir").write_text(header+text)
    print(OUT/f"AB763_R0.7_TREMOLO_CROSSTALK_{mode.upper()}.cir")
