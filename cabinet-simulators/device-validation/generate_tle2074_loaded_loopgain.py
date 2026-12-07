#!/usr/bin/env python3
"""Generate loaded loop-gain cases for the two final Sallen-Key output stages."""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/"cabinet-simulators/device-validation/CAB_FENDER_FULL_CASCADE_TLE2074_TI_R0.2.cir"
OUT=ROOT/"artifacts/cab-fender-loaded-loopgain"
base=SOURCE.read_text(encoding="utf-8")
base=re.sub(r"(?is)\.control.*?\.endc\s*\.end\s*$","",base)
base=base.replace("V_TWIN IN_TWIN 0 AC 1","V_TWIN IN_TWIN 0 AC 0")
base=base.replace("V_BASS IN_BASS 0 AC 1","V_BASS IN_BASS 0 AC 0")
base=base.replace("R_TW_FINAL_LOAD TW_FINAL 0 100k",
                  "R_TW_OUT TW_FINAL TW_JACK 680\nR_TW_FINAL_LOAD TW_JACK 0 100k",1)
base=base.replace("R_B_FINAL_LOAD BASS_FINAL 0 100k",
                  "R_B_OUT BASS_FINAL BASS_JACK 680\nR_B_FINAL_LOAD BASS_JACK 0 100k",1)
if "TW_JACK" not in base or "BASS_JACK" not in base:
    raise SystemExit("FAIL: unable to insert output isolators and jack loads")
lines=[]
instances=[]
for line in base.splitlines():
    s=line.strip()
    if s.upper().startswith("X_") and "TLE2074_TI_L2" in s.upper():
        tok=s.split()
        if len(tok)<7: raise SystemExit(f"FAIL: bad op-amp instance: {line}")
        name=tok[0][2:]; outnode=tok[5]; opnode=outnode+"_LOOP_OP"
        tok[5]=opnode
        lines.append(" ".join(tok))
        lines.append(f"VTEST_{name} {opnode} {outnode} DC 0 AC 0")
        instances.append((name,outnode,opnode))
    else:
        lines.append(line)
targets={"TW_LP":("TW_FINAL","TW_JACK"),"B_LP":("BASS_FINAL","BASS_JACK")}
if len(instances)!=20: raise SystemExit(f"FAIL: expected 20 channels, got {len(instances)}")
OUT.mkdir(parents=True,exist_ok=True)
for target in ("TW_LP","B_LP"):
    name=next(x for x in instances if x[0]==target)
    outnode,opnode=name[1],name[2]
    jack=targets[target][1]
    for cap,tag in ((100e-12,"100p"),(470e-12,"470p"),(1e-9,"1n")):
        deck="\n".join(lines)
        deck=deck.replace(f"VTEST_{target} {opnode} {outnode} DC 0 AC 0",
                          f"VTEST_{target} {opnode} {outnode} DC 0 AC 1",1)
        deck=deck.replace("* ================================================================\n* CAB-F1",
            f"C_EXT_{target} {jack} 0 {cap:.9g}\n\n* ================================================================\n* CAB-F1",1)
        deck+=f"""
.control
set noaskquit
op
ac dec 200 1 100Meg
let loopgain = v({opnode})/(1-v({opnode}))
set wr_singlescale
set wr_vecnames
wrdata artifacts/cab-fender-loaded-loopgain/{target}_{tag}.dat real(loopgain) imag(loopgain)
.endc

.end
"""
        (OUT/f"loaded_{target}_{tag}.cir").write_text(deck,encoding="utf-8")
print("Generated 6 loaded loop-gain cases: final outputs, 680 ohm isolators, 100 pF/470 pF/1 nF.")
