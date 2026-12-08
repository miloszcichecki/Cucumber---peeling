#!/usr/bin/env python3
import csv, os
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(ROOT,"CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv"),newline="",encoding="utf-8") as f:
    rows=list(csv.DictReader(f))
board=pcbnew.LoadBoard(os.path.join(ROOT,"CAB_CARD_50x200_PLACEMENT_CANDIDATE_R0.1.kicad_pcb"))
assert len(rows)==112
byref={r["Ref"]:r for r in rows}
fps={fp.GetReference():fp for fp in board.GetFootprints()}
assert set(fps)==set(byref),(len(fps),len(byref))
edge=board.GetBoardEdgesBoundingBox()
assert abs(pcbnew.ToMM(edge.GetWidth())-50.0)<0.02
assert abs(pcbnew.ToMM(edge.GetHeight())-200.0)<0.02
assert len(list(board.GetTracks()))==0
assert len(list(board.Zones()))==0
for ref,fp in fps.items():
    expected={}
    for pair in byref[ref]["PinNetMap"].split(";"):
        if "=" not in pair: continue
        pin,net=pair.split("=",1)
        if "-" in pin:
            lo,hi=map(int,pin.split("-"))
            for n in range(lo,hi+1): expected[str(n)]=net
        else: expected[pin]=net
    for pad in fp.Pads():
        net=expected.get(pad.GetNumber())
        if net and net!="NC": assert pad.GetNetname()==net,(ref,pad.GetNumber(),pad.GetNetname(),net)
        assert pad.GetLayerSet().Contains(pcbnew.F_Cu),(ref,pad.GetNumber(),"missing F.Cu")
        assert not pad.GetLayerSet().Contains(pcbnew.B_Cu),(ref,pad.GetNumber(),"B.Cu pad copper")
j=fps["J1"]
pads=sorted(j.Pads(),key=lambda p:int(p.GetNumber()))
assert len(pads)==8
ys=[pcbnew.ToMM(p.GetPosition().y) for p in pads]
xs=[pcbnew.ToMM(p.GetPosition().x) for p in pads]
assert max(xs)-min(xs)<0.02
assert abs(sum(xs)/len(xs)-2.75)<0.05
assert all(abs((ys[i+1]-ys[i])-3.96)<0.03 for i in range(7))
assert abs(sum(ys)/len(ys)-100.0)<0.05
print("PASS: 112 physical-manifest references placed once.")
print("PASS: exact 50 x 200 mm board outline; all pad-net assignments retained.")
print("PASS: eight J1 fingers on X=2.75 mm centreline, 3.96 mm pitch, centred at Y=100 mm.")
print("PASS: F.Cu-only pads; zero tracks, vias and copper zones.")
print("LIMIT: no routed-copper DRC, exact connector fit or full 3D assembly pass claimed.")
