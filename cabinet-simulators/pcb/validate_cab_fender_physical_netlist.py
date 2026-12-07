#!/usr/bin/env python3
"""Audit the cabinet-card physical pin manifest and card-edge electrical contract.

This is a manifest consistency check only. It does not replace KiCad ERC/DRC,
footprint-library verification, copper connectivity checks, or mechanical fit.
"""
import csv
import sys
from collections import Counter

PATH = sys.argv[1] if len(sys.argv) > 1 else "CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv"
with open(PATH, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

refs = [r["Ref"] for r in rows]
assert len(refs) == len(set(refs)), "duplicate reference designators"
assert len(rows) == 112, f"expected 112 BOM rows, got {len(rows)}"
by_ref = {r["Ref"]: r for r in rows}

# Every fitted passive in this manifest is a two-terminal device.
for r in rows:
    ref = r["Ref"]
    if ref.startswith(("R", "C")):
        pairs = r["PinNetMap"].split(";")
        assert len(pairs) == 2, (ref, r["PinNetMap"])
        assert {p.split("=", 1)[0] for p in pairs} == {"1", "2"}, (ref, pairs)

# TLE2074AIN physical DIP-14 pin assignment, all pins accounted for exactly once.
for ref in ("U1", "U2", "U3", "U4", "U5"):
    r = by_ref[ref]
    mapping = {}
    for pair in r["PinNetMap"].split(";"):
        pin, net = pair.split("=", 1)
        pin = int(pin)
        assert pin not in mapping, (ref, "duplicate pin", pin)
        mapping[pin] = net
    assert set(mapping) == set(range(1, 15)), (ref, sorted(mapping))
    assert mapping[4] == "+12V" and mapping[11] == "-12V", (ref, mapping[4], mapping[11])

# Edge interface logical position order; these net names are the card-side R0.7 nets with independent Twin and Bassman inputs/outputs.
j1 = by_ref["J1"]
jm = {}
for pair in j1["PinNetMap"].split(";"):
    pin, net = pair.split("=", 1)
    if "-" in pin:
        lo, hi = map(int, pin.split("-"))
        for n in range(lo, hi + 1):
            jm[n] = net
    else:
        jm[int(pin)] = net
expected = {
    1: "+12V", 2: "-12V", 3: "PWR_0V", 4: "IN_TWIN",
    5: "TW_JACK", 6: "IN_BASS", 7: "BASS_JACK", 8: "AGND",
}
assert {k: jm.get(k) for k in expected} == expected, ("J1 active-face map mismatch", jm)
assert all(jm.get(k) == "NC" for k in range(9, 17)), ("J1 opposite-face positions must remain NC", jm)

# The input and output nets must each terminate in the intended circuit section.
assert by_ref["C1"]["PinNetMap"].split(";")[0] == "1=IN_TWIN"
assert by_ref["C14"]["PinNetMap"].split(";")[0] == "1=IN_BASS"
assert by_ref["R33"]["PinNetMap"].split(";")[1] == "2=TW_JACK"
assert by_ref["R67"]["PinNetMap"].split(";")[1] == "2=BASS_JACK"

counts = Counter(r["Ref"][0] for r in rows)
assert counts["U"] == 5 and counts["R"] == 68 and counts["C"] == 38, counts
print("PASS: 112 unique references (68 R, 38 C, 5 IC, 1 connector);")
print("      five TLE2074AIN DIP14 packages map pins 1..14 exactly once;")
print("      all passive pin maps are 1/2; separate Twin/Bassman inputs and outputs, and NC positions agree.")
print("OPEN: connector footprint is still a mechanical placeholder; exact 805 geometry")
print("      and card-edge copper geometry are not validated by this script.")
print("LIMIT: manifest audit only; not KiCad ERC/DRC, copper connectivity, or fabrication release.")
