#!/usr/bin/env python3
"""Generate capacitive-output-load AC screening decks from the canonical TI R0.2 cascade."""
from pathlib import Path
import re, sys

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/"cabinet-simulators/device-validation/CAB_FENDER_FULL_CASCADE_TLE2074_TI_R0.2.cir"
OUT=ROOT/"artifacts/cab-fender-cap-load"
loads=(100e-12,470e-12,1e-9,2.2e-9,4.7e-9)
text=SOURCE.read_text(encoding="utf-8")
text=re.sub(r"(?is)\.control.*?\.endc\s*\.end\s*$", "", text)
if ".control" in text.lower():
    raise SystemExit("FAIL: could not remove original control block")
OUT.mkdir(parents=True,exist_ok=True)
for cap in loads:
    tag={100e-12:"100p",470e-12:"470p",1e-9:"1n",2.2e-9:"2n2",4.7e-9:"4n7"}[cap]
    deck=text.replace("* ================================================================\n* CAB-F1", 
        f"C_TW_EXT { 'TW_FINAL' } 0 {cap:.9g}\nC_BASS_EXT BASS_FINAL 0 {cap:.9g}\n\n* ================================================================\n* CAB-F1",1)
    deck += f"""
.control
set noaskquit
ac dec 200 10 100Meg
meas ac TW_100K FIND vm(TW_FINAL) AT=100k
meas ac TW_HF_MAX MAX vm(TW_FINAL) FROM=100k TO=100Meg
meas ac BASS_100K FIND vm(BASS_FINAL) AT=100k
meas ac BASS_HF_MAX MAX vm(BASS_FINAL) FROM=100k TO=100Meg
.endc

.end
"""
    (OUT/f"capload_{tag}.cir").write_text(deck,encoding="utf-8")
print("Generated capacitive-load cases: "+", ".join(str(x) for x in loads))
