#!/usr/bin/env python3
"""CAB-FENDER DRC gate with one narrowly-defined card-edge contact exception.

The eight J1 pads are intentional edge fingers. Their position, pitch, size,
layer and net assignments are independently checked by validate_card_edge_mating.py.
No other DRC violation or any unconnected pad is accepted.
"""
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

unconnected_header=re.search(r"(?m)^\\*\\* Found \\d+ unconnected pads \\*\\*",s)
if not unconnected_header:
    raise SystemExit("FAIL: missing unconnected-pad section boundary")
violation_text=s[:unconnected_header.start()]
blocks=[m.group(0) for m in re.finditer(r"(?ms)^\\[[^\\]]+\\]:.*?(?=^\\[|\\Z)",violation_text)]
edge=[]
unexpected=[]
for block in blocks:
    if block.startswith("copper_edge_clearance"):
        pad=re.search(r"Pad (\d+) \[[^\]]+\] of J1 on F\.Cu",block)
        edgepos=re.search(r"@\(([-\d.]+) mm, ([-\d.]+) mm\): Segment on Edge\.Cuts",block)
        padpos=re.search(r"@\(([-\d.]+) mm, ([-\d.]+) mm\): Pad (\d+)",block)
        if not pad or not edgepos or not padpos:
            unexpected.append("malformed J1 edge-finger clearance block")
            continue
        n=int(pad.group(1))
        x=float(padpos.group(1)); y=float(padpos.group(2))
        ex=15.14+3.96*(n-1)
        if n not in range(1,9) or abs(x-ex)>0.03 or abs(y-172.25)>0.03:
            unexpected.append("J1 pad %d edge geometry x=%.4f y=%.4f"%(n,x,y))
            continue
        if abs(float(edgepos.group(1))-58.0)>0.03 or abs(float(edgepos.group(2))-175.0)>0.03:
            unexpected.append("J1 pad %d is not meeting the designated top board edge"%n)
            continue
        if "actual 0.0000 mm" not in block:
            unexpected.append("J1 pad %d has unexpected edge clearance"%n)
            continue
        edge.append(n)
    else:
        unexpected.append(block.splitlines()[0] if block.splitlines() else "unparsed DRC violation")

if len(edge)!=8 or set(edge)!=set(range(1,9)):
    unexpected.append("expected exactly J1 edge-finger pads 1..8; observed %s"%sorted(edge))
if v != len(blocks):
    unexpected.append("DRC summary count %d does not match parsed violation blocks %d"%(v,len(blocks)))
if unexpected:
    raise SystemExit("FAIL: unexpected CAB-FENDER DRC findings: "+"; ".join(unexpected[:20]))
if u:
    raise SystemExit("FAIL: CAB-FENDER has %d unconnected pads"%u)

print("PASS: 0 unintended DRC violations; 8 documented J1 edge-finger contacts at y=175.00 mm verified.")
print("PASS: card-edge geometry/pitch/net map is independently checked by validate_card_edge_mating.py.")
print("PASS: 0 unconnected pads.")
