#!/usr/bin/env python3
"""Generate one Middlebrook-style loop-gain deck per TLE2074 stage in the full cascade."""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/"cabinet-simulators/device-validation/CAB_FENDER_FULL_CASCADE_TLE2074_TI_R0.2.cir"
OUT=ROOT/"artifacts/cab-fender-loopgain"
text=SOURCE.read_text(encoding="utf-8")
text=re.sub(r"(?is)\.control.*?\.endc\s*\.end\s*$","",text)
text=text.replace("V_TWIN IN_TWIN 0 AC 1","V_TWIN IN_TWIN 0 AC 0")
text=text.replace("V_BASS IN_BASS 0 AC 1","V_BASS IN_BASS 0 AC 0")
if "V_TWIN IN_TWIN 0 AC 0" not in text or "V_BASS IN_BASS 0 AC 0" not in text:
    raise SystemExit("FAIL: unable to zero the normal signal sources")

lines=text.splitlines()
instances=[]
for i,line in enumerate(lines):
    s=line.strip()
    if not s.upper().startswith("X_") or "TLE2074_TI_L2" not in s.upper():
        continue
    tok=s.split()
    if len(tok)<7:
        raise SystemExit(f"FAIL: unexpected op-amp instance syntax: {line}")
    name=tok[0][2:]
    outnode=tok[5]
    opnode=outnode+"_LOOP_OP"
    tok[5]=opnode
    lines[i]=" ".join(tok)
    lines.insert(i+1,f"VTEST_{name} {opnode} {outnode} DC 0 AC 0")
    instances.append((name,outnode,opnode))
    # Account for the inserted line when continuing the scan.
    lines.pop(i+1)
# Rebuild with an explicit pass to keep line order stable.
base=SOURCE.read_text(encoding="utf-8")
base=re.sub(r"(?is)\.control.*?\.endc\s*\.end\s*$","",base)
base=base.replace("V_TWIN IN_TWIN 0 AC 1","V_TWIN IN_TWIN 0 AC 0")
base=base.replace("V_BASS IN_BASS 0 AC 1","V_BASS IN_BASS 0 AC 0")
out_lines=[]
instances=[]
for line in base.splitlines():
    s=line.strip()
    if s.upper().startswith("X_") and "TLE2074_TI_L2" in s.upper():
        tok=s.split()
        if len(tok)<7:
            raise SystemExit(f"FAIL: unexpected op-amp instance syntax: {line}")
        name=tok[0][2:]
        outnode=tok[5]
        opnode=outnode+"_LOOP_OP"
        tok[5]=opnode
        out_lines.append(" ".join(tok))
        out_lines.append(f"VTEST_{name} {opnode} {outnode} DC 0 AC 0")
        instances.append((name,outnode,opnode))
    else:
        out_lines.append(line)
if len(instances)!=20:
    raise SystemExit(f"FAIL: expected 20 TLE2074 channels, found {len(instances)}")
OUT.mkdir(parents=True,exist_ok=True)
for target,(name,outnode,opnode) in enumerate(instances):
    deck="\n".join(out_lines)
    deck=deck.replace(f"VTEST_{name} {opnode} {outnode} DC 0 AC 0",
                      f"VTEST_{name} {opnode} {outnode} DC 0 AC 1",1)
    deck+=f"""
.control
set noaskquit
op
ac dec 200 1 100Meg
let loopgain = v({opnode})/(1-v({opnode}))
set wr_singlescale
set wr_vecnames
wrdata artifacts/cab-fender-loopgain/{name}.dat real(loopgain) imag(loopgain)
.endc

.end
"""
    (OUT/f"loop_{name}.cir").write_text(deck,encoding="utf-8")
print(f"Generated {len(instances)} isolated loop-injection cases: "+", ".join(x[0] for x in instances))
