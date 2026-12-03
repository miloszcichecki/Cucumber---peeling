#!/usr/bin/env python3
"""Generate minimum send/return port-impedance extraction fixtures.

The original no-wet factory reference and the current V3/V4A load equivalent
are compared at only the two interfaces that remain after removing spring
reverb: VIB_DRY send loading and V4B grid wet-return loading.
"""
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/reverb-port-impedances"
OUT=OUT if OUT.is_absolute() else ROOT/OUT
DECKS=OUT/"decks"
DATA=OUT/"data"
DECKS.mkdir(parents=True,exist_ok=True)
DATA.mkdir(parents=True,exist_ok=True)
BASE=(ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir").read_text()

I_V3=0.003962870638297874
I_V4A=0.00132464201
RP_V3_PAR=16065.583256852899
RP_V4A=58193.917799368974

def once(t,o,n,label):
    c=t.count(o)
    if c!=1: raise ValueError(f"{label}: expected one occurrence, got {c}")
    return t.replace(o,n,1)

def equivalent(t):
    t=once(t,"X_V3_UNIT2 V3P V3G V3K 12AT7","* REMOVED: X_V3_UNIT2 V3P V3G V3K 12AT7","remove V3B")
    t=once(t,"X_V3_UNIT1 V3P V3G V3K 12AT7","* REMOVED: X_V3_UNIT1 V3P V3G V3K 12AT7","remove V3A")
    t=once(t,"C_V3_CATH_BYP V3K 0 25u",
      f"C_V3_CATH_BYP V3K 0 25u\nI_EQ_V3 V3P V3K DC {I_V3:.12g} AC 0\nC_EQ_V3_AC V3P EQ_V3_AC 1\nR_EQ_V3_AC EQ_V3_AC V3K {RP_V3_PAR:.9g}\nC_EQ_V3_GK V3G V3K 4.4p\nC_EQ_V3_GP V3G V3P 3.0p\nC_EQ_V3_PK V3P V3K 1.0p","V3 equivalent")
    t=once(t,"X_V4A V4AP V4AG KE 12AX7","* REMOVED: X_V4A V4AP V4AG KE 12AX7","remove V4A")
    t=once(t,"R_V4A_PLATE D V4AP 100k",
      f"R_V4A_PLATE D V4AP 100k\nI_EQ_V4A V4AP KE DC {I_V4A:.12g} AC 0\nC_EQ_V4A_AC V4AP EQ_V4A_AC 1\nR_EQ_V4A_AC EQ_V4A_AC KE {RP_V4A:.9g}\nC_EQ_V4A_GK V4AG KE 1.6p\nC_EQ_V4A_GP V4AG V4AP 1.7p\nC_EQ_V4A_PK V4AP KE 0.46p","V4A equivalent")
    return t

def build(port,kind):
    t=BASE
    t=once(t,"F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0.001","F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0","no-wet condition")
    t=once(t,"V_VIB_IN JV1 0 DC 0 AC 1 SIN(0 0.01 1000)","V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","AC-ground Vibrato source")
    if kind=="equivalent":
        t=equivalent(t)
    if port=="SEND":
        t=once(t,"C_REVERB_SEND VIB_DRY V3G 500p","R_SEND_SENSE VIB_DRY VIB_DRY_SEND 1\nC_REVERB_SEND VIB_DRY_SEND V3G 500p","send sense resistor")
        t=once(t,"V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)\nI_SEND_TEST VIB_DRY 0 DC 0 AC 1","send current injection")
        vectors="vdb(VIB_DRY) vp(VIB_DRY) vdb(VIB_DRY_SEND) vp(VIB_DRY_SEND)"
    else:
        t=once(t,"R_REVERB_RETURN REV_WIPER V4BG 470k","R_RETURN_SENSE REV_WIPER_SENSE REV_WIPER 1\nR_REVERB_RETURN REV_WIPER_SENSE V4BG 470k","return sense resistor")
        t=once(t,"V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)","V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)\nI_RETURN_TEST V4BG 0 DC 0 AC 1","return current injection")
        vectors="vdb(V4BG) vp(V4BG) vdb(REV_WIPER_SENSE) vp(REV_WIPER_SENSE) vdb(REV_WIPER) vp(REV_WIPER)"
    t=once(t,"ac dec 30 10 100k","ac dec 50 20 20k","port AC sweep")
    import re
    pat=re.compile(r"(?m)^wrdata\s+\S+\.dat\s+vdb\(OUT_HOT\)\s+vp\(OUT_HOT\)\s*$")
    target=f"wrdata artifacts/reverb-port-impedances/data/{port}_{kind.upper()}.dat {vectors}"
    t,n=pat.subn(target,t)
    if n!=1: raise ValueError(f"{port}/{kind}: raw data line count={n}")
    t=f"* DIAGNOSTIC ONLY — {port} port impedance, {kind}; canonical R0.7 unchanged.\n"+t
    p=DECKS/f"{port}_{kind.upper()}.cir"
    p.write_text(t)
    return str(p.relative_to(ROOT))

manifest=[]
for port in ("SEND","RETURN"):
    for kind in ("baseline","equivalent"):
        manifest.append({"port":port,"kind":kind,"deck":build(port,kind)})
(OUT/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
print(f"Generated {len(manifest)} port-impedance fixtures in {DECKS}")
