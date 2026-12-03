#!/usr/bin/env python3
"""Generate minimum 5-point V5 speed/intensity transient control-range fixtures."""
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/tremolo-control-range"
OUT=OUT if OUT.is_absolute() else ROOT/OUT
DECKS=OUT/"decks"
DATA=OUT/"data"
DECKS.mkdir(parents=True,exist_ok=True)
DATA.mkdir(parents=True,exist_ok=True)
BASE_PATH=ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"
BASE=BASE_PATH.read_text()

def once(t,o,n,label):
    c=t.count(o)
    if c!=1: raise ValueError(f"{label}: expected one occurrence, got {c}")
    return t.replace(o,n,1)

def make(name,speed,int_top,int_bottom):
    t=BASE
    t=once(t,"V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0.01 1000)",
           "V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0 1000)",name+" isolate Vibrato only")
    t=once(t,"R_SPEED_CONTROL TOSC1 TOSC2 1.5meg",
           f"R_SPEED_CONTROL TOSC1 TOSC2 {speed}",name+" speed control")
    t=once(t,"R_INTENSITY_TOP INT_TOP INT_WIPER 25k",
           f"R_INTENSITY_TOP INT_TOP INT_WIPER {int_top}",name+" intensity top")
    t=once(t,"R_INTENSITY_BOTTOM INT_WIPER 0 25k",
           f"R_INTENSITY_BOTTOM INT_WIPER 0 {int_bottom}",name+" intensity bottom")
    t=once(t,"F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0.001",
           "F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0",name+" no-wet target condition")
    start=t.index("echo === COMPLETE CONNECTED R0.7 VIBRATO AC RESPONSE ===")
    end=t.index("echo === END COMPLETE R0.7 VIBRATO AC DIAGNOSTIC ===",start)
    vectors="v(V5AP) v(TOSC1) v(TOSC3) v(LAMP_STATE) v(LDR_STATE) v(INT_TOP) v(INT_WIPER) v(VIB_DRY) v(MIX) v(OUT_HOT) v(B) v(C) v(D) v(LAMP_FEED) v(V5BP)"
    block=f"""echo === {name} TRANSIENT CONTROL-RANGE DIAGNOSTIC ===
tran 100u 8s 0 100u
set wr_singlescale
set wr_vecnames
wrdata artifacts/tremolo-control-range/data/{name}.dat {vectors}
"""
    t=t[:start]+block+t[end:]
    t=f"* DIAGNOSTIC ONLY — {name}; normal input zero, reverb wet transfer disabled; canonical R0.7 unchanged.\n"+t
    p=DECKS/f"{name}.cir"
    p.write_text(t)
    return {"name":name,"speed_resistance_ohm":speed,"intensity_top_ohm":int_top,"intensity_bottom_ohm":int_bottom,"deck":str(p.relative_to(ROOT))}

cases=[
 make("SPEED_FAST", "1", "25k", "25k"),
 make("SPEED_MID", "1.5meg", "25k", "25k"),
 make("SPEED_SLOW", "3meg", "25k", "25k"),
 make("INTENSITY_MIN", "1.5meg", "50k", "1"),
 make("INTENSITY_MAX", "1.5meg", "1", "50k"),
]
(OUT/"manifest.json").write_text(json.dumps(cases,indent=2)+"\n")
print(f"Generated {len(cases)} 8-second transient fixtures in {DECKS}")
