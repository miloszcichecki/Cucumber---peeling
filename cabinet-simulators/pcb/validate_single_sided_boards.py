#!/usr/bin/env python3
"""Enforce the cabinet project's one-sided copper contract on generated KiCad boards."""
import sys
import pcbnew

if len(sys.argv) < 2:
    raise SystemExit("usage: validate_single_sided_boards.py board.kicad_pcb [...]")

failed = False
for filename in sys.argv[1:]:
    board = pcbnew.LoadBoard(filename)
    if board is None:
        print("FAIL: cannot load", filename)
        failed = True
        continue
    issues = []
    settings = board.GetDesignSettings()
    if settings.GetCopperLayerCount() != 1:
        issues.append("board stack has %d copper layers; exactly 1 (F.Cu) is required" % settings.GetCopperLayerCount())
    if settings.IsLayerEnabled(pcbnew.B_Cu):
        issues.append("B.Cu is enabled in the board stack")
    for item in board.GetTracks():
        kind = item.GetClass()
        if kind == "PCB_VIA":
            issues.append("via " + item.GetPosition().Format())
        elif item.GetLayer() != pcbnew.F_Cu:
            issues.append(kind + " on non-F.Cu layer " + str(item.GetLayer()))
    for zone in board.Zones():
        if zone.GetLayer() != pcbnew.F_Cu:
            issues.append("copper zone on non-F.Cu layer " + str(zone.GetLayer()))
    if issues:
        print("FAIL:", filename)
        for issue in issues:
            print("  ", issue)
        failed = True
    else:
        print("PASS:", filename, "contains no vias or non-F.Cu tracks/zones")

if failed:
    raise SystemExit("FAIL: single-sided fabrication contract violated")
print("PASS: all supplied boards comply with F.Cu-only copper routing")
