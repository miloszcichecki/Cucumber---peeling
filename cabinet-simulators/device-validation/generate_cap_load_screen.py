#!/usr/bin/env python3
"""Generate capacitive-output-load AC screening decks from the canonical TI R0.3 cascade with production output isolation.

The test-only 680-ohm output isolators are placed after the Sallen-Key feedback
nodes. The 100k load and external capacitance are on the jack side, so the
designed filter feedback network is not altered by the test fixture.
"""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[2]
SOURCE=ROOT/"cabinet-simulators/device-validation/CAB_FENDER_FULL_CASCADE_TLE2074_TI_R0.3.cir"
OUT=ROOT/"artifacts/cab-fender-cap-load"
loads=(100e-12,470e-12,1e-9,2.2e-9,4.7e-9)
tags=("100p","470p","1n","2n2","4n7")
text=SOURCE.read_text(encoding="utf-8")
text=re.sub(r"(?is)\.control.*?\.endc\s*\.end\s*$", "", text)
if ".control" in text.lower() or not text.rstrip().endswith("R_B_OUT BASS_FINAL BASS_JACK 680"):
    # The source has not yet been modified; output isolation is added below.
    pass
text=text.replace("R_TW_FINAL_LOAD TW_FINAL 0 100k",
                  "R_TW_OUT TW_FINAL TW_JACK 680\nR_TW_FINAL_LOAD TW_JACK 0 100k",1)
text=text.replace("R_B_FINAL_LOAD BASS_FINAL 0 100k",
                  "R_B_OUT BASS_FINAL BASS_JACK 680\nR_B_FINAL_LOAD BASS_JACK 0 100k",1)
if "TW_JACK" not in text or "BASS_JACK" not in text:
    raise SystemExit("FAIL: output isolation insertion failed")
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
print("Generated 680-ohm-isolated output-load cases: "+", ".join(tags))
