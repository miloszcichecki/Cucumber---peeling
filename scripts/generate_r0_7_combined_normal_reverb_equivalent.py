#!/usr/bin/env python3
"""Build full-connected R0.7 no-wet baseline and combined Normal/reverb load equivalent."""
from pathlib import Path
import json, math, re, sys

ROOT=Path(__file__).resolve().parents[1]
MODE=sys.argv[1] if len(sys.argv)>1 else "baseline"
OUT_ARG=sys.argv[3] if MODE=="equivalent" and len(sys.argv)>3 else (sys.argv[2] if MODE=="baseline" and len(sys.argv)>2 else None)
OUT=Path(OUT_ARG) if OUT_ARG else ROOT/"artifacts/combined-normal-reverb-equivalent"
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

def read_op(log):
    s=Path(log).read_text(errors="replace").lower()
    out={}
    keys=("a","b","c","d","pn1","gn1","kn1","pn2","gn2","ka","pv2","v3p","v3g","v3k","v4ap","v4ag","ke","v4bp","v4bg")
    for key in keys:
        m=re.search(rf"(?m)^\s*v\({key}\)\s*=\s*([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?)",s)
        if not m: raise ValueError(f"baseline log missing v({key})")
        out[key]=float(m.group(1))
    return out

def ip(vp,vg,mu,ex,kg1,kp,kvb):
    a=kp*(1/mu+vg/math.sqrt(kvb+vp*vp))
    x=(vp/kp)*math.log1p(math.exp(a))
    return max(x,0.0)**ex/kg1

def derivatives(vp,vg,mu,ex,kg1,kp,kvb):
    h=1e-3
    gp=(ip(vp+h,vg,mu,ex,kg1,kp,kvb)-ip(vp-h,vg,mu,ex,kg1,kp,kvb))/(2*h)
    gm=(ip(vp,vg+h,mu,ex,kg1,kp,kvb)-ip(vp,vg-h,mu,ex,kg1,kp,kvb))/(2*h)
    if gp<=0 or gm<=0: raise ValueError("invalid Koren derivatives")
    return 1/gp,gm

def add_triode_equivalent(t,tag,p,g,k,i,rp,gm,cgk,cgp,cpk):
    ctrl_g=f"{tag}_G_AC"; ctrl_k=f"{tag}_K_AC"; ctrl_mid=f"{tag}_AC_MID"
    text=(
      f"I_EQ_{tag} {p} {k} DC {i:.12g} AC 0\n"
      f"C_EQ_{tag}_RP {p} {ctrl_mid} 1\n"
      f"R_EQ_{tag}_RP {ctrl_mid} {k} {rp:.12g}\n"
      f"C_EQ_{tag}_GK {g} {k} {cgk}p\n"
      f"C_EQ_{tag}_GP {g} {p} {cgp}p\n"
      f"C_EQ_{tag}_PK {p} {k} {cpk}p\n"
      f"C_EQ_{tag}_GCTRL {g} {ctrl_g} 1\n"
      f"C_EQ_{tag}_KCTRL {k} {ctrl_k} 1\n"
      f"R_EQ_{tag}_GCTRL {ctrl_g} 0 1G\n"
      f"R_EQ_{tag}_KCTRL {ctrl_k} 0 1G\n"
      f"G_EQ_{tag} {p} {k} {ctrl_g} {ctrl_k} {gm:.12g}"
    )
    return text

def make_baseline():
    t=BASE_PATH.read_text()
    t=once(t,"F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0.001","F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0","no-wet baseline")
    t=once(t,"ac dec 30 10 100k","ac dec 50 20 20k","audio-band sweep")
    pat=re.compile(r"(?m)^wrdata\s+\S+\.dat\s+vdb\(OUT_HOT\)\s+vp\(OUT_HOT\)\s*$")
    vectors="vdb(VIB_DRY) vp(VIB_DRY) vdb(MIX) vp(MIX) vdb(V4BP) vp(V4BP) vdb(INT_TOP) vp(INT_TOP) vdb(OUT_HOT) vp(OUT_HOT)"
    t,n=pat.subn(f"wrdata artifacts/combined-normal-reverb-equivalent/data/BASELINE.dat {vectors}",t)
    if n!=1: raise ValueError(f"baseline wrdata line count={n}")
    t="* DIAGNOSTIC ONLY — full factory reference, tank transfer disabled; canonical R0.7 unchanged.\n"+t
    p=DECKS/"BASELINE_NO_WET.cir"; p.write_text(t); return p

def make_equivalent(log):
    op=read_op(log)
    params={}
    specs=[
      ("V1A","PN1","GN1","KN1",(op["d"]-op["pn1"])/100000,op["pn1"]-op["kn1"],op["gn1"]-op["kn1"],100,1.5,657.962,679.774,25690.8,1.6,1.7,0.46),
      ("V1B","PN2","GN2","KA",(op["d"]-op["pn2"])/100000,op["pn2"]-op["ka"],op["gn2"]-op["ka"],100,1.5,657.962,679.774,25690.8,1.6,1.7,0.46),
      ("V3","V3P","V3G","V3K",(op["b"]-op["v3p"])/4700,op["v3p"]-op["v3k"],op["v3g"]-op["v3k"],60,1.5,359.443,211.35,300,4.4,3.0,1.0),
      ("V4A","V4AP","V4AG","KE",(op["d"]-op["v4ap"])/100000,op["v4ap"]-op["ke"],op["v4ag"]-op["ke"],100,1.5,657.962,679.774,25690.8,1.6,1.7,0.46)
    ]
    t=BASE_PATH.read_text()
    t=once(t,"F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0.001","F_TANK_TRANSFER TANK_OUT 0 V_TANK_SENSE 0","no-wet equivalent")
    removals={
      "V1A":"X_V1A PN1 GN1 KN1 12AX7",
      "V1B":"X_V1B PN2 GN2 KA 12AX7",
      "V3B":"X_V3_UNIT2 V3P V3G V3K 12AT7",
      "V3A":"X_V3_UNIT1 V3P V3G V3K 12AT7",
      "V4A":"X_V4A V4AP V4AG KE 12AX7"
    }
    for key,line in removals.items():
        t=once(t,line,"* REMOVED FOR COMBINED LOAD EQUIVALENT: "+line,"remove "+key)
    # Insert each equivalent beside the corresponding original cathode/plate network.
    anchors={"V1A":"C_V1A_BYP KN1 0 25u","V1B":"R_V1B_GRID GN2 0 1meg","V3":"C_V3_CATH_BYP V3K 0 25u","V4A":"R_V4A_PLATE D V4AP 100k"}
    for item in specs:
        tag,p,g,k,current,vpk,vgk,mu,ex,kg1,kp,kvb,cgk,cgp,cpk=item
        rp,gm=derivatives(vpk,vgk,mu,ex,kg1,kp,kvb)
        count=2 if tag=="V3" else 1
        if tag=="V3": rp=rp/2; gm=gm*2
        eq=add_triode_equivalent(t,tag,p,g,k,current,rp,gm,cgk,cgp,cpk)
        if tag=="V1A":
            t=once(t,anchors[tag],anchors[tag]+"\n"+eq,"insert V1A load equivalent")
        elif tag=="V1B":
            t=once(t,anchors[tag],anchors[tag]+"\n"+eq,"insert V1B load equivalent")
        elif tag=="V3":
            t=once(t,anchors[tag],anchors[tag]+"\n"+eq,"insert V3 load equivalent")
        else:
            t=once(t,anchors[tag],anchors[tag]+"\n"+eq,"insert V4A load equivalent")
        params[tag]={"dc_current_A":current,"rp_ohm":rp,"gm_S":gm,"vpk_V":vpk,"vgk_V":vgk}
    t=once(t,"ac dec 30 10 100k","ac dec 50 20 20k","audio-band sweep")
    pat=re.compile(r"(?m)^wrdata\s+\S+\.dat\s+vdb\(OUT_HOT\)\s+vp\(OUT_HOT\)\s*$")
    vectors="vdb(VIB_DRY) vp(VIB_DRY) vdb(MIX) vp(MIX) vdb(V4BP) vp(V4BP) vdb(INT_TOP) vp(INT_TOP) vdb(OUT_HOT) vp(OUT_HOT)"
    t,n=pat.subn(f"wrdata artifacts/combined-normal-reverb-equivalent/data/EQUIVALENT.dat {vectors}",t)
    if n!=1: raise ValueError(f"equivalent wrdata line count={n}")
    t="* DIAGNOSTIC ONLY — Normal and reverb triodes replaced by DC/small-signal load equivalents; canonical R0.7 unchanged.\n"+t
    p=DECKS/"EQUIVALENT_NO_WET.cir"; p.write_text(t)
    result={"deck":str(p.relative_to(ROOT)),"baseline_op":op,"equivalents":params}
    (OUT/"equivalent_parameters.json").write_text(json.dumps(result,indent=2)+"\n")
    return result

if __name__=="__main__":
    if MODE=="baseline": print(make_baseline())
    elif MODE=="equivalent":
        if len(sys.argv)<3: raise SystemExit("usage: script equivalent <baseline_log> [output_dir]")
        print(make_equivalent(sys.argv[2]))
    else: raise SystemExit("mode must be baseline or equivalent")
