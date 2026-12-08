#!/usr/bin/env python3
"""Validate MAINBOARD R0.3 shared supply/reference endpoints; do not pre-route buses.

Long +12V, -12V, PWR_0V and AGND distribution is deliberately left to the
single-sided F.Cu autorouter. The previous hand-drawn parallel bus feeds could
cross one another and are therefore not emitted as fixed copper here.
"""
import os
import pcbnew

ROOT = os.path.dirname(os.path.abspath(__file__))
BOARD_PATH = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_R0.3.kicad_pcb")
REPORT_PATH = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_REPORT_R0.3.txt")
board = pcbnew.LoadBoard(BOARD_PATH)
if board is None:
    raise RuntimeError("Cannot load MAINBOARD for slot endpoint validation")

def mm(v):
    return pcbnew.FromMM(float(v))

def find_pad(ref, number):
    found = [
        p for fp in board.GetFootprints() if fp.GetReference() == ref
        for p in fp.Pads() if p.GetNumber() == str(number)
    ]
    if len(found) != 1:
        raise RuntimeError("Expected one %s.%s, got %d" % (ref, number, len(found)))
    return found[0]

slots = [
    (1, 24.00, 21.48),
    (2, 50.60, 48.08),
    (3, 77.20, 74.68),
    (4, 103.80, 101.28),
]
buses = [
    ("+12V", 1, 150.86),
    ("-12V", 2, 146.90),
    ("PWR_0V", 3, 142.94),
    ("AGND", 8, 123.14),
]
test_points = {"+12V": "TP1", "PWR_0V": "TP2", "-12V": "TP3", "AGND": "TP4"}

for net_name, pad_no, expected_y in buses:
    pads = [find_pad("J_SLOT%d" % slot, pad_no) for slot, _, _ in slots]
    if any(p.GetNetname() != net_name for p in pads):
        raise RuntimeError("Slot pad map mismatch for %s" % net_name)
    for idx, (pad, (slot, _, expected_x)) in enumerate(zip(pads, slots)):
        px = pcbnew.ToMM(pad.GetPosition().x)
        py = pcbnew.ToMM(pad.GetPosition().y)
        if abs(px - expected_x) > 0.02 or abs(py - expected_y) > 0.02:
            raise RuntimeError("Unexpected %s pad geometry at J_SLOT%d.%d: %.3f, %.3f" %
                               (net_name, slot, pad_no, px, py))
    tp = find_pad(test_points[net_name], 1)
    if tp.GetNetname() != net_name:
        raise RuntimeError("Test-point net mismatch for %s" % net_name)

# Fresh placement must not contain pre-routed copper. This catches accidental
# reuse of an old board where a previous bus track might remain fixed.
existing_tracks = list(board.GetTracks())
unexpected_tracks = [
    t for t in existing_tracks
    if t.GetNetname() not in ("INST_OUT", "LINE_OUT", "CAB_INPUT")
]
if unexpected_tracks:
    raise RuntimeError("Unexpected pre-router copper on long-route net(s): %s" %
                       sorted(set(t.GetNetname() for t in unexpected_tracks)))

with open(REPORT_PATH, "a", encoding="utf-8") as report:
    report.write("\nSLOT POWER/REFERENCE ENDPOINT VALIDATION R0.3B\n")
    report.write("Verified +12V, -12V, PWR_0V and AGND at all four active slot connectors and their test points.\n")
    report.write("No manual bus copper emitted; complete F.Cu distribution is assigned to Freerouting to avoid fixed-track crossings.\n")
    report.write("AGND remains a distinct net from PWR_0V.\n")
print("VALIDATED four shared slot nets; no fixed bus copper; F.Cu autorouter owns all distribution.")
