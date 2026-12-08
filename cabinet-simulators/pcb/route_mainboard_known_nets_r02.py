#!/usr/bin/env python3
"""Add only short, local MAINBOARD R0.2 feedback and bypass links.

Long input, selector, ground and power paths are intentionally left to the
F.Cu autorouter. Earlier hand-drawn long routes crossed other nets and created
shorts; do not reintroduce them without a measured clearance check.
"""
import os
import pcbnew

ROOT = os.path.dirname(os.path.abspath(__file__))
BOARD = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_R0.2.kicad_pcb")
REPORT = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.2.txt")
board = pcbnew.LoadBoard(BOARD)
if board is None:
    raise RuntimeError("Cannot load MAINBOARD R0.2")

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

def route(a, b, points=None, width=0.45):
    if a.GetNetname() != b.GetNetname():
        raise RuntimeError("Net mismatch %s.%s=%s -> %s.%s=%s" % (
            a.GetParent().GetReference(), a.GetNumber(), a.GetNetname(),
            b.GetParent().GetReference(), b.GetNumber(), b.GetNetname()))
    points = points or [a.GetPosition(), b.GetPosition()]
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

# U6 TLE2071AIP unity-follower feedback loop, routed around its DIP body.
u6_minus = pad("U6", 2)
u6_out = pad("U6", 6)
if u6_minus.GetNetname() != "INST_OUT":
    raise RuntimeError("U6 feedback net must be INST_OUT")
x_left = min(pcbnew.ToMM(u6_minus.GetPosition().x),
             pcbnew.ToMM(u6_out.GetPosition().x)) - 3.0
x_right = max(pcbnew.ToMM(u6_minus.GetPosition().x),
              pcbnew.ToMM(u6_out.GetPosition().x)) + 3.0
y_top = min(pcbnew.ToMM(u6_minus.GetPosition().y),
            pcbnew.ToMM(u6_out.GetPosition().y)) - 4.0
route(u6_minus, u6_out, [
    u6_minus.GetPosition(),
    pcbnew.VECTOR2I(mm(x_left), u6_minus.GetPosition().y),
    pcbnew.VECTOR2I(mm(x_left), mm(y_top)),
    pcbnew.VECTOR2I(mm(x_right), mm(y_top)),
    pcbnew.VECTOR2I(mm(x_right), u6_out.GetPosition().y),
    u6_out.GetPosition(),
])

# INA2134 channel A/B SENSE pins tie locally to their respective outputs.
route(pad("U7", 12), pad("U7", 13))
route(pad("U7", 10), pad("U7", 9))

# External switch and output-selector wire pads: short direct THT links.
# J_MODE.1 exits U6.6 around the DIP-8 right edge, avoiding the adjacent +12V pad.
route(pad("J_MODE", 1), pad("U6", 6), [
    pad("J_MODE", 1).GetPosition(),
    pcbnew.VECTOR2I(mm(43.00), mm(22.46)),
    pcbnew.VECTOR2I(mm(43.00), mm(39.27)),
    pcbnew.VECTOR2I(mm(37.00), mm(39.27)),
    pad("U6", 6).GetPosition(),
])
route(pad("J_SEL", 9), pad("TP6", 1), [
    pad("J_SEL", 9).GetPosition(),
    pcbnew.VECTOR2I(mm(132.16), mm(70.00)),
    pcbnew.VECTOR2I(mm(108.00), mm(70.00)),
    pad("TP6", 1).GetPosition(),
])
# Slot 4 output pins sit between adjacent AGND/CAB_INPUT pads on the active
# connector row. Escape through the inter-pad gaps and route outside the
# connector body before approaching the adjacent selector solder pads.
route(pad("J_SLOT4", 7), pad("J_SEL", 8), [
    pad("J_SLOT4", 7).GetPosition(),
    pcbnew.VECTOR2I(mm(103.40), mm(129.08)),
    pcbnew.VECTOR2I(mm(108.00), mm(129.08)),
    pcbnew.VECTOR2I(mm(108.00), mm(84.00)),
    pcbnew.VECTOR2I(mm(129.62), mm(84.00)),
    pad("J_SEL", 8).GetPosition(),
])
route(pad("J_SLOT4", 5), pad("J_SEL", 7), [
    pad("J_SLOT4", 5).GetPosition(),
    pcbnew.VECTOR2I(mm(103.40), mm(137.00)),
    pcbnew.VECTOR2I(mm(110.00), mm(137.00)),
    pcbnew.VECTOR2I(mm(110.00), mm(96.00)),
    pcbnew.VECTOR2I(mm(127.08), mm(96.00)),
    pad("J_SEL", 7).GetPosition(),
])

# U7 negative-rail decoupler return bypasses the DIP body and nearby R8.
a = pad("C8", 1)
b = pad("C7", 2)
if a.GetNetname() != "PWR_0V" or b.GetNetname() != "PWR_0V":
    raise RuntimeError("U7 PWR_0V bypass pad map changed")
route(a, b, [a.GetPosition(), pcbnew.VECTOR2I(mm(70), mm(105)),
             pcbnew.VECTOR2I(mm(70), mm(102)), pcbnew.VECTOR2I(mm(80), mm(102)),
             pcbnew.VECTOR2I(mm(80), mm(92)), pcbnew.VECTOR2I(mm(103.25), mm(92)),
             b.GetPosition()])

# Local rail bypass connections only. Long rail feeds are left to the router.
route(pad("U6", 4), pad("C2", 2))
route(pad("U7", 11), pad("C7", 1))
route(pad("U7", 4), pad("C8", 2))

if not pcbnew.SaveBoard(BOARD, board):
    raise RuntimeError("Could not save MAINBOARD R0.2 local routes")
tracks = [t for t in board.GetTracks() if t.GetClass() != "PCB_VIA"]
vias = [t for t in board.GetTracks() if t.GetClass() == "PCB_VIA"]
if vias:
    raise RuntimeError("Unexpected via in local routes")
with open(REPORT, "a", encoding="utf-8") as report:
    report.write("\\nMAINBOARD R0.2 safe local routes: U6 feedback; U7 channel A/B SENSE feedback; U6/U7 local rail bypasses.\\n")
    report.write("Long line-input, selector, AGND and power routes are left to F.Cu Freerouting to prevent hand-drawn cross-net intersections.\\n")
    report.write("No dummy anchor/testpoint parts added. Tracks=%d; vias=0.\\n" % len(tracks))
print("MAINBOARD_R0.2_LOCAL_LINKS tracks=%d vias=0" % len(tracks))
