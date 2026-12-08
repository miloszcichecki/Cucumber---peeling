#!/usr/bin/env python3
"""Generate the proposed MAINBOARD insulated-wire schedule from the fresh KiCad DRC."""
import csv
import math
import os
import re
import pcbnew

ROOT = os.path.dirname(os.path.abspath(__file__))
BOARD_PATH = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_R0.2.kicad_pcb")
DRC_PATH = os.path.join(ROOT, "MAINBOARD_4SLOT_PLACEMENT_DRC_R0.2.txt")
CSV_PATH = os.path.join(ROOT, "MAINBOARD_WIRE_JUMPER_SCHEDULE_R0.2.csv")
REPORT_PATH = os.path.join(ROOT, "MAINBOARD_WIRE_JUMPER_SCHEDULE_REPORT_R0.2.txt")

HEADER = [
    "Designator", "Net", "From_Ref", "From_Pad", "From_X_mm", "From_Y_mm",
    "To_Ref", "To_Pad", "To_X_mm", "To_Y_mm", "Straight_Length_mm",
    "Cut_Length_mm", "Wire_Color", "Wire_Spec", "Installation"
]
COLORS = ["Green", "Blue", "Yellow", "Orange", "Violet", "White", "Red", "Black"]
WIRE_SPEC = "30AWG PTFE insulated wire"
INSTALLATION = (
    "Proposed only; direct solder to existing THT pads; insulated above F.Cu; "
    "keep clear of card insertion areas; verify continuity after installation"
)

ITEM = re.compile(
    r"@\(([-+]?\d+(?:\.\d+)?) mm,\s*([-+]?\d+(?:\.\d+)?) mm\):\s*"
    r"PTH pad\s+(\d+)\s+\[([^\]]+)\]\s+of\s+([A-Za-z0-9_]+)"
)
BLOCK = re.compile(
    r"\[unconnected_items\]: Missing connection between items\s*\n"
    r"(.*?)(?=\n\[|\n\*\* Found|\n\*\* End|\Z)",
    re.S
)

def pad_lookup(board):
    lookup = {}
    for fp in board.GetFootprints():
        ref = fp.GetReference()
        for pad in fp.Pads():
            key = (ref, pad.GetNumber())
            if key in lookup:
                raise RuntimeError("Duplicate board pad " + repr(key))
            p = pad.GetPosition()
            lookup[key] = (
                pcbnew.ToMM(p.x), pcbnew.ToMM(p.y), pad.GetNetname()
            )
    return lookup

def main():
    if not os.path.isfile(DRC_PATH):
        raise RuntimeError("Missing fresh MAINBOARD DRC report: " + DRC_PATH)
    if not os.path.isfile(BOARD_PATH):
        raise RuntimeError("Missing MAINBOARD KiCad board: " + BOARD_PATH)
    with open(DRC_PATH, "r", encoding="utf-8", errors="replace") as f:
        drc = f.read()
    board = pcbnew.LoadBoard(BOARD_PATH)
    if board is None:
        raise RuntimeError("Could not load MAINBOARD for pad-coordinate verification")
    pads = pad_lookup(board)

    rows = []
    unresolved = []
    all_blocks = list(BLOCK.finditer(drc))
    for block_index, match in enumerate(all_blocks, 1):
        text = match.group(1)
        items = list(ITEM.finditer(text))
        if len(items) != 2:
            unresolved.append("DRC open pair %d is not exactly two PTH pads: %s" %
                              (block_index, " | ".join(x.strip() for x in text.splitlines() if x.strip())))
            continue
        a, b = items
        ax, ay, ap, anet, aref = a.groups()
        bx, by, bp, bnet, bref = b.groups()
        ax, ay, bx, by = map(float, (ax, ay, bx, by))
        if anet != bnet:
            unresolved.append("Net mismatch in DRC pair %d: %s / %s" % (block_index, anet, bnet))
            continue
        pair_error = False
        for ref, number, x, y, net in (
            (aref, ap, ax, ay, anet), (bref, bp, bx, by, bnet)
        ):
            actual = pads.get((ref, number))
            if actual is None:
                unresolved.append("Pad missing from board: %s.%s" % (ref, number))
                pair_error = True
                continue
            if abs(actual[0] - x) > 0.02 or abs(actual[1] - y) > 0.02 or actual[2] != net:
                unresolved.append(
                    "Pad/DRC mismatch %s.%s: DRC=(%.4f,%.4f,%s), board=(%.4f,%.4f,%s)" %
                    (ref, number, x, y, net, actual[0], actual[1], actual[2])
                )
                pair_error = True
        if pair_error:
            continue
        distance = math.hypot(bx - ax, by - ay)
        rows.append({
            "Designator": "WJ%d" % (len(rows) + 1),
            "Net": anet,
            "From_Ref": aref,
            "From_Pad": ap,
            "From_X_mm": "%.3f" % ax,
            "From_Y_mm": "%.3f" % ay,
            "To_Ref": bref,
            "To_Pad": bp,
            "To_X_mm": "%.3f" % bx,
            "To_Y_mm": "%.3f" % by,
            "Straight_Length_mm": "%.1f" % distance,
            "Cut_Length_mm": str(int(math.ceil(distance + 12.0))),
            "Wire_Color": COLORS[(len(rows)) % len(COLORS)],
            "Wire_Spec": WIRE_SPEC,
            "Installation": INSTALLATION,
        })

    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)

    with open(REPORT_PATH, "w", encoding="utf-8") as f:
        f.write("MAINBOARD DRC-DERIVED INSULATED JUMPER SCHEDULE\n")
        f.write("Source DRC: MAINBOARD_4SLOT_PLACEMENT_DRC_R0.2.txt\n")
        f.write("Generated pad-to-pad jumper proposals: %d\n" % len(rows))
        f.write("Total unconnected DRC pairs parsed: %d\n" % len(all_blocks))
        f.write("Unresolved/non-pad pairs requiring separate review: %d\n\n" % len(unresolved))
        for row in rows:
            f.write(
                "%s %s: %s.%s (%.3f,%.3f) -> %s.%s (%.3f,%.3f), "
                "%.1f mm straight, %s mm cut length\n" %
                (row["Designator"], row["Net"], row["From_Ref"], row["From_Pad"],
                 float(row["From_X_mm"]), float(row["From_Y_mm"]),
                 row["To_Ref"], row["To_Pad"], float(row["To_X_mm"]),
                 float(row["To_Y_mm"]), float(row["Straight_Length_mm"]),
                 row["Cut_Length_mm"])
            )
        if unresolved:
            f.write("\nUNRESOLVED — NOT REPRESENTED AS JUMPERS\n")
            for item in unresolved:
                f.write("- " + item + "\n")
        f.write(
            "\nAll WJ entries are proposals for insulated 30-AWG PTFE wires. "
            "They are not installed copper and must not be marked electrically closed "
            "until physical installation and continuity verification.\n"
        )

    print("MAINBOARD_WJ_SCHEDULE rows=%d drc_pairs=%d unresolved=%d" %
          (len(rows), len(all_blocks), len(unresolved)))

if __name__ == "__main__":
    main()
