#!/usr/bin/env python3
"""Generate original vs DC+small-signal equivalent NORMAL loading fixtures.

Diagnostic-only. The canonical R0.7 circuit remains read-only. The equivalent
uses measured DC plate currents and model-derived incremental plate resistance
for V1A/V1B, with 1 F capacitors to keep the AC shunts out of the DC operating
point.
"""
from pathlib import Path
import json
import sys

ROOT=Path(__file__).resolve().parents[1]
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/"artifacts/normal-ac-equivalent/decks"
OUT=OUT if OUT.is_absolute() else ROOT/OUT
OUT.mkdir(parents=True,exist_ok=True)
DATA=OUT.parent/"data"
DATA.mkdir(parents=True,exist_ok=True)
BASE=(ROOT/"tests/AB763_FULL_R0.7_NORMAL_AC_DIAG_R0.2.cir").read_text()

def once(t,o,n,label):
    c=t.count(o)
    if c!=1: raise ValueError(f"{label}: expected one occurrence, got {c}")
    return t.replace(o,n,1)

def make(name,equivalent=False):
    t=BASE
    t=once(t,"V_NORM_IN JN1 0 DC 0 AC 1 SIN(0 0.01 1000)",
           "V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0.01 1000)",name+" ground NORMAL")
    t=once(t,"V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)",
           "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)\nI_MIX_TEST MIX 0 DC 0 AC 1",name+" MIX current")
    if equivalent:
        t=once(t,"X_V1A PN1 GN1 KN1 12AX7","* REMOVED: X_V1A PN1 GN1 KN1 12AX7",name+" remove V1A")
        t=once(t,"X_V1B PN2 GN2 KA 12AX7","* REMOVED: X_V1B PN2 GN2 KA 12AX7",name+" remove V1B")
        t=once(t,"R_V1A_CATH KN1 0 1.5k",
               "R_V1A_CATH KN1 0 1.5k\nI_EQ_V1A PN1 KN1 DC 1.38464302m AC 0\nC_EQ_V1A_AC PN1 EQ_V1A_AC 1\nR_EQ_V1A_AC EQ_V1A_AC KN1 56.9580357k\nC_EQ_V1A_GK GN1 KN1 1.6p\nC_EQ_V1A_GP GN1 PN1 1.7p\nC_EQ_V1A_PK PN1 KN1 0.46p",name+" V1A equivalent")
        t=once(t,"R_V1B_GRID GN2 0 1meg",
               "R_V1B_GRID GN2 0 1meg\nI_EQ_V1B PN2 KA DC 1.32464201m AC 0\nC_EQ_V1B_AC PN2 EQ_V1B_AC 1\nR_EQ_V1B_AC EQ_V1B_AC KA 58.1939178k\nC_EQ_V1B_GK GN2 KA 1.6p\nC_EQ_V1B_GP GN2 PN2 1.7p\nC_EQ_V1B_PK PN2 KA 0.46p",name+" V1B equivalent")
    t=once(t,"ac dec 30 10 100k","ac dec 50 20 20k",name+" sweep")
    anchor="ac dec 50 20 20k"
    measures="""\nmeas ac MIXZDB_100HZ FIND vdb(MIX) AT=100
meas ac MIXZDB_1KHZ FIND vdb(MIX) AT=1k
meas ac MIXZDB_10KHZ FIND vdb(MIX) AT=10k
meas ac MIXZPH_100HZ FIND vp(MIX) AT=100
meas ac MIXZPH_1KHZ FIND vp(MIX) AT=1k
meas ac MIXZPH_10KHZ FIND vp(MIX) AT=10k"""
    t=once(t,anchor,anchor+measures,name+" measurements")
    old="wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_NORMAL_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)"
    t=once(t,old,f"wrdata artifacts/normal-ac-equivalent/data/{name}.dat vdb(MIX) vp(MIX)",name+" raw data")
    op="print v(A) v(B) v(C) v(D) v(BRAW) v(BIAS_RAW) v(NBIAS)"
    extra="""\nprint v(PN1) v(PN2) v(KN1) v(KA) v(PV2)
let I_V1A_DC = (v(D)-v(PN1))/100k
let I_V1B_DC = (v(D)-v(PN2))/100k
let I_KA_RES = v(KA)/820
print I_V1A_DC I_V1B_DC I_KA_RES"""
    t=once(t,op,op+extra,name+" OP probes")
    t=f"* DIAGNOSTIC ONLY — {name}; original R0.7 canonical circuit unchanged.\n"+t
    p=OUT/f"{name}.cir"
    p.write_text(t)
    return {"name":name,"equivalent":equivalent,"deck":str(p.relative_to(ROOT))}

manifest=[make("NORMAL_ORIGINAL",False),make("NORMAL_DC_AND_AC_EQUIVALENT",True)]
(OUT.parent/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
print(f"Generated {len(manifest)} diagnostic decks in {OUT}")
