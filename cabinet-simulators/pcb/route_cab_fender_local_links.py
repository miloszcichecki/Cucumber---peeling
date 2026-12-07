#!/usr/bin/env python3
"""Route three verified adjacent same-net THT DIP14 pad pairs on F.Cu only."""
import os
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
BOARD_PATH=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_R0.1.kicad_pcb")
board=pcbnew.LoadBoard(BOARD_PATH)

if len(list(board.GetTracks())):
    raise RuntimeError("Refusing to overwrite an already-routed CAB-FENDER card")

def find_pad(ref, number):
    found=[]
    for fp in board.GetFootprints():
        if fp.GetReference()==ref:
            for pad in fp.Pads():
                if pad.GetNumber()==str(number):
                    found.append(pad)
    if len(found)!=1:
        raise RuntimeError(f"Expected one {ref}.{number}, got {len(found)}")
    return found[0]

pairs=[("U1","1","U1","2","TW_BUF"),
       ("U3","8","U3","9","BASS_LF_BUF"),
       ("U4","1","U4","2","BASS_OUT")]

for ra,na,rb,nb,label in pairs:
    a=find_pad(ra,na); b=find_pad(rb,nb)
    if a.GetNetname()!=b.GetNetname():
        raise RuntimeError(f"{label}: net mismatch {a.GetNetname()} vs {b.GetNetname()}")
    if a.GetNetname()!=label:
        raise RuntimeError(f"{ra}.{na}-{rb}.{nb}: expected {label}, got {a.GetNetname()}")
    tr=pcbnew.PCB_TRACK(board)
    tr.SetStart(a.GetPosition())
    tr.SetEnd(b.GetPosition())
    tr.SetLayer(pcbnew.F_Cu)
    tr.SetWidth(pcbnew.FromMM(0.50))
    tr.SetNet(a.GetNet())
    board.Add(tr)

pcbnew.SaveBoard(BOARD_PATH,board)
report=os.path.join(ROOT,"CAB_FENDER_CARD_R07_PLACEMENT_REPORT_R0.1.txt")
with open(report,"r",encoding="utf-8") as f:
    text=f.read()
text=text.replace("F.Cu tracks: 0; vias: 0.", "F.Cu tracks: 3; vias: 0.")
text=text.replace("Tracks: 0. This is placement + assigned pad-net data only, not a routed PCB.",
                  "Tracks: 3. Three verified local F.Cu links; all other nets remain unrouted.")
with open(report,"w",encoding="utf-8") as f:
    f.write(text)
with open(report,"a",encoding="utf-8") as f:
    f.write("\nLOCAL ROUTING R0.1A — three direct adjacent same-net DIP14 links\n")
    f.write("U1.1-U1.2 TW_BUF: 2.54 mm F.Cu link.\n")
    f.write("U3.8-U3.9 BASS_LF_BUF: 2.54 mm F.Cu link.\n")
    f.write("U4.1-U4.2 BASS_OUT: 2.54 mm F.Cu link.\n")
    f.write("F.Cu only, 0.50 mm width, no vias. All remaining signal, power and AGND nets remain open.\n")
print("ROUTED 3 verified local CAB-FENDER F.Cu links; 0 vias")
