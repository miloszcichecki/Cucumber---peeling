#!/usr/bin/env python3
"""Generate baseline and DC/small-signal reverb-load equivalent fixtures.

The factory reference is never edited. Both fixtures disable tank signal
transfer (no-wet condition) while retaining the passive tank/transformer port
loads. The equivalent replaces only V3 driver and V4A recovery triodes with
current sinks and model-derived small-signal plate conductances.
"""
from pathlib import Path
import json
import math
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
MODE=sys.argv[1] if len(sys.argv)>1 else "baseline"
OUT_ARG=sys.argv[3] if MODE=="equivalent" and len(sys.argv)>3 else (sys.argv[2] if MODE=="baseline" and len(sys.argv)>2 else None)
OUT=Path(OUT_ARG) if OUT_ARG else ROOT/"artifacts/reverb-load-equivalent"
OUT=OUT if OUT.is_absolute() else ROOT/OUT
DECKS=OUT/"decks"
DATA=OUT/"data"
DECKS.mkdir(parents=True,exist_ok=True)
DATA.mkdir(parents=True,exist_ok=True)
BASE_PATH=ROOT/"tests/AB763_FULL_R0.7_VIBRATO_AC_DIAG_R0.2.cir"

def once(t,o,n,label):
    c=t.count(o)
    if c!=1: raise ValueError(f"{label}: expected one occurrence, got {c}")
    return t.replace(o,n,1)

def make_base():
    t=BASE_PATH.read_text()
    t=once(t,"F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0.001",
           "F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0",
           "disable only wet transfer; preserve passive tank port loads")
    t=once(t,"ac dec 30 10 100k","ac dec 50 20 20k","audio-band AC sweep")
    pat=re.compile(r"(?m)^wrdata\s+\S+\.dat\s+vdb\(OUT_HOT\)\s+vp\(OUT_HOT\)\s*$")
    t,n=pat.subn("wrdata artifacts/reverb-load-equivalent/data/BASELINE.dat vdb(VIB_DRY) vp(VIB_DRY) vdb(V4BP) vp(V4BP) vdb(INT_TOP) vp(INT_TOP) vdb(OUT_HOT) vp(OUT_HOT)",t)
    if n!=1: raise ValueError(f"baseline raw-data statement count={n}")
    t="* DIAGNOSTIC ONLY — reverb no-wet baseline; canonical R0.7 unchanged.\n"+t
    p=DECKS/"BASELINE_NO_WET.cir"
    p.write_text(t)
    return p

def read_op(log):
    s=Path(log).read_text(errors="replace").lower()
    out={}
    for key in ("b","d","v3p","v3g","v3k","v4ap","v4ag","ke"):
        m=re.search(rf"(?m)^\s*v\({key}\)\s*=\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?)",s)
        if not m: raise ValueError(f"baseline log missing v({key})")
        out[key]=float(m.group(1))
    return out

def triode_ip(vp,vg,mu,ex,kg1,kp,kvb):
    a=kp*(1/mu+vg/math.sqrt(kvb+vp*vp))
    x=(vp/kp)*math.log1p(math.exp(a))
    return max(x,0.0)**ex/kg1

def rp_koren(vp,vg,mu,ex,kg1,kp,kvb):
    h=1e-3
    gp=(triode_ip(vp+h,vg,mu,ex,kg1,kp,kvb)-triode_ip(vp-h,vg,mu,ex,kg1,kp,kvb))/(2*h)
    if gp<=0: raise ValueError(f"nonpositive plate conductance {gp}")
    return 1/gp

def gm_koren(vp,vg,mu,ex,kg1,kp,kvb):
    h=1e-3
    gm=(triode_ip(vp,vg+h,mu,ex,kg1,kp,kvb)-triode_ip(vp,vg-h,mu,ex,kg1,kp,kvb))/(2*h)
    if gm<=0: raise ValueError(f"nonpositive transconductance {gm}")
    return gm

def make_equivalent(log):
    op=read_op(log)
    i_v3=(op["b"]-op["v3p"])/4700.0
    i_v4a=(op["d"]-op["v4ap"])/100000.0
    v3pk=op["v3p"]-op["v3k"]
    v3gk=op["v3g"]-op["v3k"]
    v4apk=op["v4ap"]-op["ke"]
    v4agk=op["v4ag"]-op["ke"]
    rp_v3_single=rp_koren(v3pk,v3gk,60,1.5,359.443,211.35,300)
    rp_v3_parallel=rp_v3_single/2.0
    gm_v3_total=2.0*gm_koren(v3pk,v3gk,60,1.5,359.443,211.35,300)
    rp_v4a=rp_koren(v4apk,v4agk,100,1.5,657.962,679.774,25690.8)
    gm_v4a=gm_koren(v4apk,v4agk,100,1.5,657.962,679.774,25690.8)
    t=BASE_PATH.read_text()
    t=once(t,"F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0.001",
           "F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0",
           "disable wet transfer")
    t=once(t,"X_V3_UNIT2 V3P V3G V3K 12AT7",
           "* REMOVED FOR LOAD EQUIVALENT: X_V3_UNIT2 V3P V3G V3K 12AT7","remove V3 unit 2")
    t=once(t,"X_V3_UNIT1 V3P V3G V3K 12AT7",
           "* REMOVED FOR LOAD EQUIVALENT: X_V3_UNIT1 V3P V3G V3K 12AT7","remove V3 unit 1")
    t=once(t,"C_V3_CATH_BYP V3K 0 25u",
           f"C_V3_CATH_BYP V3K 0 25u\nI_EQ_V3 V3P V3K DC {i_v3:.12g} AC 0\nC_EQ_V3_AC V3P EQ_V3_AC 1\nR_EQ_V3_AC EQ_V3_AC V3K {rp_v3_parallel:.9g}\nC_EQ_V3_GK V3G V3K 4.4p\nC_EQ_V3_GP V3G V3P 3.0p\nC_EQ_V3_PK V3P V3K 1.0p\nC_EQ_V3_G_CTRL V3G V3G_AC 1\nC_EQ_V3_K_CTRL V3K V3K_AC 1\nR_EQ_V3_G_CTRL V3G_AC 0 1G\nR_EQ_V3_K_CTRL V3K_AC 0 1G\nG_EQ_V3 V3P V3K V3G_AC V3K_AC {gm_v3_total:.12g}",
           "insert V3 DC and small-signal equivalent")
    t=once(t,"X_V4A V4AP V4AG KE 12AX7",
           "* REMOVED FOR LOAD EQUIVALENT: X_V4A V4AP V4AG KE 12AX7","remove V4A")
    t=once(t,"R_V4A_PLATE D V4AP 100k",
           f"R_V4A_PLATE D V4AP 100k\nI_EQ_V4A V4AP KE DC {i_v4a:.12g} AC 0\nC_EQ_V4A_AC V4AP EQ_V4A_AC 1\nR_EQ_V4A_AC EQ_V4A_AC KE {rp_v4a:.9g}\nC_EQ_V4A_GK V4AG KE 1.6p\nC_EQ_V4A_GP V4AG V4AP 1.7p\nC_EQ_V4A_PK V4AP KE 0.46p\nC_EQ_V4A_G_CTRL V4AG V4AG_AC 1\nC_EQ_V4A_K_CTRL KE KE_AC 1\nR_EQ_V4A_G_CTRL V4AG_AC 0 1G\nR_EQ_V4A_K_CTRL KE_AC 0 1G\nG_EQ_V4A V4AP KE V4AG_AC KE_AC {gm_v4a:.12g}",
           "insert V4A DC and small-signal equivalent")
    t=once(t,"ac dec 30 10 100k","ac dec 50 20 20k","audio-band AC sweep")
    pat=re.compile(r"(?m)^wrdata\s+\S+\.dat\s+vdb\(OUT_HOT\)\s+vp\(OUT_HOT\)\s*$")
    t,n=pat.subn("wrdata artifacts/reverb-load-equivalent/data/EQUIVALENT.dat vdb(VIB_DRY) vp(VIB_DRY) vdb(V4BP) vp(V4BP) vdb(INT_TOP) vp(INT_TOP) vdb(OUT_HOT) vp(OUT_HOT)",t)
    if n!=1: raise ValueError(f"equivalent raw-data statement count={n}")
    t="* DIAGNOSTIC ONLY — V3/V4A replaced by DC+AC loading equivalents; canonical R0.7 unchanged.\n"+t
    p=DECKS/"EQUIVALENT_NO_WET.cir"
    p.write_text(t)
    result={"deck":str(p.relative_to(ROOT)),"baseline_op":op,"derived":{"i_v3_total_A":i_v3,"i_v4a_A":i_v4a,"rp_v3_parallel_ohm":rp_v3_parallel,"gm_v3_total_S":gm_v3_total,"rp_v4a_ohm":rp_v4a,"gm_v4a_S":gm_v4a}}
    (OUT/"equivalent_parameters.json").write_text(json.dumps(result,indent=2)+"\n")
    return result

if __name__=="__main__":
    mode=MODE
    if mode=="baseline":
        print(make_base())
    elif mode=="equivalent":
        if len(sys.argv)<3: raise SystemExit("usage: script equivalent <baseline_log>")
        print(make_equivalent(sys.argv[2]))
    else:
        raise SystemExit("mode must be baseline or equivalent")
