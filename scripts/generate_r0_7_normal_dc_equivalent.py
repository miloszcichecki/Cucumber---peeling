#!/usr/bin/env python3
"""Compare original NORMAL channel with a DC-current-only equivalent.

Diagnostic-only: the original R0.7 reference is read-only. The replacement
uses fixed current sinks equal to the measured V1A/V1B plate currents to test
whether preserving DC loading alone also preserves the connected MIX load.
"""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts/normal-dc-equivalent/decks"
OUT = OUT if OUT.is_absolute() else ROOT / OUT
OUT.mkdir(parents=True, exist_ok=True)
DATA = OUT.parent / "data"
DATA.mkdir(parents=True, exist_ok=True)
BASE = (ROOT / "tests/AB763_FULL_R0.7_NORMAL_AC_DIAG_R0.2.cir").read_text()

def once(text, old, new, label):
    n=text.count(old)
    if n!=1: raise ValueError(f"{label}: expected one occurrence, got {n}")
    return text.replace(old,new,1)

def make(name, equivalent=False):
    text=BASE
    text=once(text,"V_NORM_IN JN1 0 DC 0 AC 1 SIN(0 0.01 1000)",
              "V_NORM_IN JN1 0 DC 0 AC 0 SIN(0 0.01 1000)",name+" ground NORMAL input")
    text=once(text,"V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)",
              "V_VIB_IN JV1 0 DC 0 AC 0 SIN(0 0.01 1000)\\nI_MIX_TEST MIX 0 DC 0 AC 1",name+" inject MIX current")
    if equivalent:
        text=once(text,"X_V1A PN1 GN1 KN1 12AX7",
                  "* REMOVED: X_V1A PN1 GN1 KN1 12AX7",name+" remove V1A")
        text=once(text,"X_V1B PN2 GN2 KA 12AX7",
                  "* REMOVED: X_V1B PN2 GN2 KA 12AX7",name+" remove V1B")
        text=once(text,"R_V1A_CATH KN1 0 1.5k",
                  "R_V1A_CATH KN1 0 1.5k\\nI_EQ_V1A PN1 KN1 DC 1.38464302m AC 0",name+" V1A DC sink")
        text=once(text,"R_V1B_GRID GN2 0 1meg",
                  "R_V1B_GRID GN2 0 1meg\\nI_EQ_V1B PN2 KA DC 1.32464201m AC 0",name+" V1B DC sink")
    text=once(text,"ac dec 30 10 100k","ac dec 50 20 20k",name+" sweep")
    anchor="ac dec 50 20 20k"
    measures="""\\nmeas ac MIXZDB_100HZ FIND vdb(MIX) AT=100
meas ac MIXZDB_1KHZ FIND vdb(MIX) AT=1k
meas ac MIXZDB_10KHZ FIND vdb(MIX) AT=10k
meas ac MIXZPH_100HZ FIND vp(MIX) AT=100
meas ac MIXZPH_1KHZ FIND vp(MIX) AT=1k
meas ac MIXZPH_10KHZ FIND vp(MIX) AT=10k"""
    text=once(text,anchor,anchor+measures,name+" measurements")
    old="wrdata artifacts/full-static-ac-r0.7-switchfix/AB763_FULL_R0.7_NORMAL_AC_DIAG_R0.2.dat vdb(OUT_HOT) vp(OUT_HOT)"
    text=once(text,old,f"wrdata artifacts/normal-dc-equivalent/data/{name}.dat vdb(MIX) vp(MIX)",name+" raw data")
    op="print v(A) v(B) v(C) v(D) v(BRAW) v(BIAS_RAW) v(NBIAS)"
    extra="""\\nprint v(PN1) v(PN2) v(KN1) v(KA) v(PV2)
let I_V1A_DC = (v(D)-v(PN1))/100k
let I_V1B_DC = (v(D)-v(PN2))/100k
let I_KA_RES = v(KA)/820
print I_V1A_DC I_V1B_DC I_KA_RES"""
    text=once(text,op,op+extra,name+" OP probes")
    text=f"* DIAGNOSTIC ONLY — {name}; original R0.7 canonical circuit unchanged.\\n"+text
    deck=OUT/f"{name}.cir"
    deck.write_text(text)
    return {"name":name,"dc_current_equivalent":equivalent,"deck":str(deck.relative_to(ROOT))}

manifest=[make("NORMAL_ORIGINAL",False),make("NORMAL_DC_CURRENT_EQUIVALENT",True)]
(OUT.parent/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\\n")
print(f"Generated {len(manifest)} diagnostic decks in {OUT}")
