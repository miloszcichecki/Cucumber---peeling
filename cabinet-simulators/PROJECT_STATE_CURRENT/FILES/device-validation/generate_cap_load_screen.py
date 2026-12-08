#!/usr/bin/env python3
"""Generate capacitive-load AC screening decks from the canonical TI R0.3 production cascade."""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/"cabinet-simulators/device-validation/CAB_FENDER_FULL_CASCADE_TLE2074_TI_R0.4.cir"
OUT=ROOT/"artifacts/cab-fender-cap-load"
loads=(100e-12,470e-12,1e-9,2.2e-9,4.7e-9)
tags=("100p","470p","1n","2n2","4n7")
text=SOURCE.read_text(encoding="utf-8")
text=re.sub(r"(?is)\.control.*?\.endc\s*\.end\s*$", "", text)
if "R_TW_OUT TW_FINAL TW_JACK 680" not in text or "R_B_OUT BASS_FINAL BASS_JACK 680" not in text:
    raise SystemExit("FAIL: canonical R0.3 output isolators are missing")
OUT.mkdir(parents=True,exist_ok=True)
for cap,tag in zip(loads,tags):
    deck=text.replace("* ================================================================\n* CAB-F1",
        f"C_TW_EXT TW_JACK 0 {cap:.9g}\nC_BASS_EXT BASS_JACK 0 {cap:.9g}\n\n* ================================================================\n* CAB-F1",1)
    deck += """
.control
set noaskquit
op
print i(VCCP) i(VCCN)
ac dec 200 10 100Meg
meas ac TW_100K FIND vm(TW_JACK) AT=100k
meas ac TW_HF_MAX MAX vm(TW_JACK) FROM=100k TO=100Meg
meas ac BASS_100K FIND vm(BASS_JACK) AT=100k
meas ac BASS_HF_MAX MAX vm(BASS_JACK) FROM=100k TO=100Meg
.endc

.end
"""
    (OUT/f"capload_{tag}.cir").write_text(deck,encoding="utf-8")
print("Generated 680-ohm production output-load cases: "+", ".join(tags))
