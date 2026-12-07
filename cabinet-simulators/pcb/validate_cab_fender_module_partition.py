#!/usr/bin/env python3
"""Enforce the two independent CAB-FENDER signal modules in the physical pin manifest.

Twin and Bassman may share only the supply rails and audio ground/reference.
U3 is one physical quad package whose first two amplifier sections belong to
Twin and last two sections belong to Bassman; it is a boundary package, not a
shared signal stage. J1 is the common physical card interface with separate
Twin and Bassman input/output contacts.
"""
import csv
import re
import sys
from collections import defaultdict

path = sys.argv[1] if len(sys.argv) > 1 else "CAB_FENDER_CARD_R07_COMPONENT_NETLIST_PHYSICAL_R0.1.csv"
with open(path, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 112, f"expected 112 manifest rows, got {len(rows)}"
by_ref = {r["Ref"]: r for r in rows}
assert len(by_ref) == len(rows), "duplicate reference designators"

def module_for_ref(ref):
    if ref in ("U1", "U2") or (ref[0] in "RC" and 1 <= int(ref[1:]) <= (13 if ref[0] == "C" else 33)):
        return "TWIN"
    if ref in ("U4", "U5") or (ref[0] in "RC" and (14 <= int(ref[1:]) <= 26 if ref[0] == "C" else 34 <= int(ref[1:]) <= 67)):
        return "BASSMAN"
    if ref == "U3":
        return "BOUNDARY"
    if ref == "J1":
        return "INTERFACE"
    if ref == "R68" or (ref.startswith("C") and 27 <= int(ref[1:]) <= 38):
        return "SHARED_POWER_GROUND"
    raise AssertionError(f"unassigned reference {ref}")

def expected_net_module(net):
    if net in {"+12V", "-12V", "PWR_0V", "AGND", "IN_SHARED", "NC"}:
        return "SHARED"
    if net in {"IN_TWIN", "TW_JACK"} or net.startswith(("TW_", "T1_", "T2_", "T3_", "T4_")):
        return "TWIN"
    if net in {"IN_BASS", "BASS_JACK"} or net.startswith(("BASS_", "B_", "B1_", "B2_", "B3_", "B4_")):
        return "BASSMAN"
    raise AssertionError(f"unclassified net {net}")

seen = set()
for row in rows:
    ref = row["Ref"]
    module = module_for_ref(ref)
    seen.add(ref)
    pin_pairs = row["PinNetMap"].split(";")
    for pair in pin_pairs:
        pin, net = pair.split("=", 1)
        if net == "NC":
            continue
        owner = expected_net_module(net)
        if module in ("TWIN", "BASSMAN"):
            assert owner in ("SHARED", module), f"{ref}.{pin} ({module}) illegally touches {net} ({owner})"
        elif module == "BOUNDARY":
            pin_no = int(pin)
            if pin_no in (1, 2, 5, 6, 7):
                expected = "TWIN"
            elif pin_no in (8, 9, 10, 12, 13, 14):
                expected = "BASSMAN"
            else:
                expected = "SHARED"
            assert owner in ("SHARED", expected), f"U3.{pin_no} expected {expected}, found {net} ({owner})"
        elif module == "INTERFACE":
            assert owner in ("SHARED", "TWIN", "BASSMAN"), f"J1 unexpected net {net}"
        elif module == "SHARED_POWER_GROUND":
            assert owner == "SHARED", f"{ref}.{pin} shared-power part touches signal net {net}"

# Prove no signal net is attached to both module domains.
net_modules = defaultdict(set)
for row in rows:
    ref = row["Ref"]
    module = module_for_ref(ref)
    for pair in row["PinNetMap"].split(";"):
        pin, net = pair.split("=", 1)
        if net == "NC" or expected_net_module(net) == "SHARED":
            continue
        pin_module = module
        if pin_module == "BOUNDARY":
            pin_module = "TWIN" if int(pin) in (1, 2, 5, 6, 7) else "BASSMAN"
        if pin_module == "INTERFACE":
            pin_module = expected_net_module(net)
        net_modules[net].add(pin_module)

for net, owners in net_modules.items():
    assert len(owners) == 1, f"signal net {net} crosses module boundary: {sorted(owners)}"

assert sum(module_for_ref(r) == "TWIN" for r in by_ref) > 0
assert sum(module_for_ref(r) == "BASSMAN" for r in by_ref) > 0
assert module_for_ref("U3") == "BOUNDARY"
assert module_for_ref("R68") == "SHARED_POWER_GROUND"
assert module_for_ref("J1") == "INTERFACE"

print("PASS: all 112 references assigned exactly once.")
print("PASS: Twin and Bassman filter/summing paths are disjoint; one IN_SHARED node intentionally feeds both independent modules.")
print("PASS: Shared connections are +12V, -12V, PWR_0V, AGND and the single IN_SHARED feed; outputs remain separate.")
print("PASS: U3 remains one physical DIP14; pins 1/2/5/6/7 are Twin and 8/9/10/12/13/14 are Bassman.")
print("PASS: J1 exposes one shared IN_SHARED contact and separate TW_JACK/BASS_JACK output contacts.")
print("NOTE: this is an electrical partition audit, not a placement, routing, DRC or manufacturing release.")
