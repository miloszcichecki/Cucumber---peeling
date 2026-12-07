#!/usr/bin/env python3
"""Add only the verified local TLE2071AIP unity-follower feedback link.
No slot/805 connector copper is routed: its physical contact map is still open.
The existing MAINBOARD placement is preserved without moving footprints.
"""
import os
import pcbnew

ROOT=os.path.dirname(os.path.abspath(__file__))
BOARD_PATH=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_R0.1.kicad_pcb")
board=pcbnew.LoadBoard(BOARD_PATH)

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

p2=find_pad("U6","2")
p6=find_pad("U6","6")
if p2.GetNetname()!="BUFFER_OUT" or p6.GetNetname()!="BUFFER_OUT":
    raise RuntimeError("U6 feedback pads are not both on BUFFER_OUT")
if len(list(board.GetTracks())):
    raise RuntimeError("Refusing to overwrite an already-routed MAINBOARD")

# Coordinates are a deliberate dog-leg outside the DIP-8 body and pad rows.
# The path remains on F.Cu; it does not cross the package or use a via.
waypoints=[
    p2.GetPosition(),
    pcbnew.VECTOR2I(pcbnew.FromMM(6.20),pcbnew.FromMM(68.73)),
    pcbnew.VECTOR2I(pcbnew.FromMM(6.20),pcbnew.FromMM(77.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(17.80),pcbnew.FromMM(77.00)),
    pcbnew.VECTOR2I(pcbnew.FromMM(17.80),pcbnew.FromMM(71.27)),
    p6.GetPosition(),
]
for a,b in zip(waypoints,waypoints[1:]):
    tr=pcbnew.PCB_TRACK(board)
    tr.SetStart(a)
    tr.SetEnd(b)
    tr.SetLayer(pcbnew.F_Cu)
    tr.SetWidth(pcbnew.FromMM(0.50))
    tr.SetNet(p2.GetNet())
    board.Add(tr)

pcbnew.SaveBoard(BOARD_PATH,board)
report=os.path.join(ROOT,"MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.1.txt")
with open(report,"a",encoding="utf-8") as f:
    f.write("\nPARTIAL ROUTING R0.1A — verified local connection only\n")
    f.write("U6.2 (inverting input) to U6.6 (output): BUFFER_OUT unity-follower feedback.\n")
    f.write("F.Cu only, 0.50 mm track, five straight segments, no vias, no footprint movement.\n")
    f.write("All 805 slot contacts, selector harness throws, rails and external I/O remain unrouted.\n")
    f.write("This is an engineering routing increment, NOT a fabrication release.\n")
print("ROUTED U6.2-U6.6 BUFFER_OUT feedback: 5 F.Cu segments, 0 vias")
