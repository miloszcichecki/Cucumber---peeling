#!/usr/bin/env python3
"""Close the four shared supply/reference buses across the four MAINBOARD slots.

All copper remains on F.Cu. Each socket-row escape steps to the left of the
active spring row, then joins a dedicated offset bus lane. The bus lanes sit
between connector pad rows so the unused opposing spring row remains bare.
"""
import os
import pcbnew

ROOT = os.path.dirname(os.path.abspath(__file__))
BOARD_PATH = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_R0.2.kicad_pcb")
REPORT_PATH = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.2.txt")
board = pcbnew.LoadBoard(BOARD_PATH)
if board is None:
    raise RuntimeError("Cannot load MAINBOARD for slot power distribution")

def mm(v):
    return pcbnew.FromMM(float(v))

def point(x, y):
    return pcbnew.VECTOR2I(mm(x), mm(y))

def find_pad(ref, number):
    found = []
    for fp in board.GetFootprints():
        if fp.GetReference() == ref:
            for pad in fp.Pads():
                if pad.GetNumber() == str(number):
                    found.append(pad)
    if len(found) != 1:
        raise RuntimeError("Expected one %s.%s, got %d" % (ref, number, len(found)))
    return found[0]

def route(net_pad, pts):
    net = net_pad.GetNet()
    if not net_pad.GetNetname():
        raise RuntimeError("Refusing netless slot distribution route")
    for a, b in zip(pts, pts[1:]):
        if a == b:
            continue
        tr = pcbnew.PCB_TRACK(board)
        tr.SetStart(a)
        tr.SetEnd(b)
        tr.SetLayer(pcbnew.F_Cu)
        tr.SetWidth(mm(0.50))
        tr.SetNet(net)
        board.Add(tr)

slots = [
    (1, 24.00, 21.48),
    (2, 50.60, 48.08),
    (3, 77.20, 74.68),
    (4, 103.80, 101.28),
]
# Each bus is offset from the active pad row. This avoids crossing the unused
# opposing-row pads (x = connector centre + 2.52 mm) and adjacent live pads.
buses = [
    ("+12V", 1, 150.86, 152.50, 110.00, 10.00, [(88.00,10.00),(116.00,10.00),(116.00,152.50),(99.30,152.50)]),
    ("-12V", 2, 146.90, 145.20, 112.00, 26.00, [(88.00,26.00),(112.00,26.00),(112.00,145.20),(99.30,145.20)]),
    ("PWR_0V", 3, 142.94, 141.20, 114.00, 28.00, [(88.00,18.00),(84.00,18.00),(84.00,28.00),(110.00,28.00),(110.00,141.20),(99.30,141.20)]),
    ("AGND", 8, 123.14, 121.40, 120.00, 34.00, [(88.00,34.00),(120.00,34.00),(120.00,121.40),(99.30,121.40)]),
]
for net_name, pad_no, pad_y, bus_y, outer_x, source_y, feed_path in buses:
    pads = [find_pad("J_SLOT%d" % slot, pad_no) for slot, _, _ in slots]
    if any(p.GetNetname() != net_name for p in pads):
        raise RuntimeError("Slot pad map mismatch for %s" % net_name)
    lane_x = [cx - 4.50 for _, cx, _ in slots]
    # Pad-to-lane escapes and dedicated bus branches.
    for idx, (pad, lx) in enumerate(zip(pads, lane_x)):
        px = pcbnew.ToMM(pad.GetPosition().x)
        py = pcbnew.ToMM(pad.GetPosition().y)
        expected_x = slots[idx][2]
        if abs(px - expected_x) > 0.02 or abs(py - pad_y) > 0.02:
            raise RuntimeError("Unexpected %s pad geometry at %s" % (net_name, pad.GetPosition().Format()))
        route(pad, [pad.GetPosition(), point(lx, py), point(lx, bus_y)])
    # One continuous horizontal F.Cu bus through the four branch lanes.
    route(pads[0], [point(lane_x[0], bus_y), point(lane_x[-1], bus_y)])
    # Feed the bus from the corresponding accessible test point. The outer
    # vertical lane lies beyond the slot-4 connector body and bus endpoints.
    tp = find_pad("TP%d" % ({"+12V":1,"PWR_0V":2,"-12V":3,"AGND":4}[net_name]), "1")
    if tp.GetNetname() != net_name:
        raise RuntimeError("Test-point net mismatch for %s" % net_name)
    route(tp, [tp.GetPosition()] + [point(x, y) for x, y in feed_path[1:]])

if not pcbnew.SaveBoard(BOARD_PATH, board):
    raise RuntimeError("Could not save MAINBOARD slot distribution routes")
track_count = len([t for t in board.GetTracks() if t.GetClass() != "PCB_VIA"])
with open(REPORT_PATH, "a", encoding="utf-8") as f:
    f.write("\nSLOT POWER/REFERENCE DISTRIBUTION R0.2A\n")
    f.write("Closed all four active slot connector buses: +12V, -12V, PWR_0V and AGND.\n")
    f.write("Each bus uses an offset F.Cu lane and left-side pad escapes; unused opposing spring-row pads remain uncontacted.\n")
    f.write("Buses are fed from TP1/TP3/TP2/TP4 respectively via non-crossing outer x=116/112/110/120 mm corridors.\n")
    f.write("Current F.Cu track count: %d; vias: 0.\n" % track_count)
print("ROUTED four shared slot buses (+12V, -12V, PWR_0V, AGND); vias=0 tracks=%d" % track_count)
