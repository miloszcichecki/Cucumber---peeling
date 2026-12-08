#!/usr/bin/env python3
"""Add local MAINBOARD R0.2 feedback, input and ground links; no dummy anchors."""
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
    if a.GetNetname()!=z.GetNetname(): raise RuntimeError("Net mismatch %s.%s=%s -> %s.%s=%s"%(
        a.GetParent().GetReference(),a.GetNumber(),a.GetNetname(),z.GetParent().GetReference(),z.GetNumber(),z.GetNetname()))
    points=points or [a.GetPosition(),z.GetPosition()]
    for p,q in zip(points,points[1:]):
        if p==q: continue
        t=pcbnew.PCB_TRACK(b); t.SetStart(p); t.SetEnd(q); t.SetLayer(pcbnew.F_Cu); t.SetWidth(mm(width)); t.SetNet(a.GetNet()); b.Add(t)
def route_to_point(a,points,width=0.45):
    if not a.GetNetname(): raise RuntimeError("Cannot route from unnetted pad")
    pts=[a.GetPosition()]+points
    for p,q in zip(pts,pts[1:]):
        if p==q: continue
        t=pcbnew.PCB_TRACK(b); t.SetStart(p); t.SetEnd(q); t.SetLayer(pcbnew.F_Cu); t.SetWidth(mm(width)); t.SetNet(a.GetNet()); b.Add(t)
# U6 TLE2071AIP unity follower feedback loop, routed around the DIP body.
a=pad("U6",2); z=pad("U6",6)
if a.GetNetname()!="INST_OUT": raise RuntimeError("U6 feedback net must be INST_OUT")
xl=min(pcbnew.ToMM(a.GetPosition().x),pcbnew.ToMM(z.GetPosition().x))-3
xr=max(pcbnew.ToMM(a.GetPosition().x),pcbnew.ToMM(z.GetPosition().x))+3
yt=min(pcbnew.ToMM(a.GetPosition().y),pcbnew.ToMM(z.GetPosition().y))-4
route(a,z,[a.GetPosition(),pt(xl,pcbnew.ToMM(a.GetPosition().y)),pt(xl,yt),pt(xr,yt),
           pt(xr,pcbnew.ToMM(z.GetPosition().y)),z.GetPosition()])
# INA2134 channel A and B SENSE pins each tie to their own output.
route(pad("U7",12),pad("U7",13))
route(pad("U7",10),pad("U7",9))
# Differential line-pad output to INA2134 pins. Enter pins 2 and 3 from the
# left, avoiding the unused pin 1 and keeping the cold trace off the pad.
route(pad("R8",2),pad("U7",2),[
    pad("R8",2).GetPosition(),pt(80,96),pt(80,99.92),pad("U7",2).GetPosition()])
route(pad("R8",1),pad("U7",3),[
    pad("R8",1).GetPosition(),pt(68,96),pt(68,102.46),pad("U7",3).GetPosition()])
# LINE_OUT from receiver channel A to the external instrument/line selector.
route(pad("U7",13),pad("J_MODE",3))
# CAB_SELECTED selector common to MIC-card input test point.
route(pad("J_SEL",9),pad("TP6",1))
# U7 channel-B reference pin 8 is tied directly into the AGND bus lane.
# Slot distribution later adds the horizontal bus at y=121.40 mm.
route_to_point(pad("U7",8),[pt(91.815,121.40)])
# Local rail bypasses. U6 +12V bypass C1 is a short direct THT wire link
# to avoid crossing the U6 feedback loop.
route(pad("U6",4),pad("C2",2))
route(pad("U7",11),pad("C7",1))
route(pad("U7",4),pad("C8",2))
if not pcbnew.SaveBoard(BOARD,b): raise RuntimeError("Could not save MAINBOARD R0.2 local routes")
tracks=len([t for t in b.GetTracks() if t.GetClass()!="PCB_VIA"])
if any(t.GetClass()=="PCB_VIA" for t in b.GetTracks()): raise RuntimeError("Unexpected via in local routes")
with open(REPORT,"a",encoding="utf-8") as f:
    f.write("\nMAINBOARD R0.2 local routes: U6 feedback; U7 SENSE feedback; symmetric LINE_COLD/HOT into U7; LINE_OUT to J_MODE.3; J_SEL.9 to TP6.1; U7.8 AGND reference directly to the AGND bus lane.\n")
    f.write("U6 pin7 to C1.1 remains a deliberate direct THT wire-link proposal; PWR_0V returns routed by Freerouting.\n")
    f.write("No dummy anchor/testpoint parts added. Tracks=%d; vias=0.\n"%tracks)
print("MAINBOARD_R0.2_LOCAL_LINKS tracks=%d vias=0"%tracks)
