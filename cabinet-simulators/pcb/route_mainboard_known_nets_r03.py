#!/usr/bin/env python3
"""Add only the two local feedback networks needed by the MAINBOARD R0.3 analog stages.

All signal, supply and reference distribution beyond these local loops is left
to the F.Cu-only autorouter. No hand-drawn long routes or jumper wires are used.
"""
import os
import pcbnew

ROOT = os.path.dirname(os.path.abspath(__file__))
BOARD = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_R0.3.kicad_pcb")
REPORT = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.3.txt")
board = pcbnew.LoadBoard(BOARD)
if board is None:
    raise RuntimeError("Cannot load MAINBOARD R0.3")

def mm(value):
    return pcbnew.FromMM(float(value))

def pad(ref, number):
    found = [
        p for fp in board.GetFootprints() if fp.GetReference() == ref
        for p in fp.Pads() if p.GetNumber() == str(number)
    ]
    if len(found) != 1:
        raise RuntimeError("Expected exactly one %s.%s, got %d" %
                           (ref, number, len(found)))
    return found[0]

def route(a, b, points, width=0.45):
    if a.GetNetname() != b.GetNetname():
        raise RuntimeError("Net mismatch %s.%s=%s -> %s.%s=%s" % (
            a.GetParent().GetReference(), a.GetNumber(), a.GetNetname(),
            b.GetParent().GetReference(), b.GetNumber(), b.GetNetname()))
    for start, end in zip(points, points[1:]):
        if start == end:
            continue
        track = pcbnew.PCB_TRACK(board)
        track.SetStart(start)
        track.SetEnd(end)
        track.SetLayer(pcbnew.F_Cu)
        track.SetWidth(mm(width))
        track.SetNet(a.GetNet())
        board.Add(track)

# U6 TLE2071AIP unity-follower feedback loop. Route below the DIP body so
# the +12V pin 7 approach and the J_MODE switch nets remain unobstructed.
u6_minus = pad("U6", 2)
u6_out = pad("U6", 6)
if u6_minus.GetNetname() != "INST_OUT" or u6_out.GetNetname() != "INST_OUT":
    raise RuntimeError("U6 feedback pads must both be INST_OUT")
x_left = min(pcbnew.ToMM(u6_minus.GetPosition().x),
             pcbnew.ToMM(u6_out.GetPosition().x)) - 3.0
x_right = max(pcbnew.ToMM(u6_minus.GetPosition().x),
              pcbnew.ToMM(u6_out.GetPosition().x)) + 3.0
y_bottom = max(pcbnew.ToMM(u6_minus.GetPosition().y),
               pcbnew.ToMM(u6_out.GetPosition().y)) + 4.0
route(u6_minus, u6_out, [
    u6_minus.GetPosition(),
    pcbnew.VECTOR2I(mm(x_left), u6_minus.GetPosition().y),
    pcbnew.VECTOR2I(mm(x_left), mm(y_bottom)),
    pcbnew.VECTOR2I(mm(x_right), mm(y_bottom)),
    pcbnew.VECTOR2I(mm(x_right), u6_out.GetPosition().y),
    u6_out.GetPosition(),
])

# INA2134 channel A/B SENSE pins tie locally to their respective outputs.
route(pad("U7", 12), pad("U7", 13), [
    pad("U7", 12).GetPosition(), pad("U7", 13).GetPosition()
])
route(pad("U7", 10), pad("U7", 9), [
    pad("U7", 10).GetPosition(), pad("U7", 9).GetPosition()
])

if not pcbnew.SaveBoard(BOARD, board):
    raise RuntimeError("Could not save MAINBOARD R0.3 local feedback routes")
tracks = [t for t in board.GetTracks() if t.GetClass() != "PCB_VIA"]
vias = [t for t in board.GetTracks() if t.GetClass() == "PCB_VIA"]
if vias:
    raise RuntimeError("Unexpected via in local feedback routes")
with open(REPORT, "a", encoding="utf-8") as report:
    report.write("\nMAINBOARD R0.3 local analog feedback links: U6 unity-follower feedback; U7 channel A/B SENSE feedback.\n")
    report.write("All remaining signal, power and reference distribution is reserved for the F.Cu-only autorouter.\n")
    report.write("No wire jumpers, dummy parts or route-anchor testpoints. Tracks=%d; vias=0.\n" % len(tracks))
print("MAINBOARD_R0.3_LOCAL_FEEDBACK tracks=%d vias=0" % len(tracks))
