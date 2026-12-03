#!/usr/bin/env python3
"""Generate the minimum V2A loaded large-signal sweep using factory HIGH-input jack normalling and physical potentiometer models."""
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/v2a-large-signal"
OUT=OUT if OUT.is_absolute() else ROOT/OUT
DECKS=OUT/"decks"
DATA=OUT/"data"
DECKS.mkdir(parents=True,exist_ok=True)
DATA.mkdir(parents=True,exist_ok=True)
BASE=(ROOT/"tests/AB763_FULL_R0.8_VIBRATO_AC_DIAG_R0.4_PHYSICAL_POTS_HIGH_INPUT.cir").read_text()
if ".subckt POT3" not in BASE or "X_VIB_TREBLE_POT" not in BASE:
    raise SystemExit("Physical potentiometer fixture missing explicit POT3 model/instances")

def once(t,o,n,label):
    c=t.count(o)
    if c!=1: raise ValueError(f"{label}: expected one occurrence, got {c}")
    return t.replace(o,n,1)

cases=[]
for name,amp in (("VIN_10mV","0.01"),("VIN_50mV","0.05"),("VIN_100mV","0.1"),("VIN_250mV","0.25"),("VIN_500mV","0.5"),("VIN_1V","1.0")):
    t=BASE.replace("v(KV2)","v(KA)")
    t=once(t,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)",f"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 {amp} 1000)",name+" input amplitude")
    t=once(t,"V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0.01 1000)","V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0 1000)",name+" isolate Vibrato")
    t=once(t,"R_VIBRATO_ENABLE_CLOSED TFOOT 0 0.1","R_VIBRATO_ENABLE_OPEN TFOOT 0 1G",name+" disable tremolo")
    t=once(t,"F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0.001","F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0",name+" disable wet reverb")
    start=t.index("echo === COMPLETE CONNECTED R0.7 VIBRATO AC RESPONSE ===")
    end=t.index("echo === END COMPLETE R0.7 VIBRATO AC DIAGNOSTIC ===",start)
    block=f"""echo === {name} V2A LARGE-SIGNAL TRANSIENT ===
tran 5u 0.1 0 5u
set wr_singlescale
set wr_vecnames
wrdata artifacts/v2a-large-signal/data/{name}.dat v(GV1) v(KV1) v(PV1) v(GV2) v(PV2) v(D)
"""
    t=t[:start]+block+t[end:]
    t=f"* DIAGNOSTIC ONLY — {name}; V2A loaded nonlinear sweep, tremolo off, Normal input zero, wet reverb disabled.\n"+t
    p=DECKS/f"{name}.cir"; p.write_text(t)
    cases.append({"name":name,"input_peak_V":float(amp),"deck":str(p.relative_to(ROOT))})
(OUT/"manifest.json").write_text(json.dumps(cases,indent=2)+"\n")
print(f"Generated {len(cases)} V2A large-signal amplitude fixtures")
