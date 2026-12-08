#!/usr/bin/env python3
"""Independent pad-level checks for MAINBOARD dual-input R0.3."""
import csv
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "MAINBOARD_PAD_NETLIST_R0.3.csv")
with open(path, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    fieldnames = reader.fieldnames
    rows = list(reader)
assert fieldnames == ["Ref", "Pad", "Net", "Function", "Status"], fieldnames
for line_no, row in enumerate(rows, start=2):
    assert None not in row, ("CSV row has extra columns", line_no, row.get(None))
    assert all(row.get(field) not in (None, "") for field in ("Ref", "Pad", "Net", "Function", "Status")), ("CSV row has missing fields", line_no, row)

by = {}
seen_pads = set()
for r in rows:
    key = (r["Ref"], int(r["Pad"]))
    assert key not in seen_pads, ("duplicate reference/pad row", key)
    seen_pads.add(key)
    by.setdefault(r["Ref"], {})[int(r["Pad"])] = r["Net"]

# Four 16-way card sockets: shared selected input, independent outputs.
for slot in range(1, 5):
    ref = f"J_SLOT{slot}"
    m = by[ref]
    assert set(m) == set(range(1, 17)), (ref, sorted(m))
    expected = {
        1: "+12V", 2: "-12V", 3: "PWR_0V", 4: "CAB_INPUT",
        5: f"SLOT{slot}_SIM_A_OUT", 6: "CAB_INPUT",
        7: f"SLOT{slot}_SIM_B_OUT", 8: "AGND",
    }
    assert {k: m[k] for k in expected} == expected, (ref, m)
    assert all(m[k] == "NC" for k in range(9, 17)), (ref, m)

# Instrument high-impedance buffer.
assert by["J_INST_IN"] == {1: "INST_IN", 2: "AGND"}
assert by["U6"] == {
    1: "NC", 2: "INST_OUT", 3: "INST_IN", 4: "-12V",
    5: "NC", 6: "INST_OUT", 7: "+12V", 8: "NC",
}
assert by["R1"] == {1: "INST_IN", 2: "AGND"}

# Balanced/unbalanced line receiver input and symmetrical DC blocking.
assert by["J_LINE_IN"] == {1: "LINE_HOT", 2: "LINE_COLD"}
assert by["C5"] == {1: "LINE_HOT", 2: "LINE_HOT_AC"}
assert by["C6"] == {1: "LINE_COLD", 2: "LINE_COLD_AC"}
assert by["R2"] == {1: "LINE_HOT_AC", 2: "AGND"}
assert by["R3"] == {1: "LINE_COLD_AC", 2: "AGND"}

# Symmetrical two-standard pad and 2x3 THT jumper map.
assert by["R4"] == {1: "LINE_HOT_AC", 2: "LINE_HOT_PRO"}
assert by["R5"] == {1: "LINE_HOT_AC", 2: "LINE_HOT_CONS"}
assert by["R6"] == {1: "LINE_COLD_AC", 2: "LINE_COLD_PRO"}
assert by["R7"] == {1: "LINE_COLD_AC", 2: "LINE_COLD_CONS"}
assert by["JP_PAD"] == {
    1: "LINE_HOT_PRO", 3: "LINE_HOT_PAD", 5: "LINE_HOT_CONS",
    2: "LINE_COLD_PRO", 4: "LINE_COLD_PAD", 6: "LINE_COLD_CONS",
}
assert by["R8"] == {1: "LINE_HOT_PAD", 2: "LINE_COLD_PAD"}

# INA2134PA DIP-14: channel A differential receiver, channel B CAB buffer.
assert by["U7"] == {
    1: "NC", 2: "LINE_COLD_PAD", 3: "LINE_HOT_PAD", 4: "-12V",
    5: "MODE_SELECTED", 6: "AGND", 7: "NC", 8: "AGND",
    9: "CAB_INPUT", 10: "CAB_INPUT", 11: "+12V",
    12: "LINE_OUT", 13: "LINE_OUT", 14: "AGND",
}
assert by["C7"] == {1: "+12V", 2: "PWR_0V"}
assert by["C8"] == {1: "PWR_0V", 2: "-12V"}

# Mechanical mode switch selects processed paths; INA2134 channel B buffers its common.
assert by["J_MODE"] == {1: "INST_OUT", 2: "MODE_SELECTED", 3: "LINE_OUT"}
assert by["U7"][5] == by["J_MODE"][2]
assert by["U7"][9] == by["U7"][10] == "CAB_INPUT"
assert all(by[f"J_SLOT{s}"][p] == "CAB_INPUT" for s in range(1, 5) for p in (4, 6))

# CAB output selector, MIC interface and final output path.
row_a = [by["J_SEL"][k] for k in (1, 3, 5, 7)]
row_b = [by["J_SEL"][k] for k in (2, 4, 6, 8)]
expected_row_a = [f"SLOT{s}_SIM_A_OUT" for s in range(1, 5)]
expected_row_b = [f"SLOT{s}_SIM_B_OUT" for s in range(1, 5)]
assert row_a == expected_row_a, (row_a, expected_row_a)
assert row_b == expected_row_b, (row_b, expected_row_b)
assert set(by["J_SEL"]) == set(range(1, 9))
assert "J_SEL_A" not in by and "J_SEL_B" not in by
assert set(by["J_SEL"].values()) == {
    f"SLOT{s}_SIM_{kind}_OUT" for s in range(1, 5) for kind in ("A", "B")
}
assert "J_MIC_IN" not in by
assert "CAB_SELECTED" not in {net for pads in by.values() for net in pads.values()}
assert "J_MIC_OUT" not in by and "J_OUTPUT" not in by

# Power in and parallel onward distribution.
assert by["J_PWR"] == {1: "+12V", 2: "PWR_0V", 3: "-12V"}
assert by["J_PWR_OUT"] == {1: "+12V", 2: "PWR_0V", 3: "-12V", 4: "AGND"}

# Test points and distinct signal domains.
assert [by[f"TP{i}"][1] for i in range(1, 6)] == [
    "+12V", "PWR_0V", "-12V", "AGND", "CAB_INPUT"
]
assert not any(r["Net"] == "BUFFER_OUT" or r["Net"] == "INPUT" for r in rows)

print("PASS: instrument input is high-impedance and independently buffered.")
print("PASS: line input has separate HOT/COLD legs, paired DC blocks, bias and symmetrical pad.")
print("PASS: INA2134 channel A receives balanced line; channel B buffers selected path to CAB_INPUT.")
print("PASS: both mode-selector throws are conditioned outputs; all eight CAB inputs receive CAB_INPUT.")
print("PASS: eight independent simulation outputs leave MAINBOARD 1 on one 2x4 IDC connector: odd pins 1/3/5/7 are SIM_A for Slots 1–4; even pins 2/4/6/8 are SIM_B for Slots 1–4; selector common goes directly to MAINBOARD 2.")
print("PASS: MAINBOARD 1 to MAINBOARD 2 carries only +12V, PWR_0V, -12V and AGND; no CAB_SELECTED pin or audio return on MAINBOARD 1.")
print("OPEN: component values/footprints, front/rear harness switching, physical connector mapping, routing and KiCad DRC still require validation.")
