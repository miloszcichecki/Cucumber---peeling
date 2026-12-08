#!/usr/bin/env python3
"""Strict CAB-FENDER fabrication gate: no DRC violations and no unconnected pads."""
import os
import re
import sys

ROOT=os.path.dirname(os.path.abspath(__file__))
path=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_DRC_R0.1.txt")
if not os.path.isfile(path):
    raise SystemExit("FAIL: missing same-run CAB-FENDER DRC report")
with open(path,encoding="utf-8",errors="replace") as f:
    s=f.read()
viol=re.search(r"\*\* Found (\d+) DRC violations \*\*",s)
opens=re.search(r"\*\* Found (\d+) unconnected pads \*\*",s)
if not viol or not opens:
    raise SystemExit("FAIL: DRC report lacks summary counts")
v=int(viol.group(1)); u=int(opens.group(1))
if v:
    raise SystemExit("FAIL: CAB-FENDER has %d KiCad DRC violations (including edge clearances)"%v)
if u:
    raise SystemExit("FAIL: CAB-FENDER has %d unconnected pads"%u)
print("PASS: CAB-FENDER DRC has zero violations and zero unconnected pads.")
