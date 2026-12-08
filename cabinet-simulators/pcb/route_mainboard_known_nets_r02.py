#!/usr/bin/env python3
"""Add local MAINBOARD R0.2 feedback and rail-bypass links only; no dummy anchors."""
import os, pcbnew
ROOT=os.path.dirname(os.path.abspath(__file__))
BOARD=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_R0.2.kicad_pcb")
REPORT=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.2.txt")
b=pcbnew.LoadBoard(BOARD)
if b is None: raise RuntimeError("Cannot load MAINBOARD R0.2")
def mm(x): return pcbnew.FromMM(float(x))
def pt(x,y): return pcbnew.VECTOR2I(mm(x),mm(y))
def pad(ref,num):
    a=[p for f in b.GetFootprints() if f.GetReference()==ref for p in f.Pads() if p.GetNumber()==str(num)]
    if len(a)!=1: raise RuntimeError("Expected %s.%s, got %d"%(ref,num,len(a)))
    return a[0]
def route(a,z,points=None,width=0.45):
    if a.GetNetname()!=z.GetNetname(): raise RuntimeError("Net mismatch %s.%s -> %s.%s"%(a.GetParent().GetReference(),a.GetNumber(),z.GetParent().GetReference(),z.GetNumber()))
    points=points or [a.GetPosition(),z.GetPosition()]
    for p,q in zip(points,points[1:]):
        if p==q: continue
        t=pcbnew.PCB_TRACK(b); t.SetStart(p); t.SetEnd(q); t.SetLayer(pcbnew.F_Cu); t.SetWidth(mm(width)); t.SetNet(a.GetNet()); b.Add(t)
# U6 unity-buffer feedback loop routed around the DIP body.
a=pad("U6",2); z=pad("U6",6)
if a.GetNetname()!="INST_OUT": raise RuntimeError("U6 feedback net must be INST_OUT")
xl=min(pcbnew.ToMM(a.GetPosition().x),pcbnew.ToMM(z.GetPosition().x))-3
xr=max(pcbnew.ToMM(a.GetPosition().x),pcbnew.ToMM(z.GetPosition().x))+3
yt=min(pcbnew.ToMM(a.GetPosition().y),pcbnew.ToMM(z.GetPosition().y))-4
route(a,z,[a.GetPosition(),pt(xl,pcbnew.ToMM(a.GetPosition().y)),pt(xl,yt),pt(xr,yt),pt(xr,pcbnew.ToMM(z.GetPosition().y)),z.GetPosition()])
# INA2134 channel A and B SENSE pins each tie to their own output.
route(pad("U7",12),pad("U7",13))
route(pad("U7",10),pad("U7",9))
# Local positive/negative rail bypasses; PWR_0V returns are routed separately.
route(pad("U6",7),pad("C1",1)); route(pad("U6",4),pad("C2",2))
route(pad("U7",11),pad("C7",1)); route(pad("U7",4),pad("C8",2))
if not pcbnew.SaveBoard(BOARD,b): raise RuntimeError("Could not save MAINBOARD R0.2 local routes")
tracks=len([t for t in b.GetTracks() if t.GetClass()!="PCB_VIA"])
if any(t.GetClass()=="PCB_VIA" for t in b.GetTracks()): raise RuntimeError("Unexpected via in local routes")
with open(REPORT,"a",encoding="utf-8") as f:
    f.write("\nMAINBOARD R0.2 local feedback/bypass routes added; no dummy anchor parts.\n")
    f.write("U6 INST_OUT feedback; U7 LINE_OUT and CAB_INPUT SENSE links; local +12V/-12V bypass.\n")
    f.write("PWR_0V bypass returns left for Freerouting; tracks=%d, vias=0.\n"%tracks)
print("MAINBOARD_R0.2_LOCAL_LINKS tracks=%d vias=0"%tracks)
